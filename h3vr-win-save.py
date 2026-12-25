#!/usr/bin/env python3
"""Back up, edit and push Hot Dogs, Horseshoes & Hand Grenades 2 saves on a Quest over USB.

Windows version of h3vr2-save.py. Double-click it, or run it in a terminal:

  py h3vr-win-save.py            back up, unpack to work/, wait for you to edit, push
  py h3vr-win-save.py pull       only back up and unpack
  py h3vr-win-save.py push       only push the edits in work/
  py h3vr-win-save.py check      check (and fix) that the game can read and write its save
  py h3vr-win-save.py list       list backups
  py h3vr-win-save.py restore X  put backup X (a name from `list`, or "latest") back
"""
import argparse
import difflib
import gzip
import hashlib
import json
import os
import shlex
import shutil
import subprocess
import sys
import time
import zlib
from datetime import datetime
from pathlib import Path, PurePosixPath

PACKAGE = "com.rustltd.h3vr2"
REMOTE = os.environ.get("H3VR2_REMOTE", f"/sdcard/Android/data/{PACKAGE}/files")
FOLDERS = ("SaveData", "Vault")  # SaveData is required, Vault is optional
ROOT = Path(os.environ.get("H3VR2_HOME", Path(__file__).resolve().parent))
BACKUPS = ROOT / "backups"
WORK = ROOT / "work"
BASE = WORK / ".base"  # raw files as they are on the headset; edits are compared to these


class Error(Exception):
    pass


# --- adb ---------------------------------------------------------------------

ADB = "adb"


def find_adb():
    """Use adb from PATH, next to this script, or where common tools install it."""
    found = shutil.which("adb")
    if found:
        return found
    local = Path(os.environ.get("LOCALAPPDATA", ""))
    programs = Path(os.environ.get("ProgramFiles", ""))
    for path in (
        ROOT / "adb.exe",
        ROOT / "platform-tools" / "adb.exe",
        local / "Android" / "Sdk" / "platform-tools" / "adb.exe",
        programs / "Meta Quest Developer Hub" / "resources" / "bin" / "adb.exe",
        programs / "SideQuest" / "resources" / "app.asar.unpacked" / "build" / "platform-tools" / "adb.exe",
    ):
        if path.is_absolute() and path.is_file():
            return str(path)
    raise Error("adb was not found. Download Android SDK Platform-Tools for Windows and unzip it so that\n"
                f"this file exists: {ROOT / 'platform-tools' / 'adb.exe'}")


def start_adb():
    # Started without pipes: the background server could otherwise hold them open and hang us.
    subprocess.run([ADB, "start-server"], stdin=subprocess.DEVNULL,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)


def adb(*args, check=True):
    p = subprocess.run([ADB, *args], stdin=subprocess.DEVNULL, capture_output=True,
                       encoding="utf-8", errors="replace")
    if check and p.returncode:
        raise Error(f"adb {args[0]} failed: {(p.stderr or p.stdout).strip()}")
    return p


def shell(command, check=True):
    return adb("shell", command, check=check)


def pick_device():
    lines = adb("devices").stdout.splitlines()
    devices = [line.split("\t") for line in lines if "\t" in line]
    wanted = os.environ.get("ANDROID_SERIAL")
    if wanted:
        devices = [d for d in devices if d[0] == wanted]
    ready = [d[0] for d in devices if d[1] == "device"]
    if len(ready) == 1:
        os.environ["ANDROID_SERIAL"] = ready[0]
    elif ready:
        raise Error("Several devices are connected. Set ANDROID_SERIAL to one of: " + ", ".join(ready))
    elif any(d[1] == "unauthorized" for d in devices):
        raise Error('Put the headset on and accept "Allow USB debugging", then try again.')
    else:
        raise Error("No Quest found. Check the USB cable, that developer mode is on, and that the\n"
                    "Meta Quest ADB driver is installed.")


def require_game_closed():
    while shell(f"pidof {PACKAGE}", check=False).stdout.strip():
        print("The game is running and could overwrite the save. Quit it fully on the headset.")
        ask("Press Enter when it is closed (Ctrl+C to cancel)... ")
    # pidof also prints nothing if the connection drops, so confirm the headset is still there.
    shell("true")


def remote_hashes():
    folders = " ".join(FOLDERS)
    out = shell(f"cd {shlex.quote(REMOTE)} && for d in {folders}; do "
                '[ ! -d "$d" ] || find "$d" -type f -exec sha256sum {} + || exit 1; done').stdout
    return {line[66:]: line[:64] for line in out.splitlines()}


def write_remote(rel, data, tmp):
    """Write through the existing file, so it keeps the owner the game gave it."""
    tmp.write_bytes(data)
    staged = f"/data/local/tmp/h3vr2-save-{os.getpid()}"
    target = shlex.quote(f"{REMOTE}/{rel}")
    parent = shlex.quote(str(PurePosixPath(f"{REMOTE}/{rel}").parent))  # always "/" on the headset
    try:
        adb("push", str(tmp), staged)
        shell(f"mkdir -p {parent} && {{ [ -e {target} ] || {{ : > {target} && chmod 666 {target}; }}; }}"
              f" && cat {staged} > {target}")
        got = shell(f"sha256sum < {target}").stdout.split()[0]
    finally:
        shell(f"rm -f {staged}", check=False)
        tmp.unlink(missing_ok=True)
    if got != sha(data):
        raise Error(f"{rel} did not verify after writing. Run `restore` with your last backup.")


def blocked_paths(owner):
    """Save files and folders that the game's user cannot both read and write."""
    out = shell(f"cd {shlex.quote(REMOTE)} && for d in {' '.join(FOLDERS)}; do "
                '[ ! -e "$d" ] || find "$d" -exec stat -c "%a|%U|%F|%n" {} + || exit 1; done').stdout
    blocked, count = [], 0
    for line in out.splitlines():
        mode, user, kind, rel = line.split("|", 3)
        count += 1
        need = 7 if kind == "directory" else 6
        # The game is the owner of files it made. It is not in their group, so for
        # files made over adb (owner "shell") the "other" bits are what it gets.
        bits = int(mode, 8) >> 6 if user == owner else int(mode, 8)
        if bits & need != need:
            blocked.append((rel, user, mode, need))
    if not count:
        raise Error(f"No save found in {REMOTE}")
    return blocked, count


def ensure_game_access():
    owner = shell(f"stat -c %U /sdcard/Android/data/{PACKAGE}").stdout.strip()
    blocked, _ = blocked_paths(owner)
    for rel, _, _, need in blocked:
        # Fails for files we do not own; the second look below reports those.
        shell(f"chmod a+{'rwx' if need == 7 else 'rw'} {shlex.quote(f'{REMOTE}/{rel}')}", check=False)
    left, count = blocked_paths(owner)
    if left:
        raise Error("The game cannot read and write these, and adb may not change them:\n  "
                    + "\n  ".join(f"{rel} (owner {user}, mode {mode})" for rel, user, mode, _ in left))
    for rel, *_ in blocked:
        print(f"Fixed permissions: {rel}")
    print(f"Permissions OK: the game can read and write all {count} save files and folders.")


# --- files -------------------------------------------------------------------

def ask(prompt):
    try:
        return input(prompt)
    except EOFError:
        raise Error("No answer available (not an interactive terminal).")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def files_in(folder):
    return {p.relative_to(folder).as_posix(): p for p in sorted(folder.rglob("*")) if p.is_file()}


def pretty(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def compact(data):
    return json.dumps(data, separators=(",", ":"), ensure_ascii=False)


def unpack(raw):
    return json.loads(gzip.decompress(raw).decode("utf-8"))


def move(source, dest):
    """Rename a folder. Antivirus or an open editor can lock it for a moment, so try a few times."""
    for attempt in range(10):
        try:
            return source.rename(dest)
        except PermissionError:
            if attempt == 9:
                raise Error(f"Windows is blocking {source}. Close programs that have it open, then try again.")
            time.sleep(0.3)


def make_backup():
    require_game_closed()
    before = remote_hashes()
    if not any(rel.startswith("SaveData/") for rel in before):
        raise Error(f"No save found in {REMOTE}")
    name = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    partial = BACKUPS / f".partial-{name}"
    partial.mkdir(parents=True)
    try:
        for folder in FOLDERS:
            if any(rel.startswith(folder + "/") for rel in before):
                adb("pull", "-a", f"{REMOTE}/{folder}", str(partial))
        if {rel: sha(p.read_bytes()) for rel, p in files_in(partial).items()} != before:
            raise Error("The backup does not match the headset. Nothing was changed; try again.")
        dest = BACKUPS / name
        move(partial, dest)
    finally:
        shutil.rmtree(partial, ignore_errors=True)
    print(f"Backup: {dest} ({len(before)} files)")
    return dest


def find_edits():
    """Return {rel: (old, new)} for edited files; raise if any of them is broken."""
    if not BASE.is_dir():
        raise Error("Nothing to push. Run `pull` first.")
    edits, problems = {}, []
    for rel, base in files_in(BASE).items():
        if not rel.endswith(".json.gz"):
            continue
        path = WORK / rel.removesuffix(".gz")
        try:
            new = json.loads(path.read_text(encoding="utf-8-sig"))
        except FileNotFoundError:
            problems.append(f"{path}: file is missing")
            continue
        except ValueError as e:
            problems.append(f"{path}: {e}")
            continue
        old = unpack(base.read_bytes())
        if not isinstance(new, dict) or new.keys() != old.keys():
            problems.append(f"{path}: top level must keep the keys {', '.join(old)}")
        elif compact(new) != compact(old):
            edits[rel] = (old, new)
    if problems:
        raise Error("Fix these files first:\n  " + "\n  ".join(problems))
    return edits


# --- commands ----------------------------------------------------------------

def pull():
    backup = make_backup()
    if WORK.exists():
        try:
            unpushed = bool(find_edits())
        except Error:
            unpushed = True
        if unpushed:
            kept = ROOT / f"work-old-{backup.name}"
            move(WORK, kept)
            print(f"Your earlier unpushed edits were kept in {kept}")
        else:
            shutil.rmtree(WORK)
    shutil.copytree(backup, BASE)
    for rel, path in files_in(BASE).items():
        if rel.endswith(".json.gz"):
            out = WORK / rel.removesuffix(".gz")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(pretty(unpack(path.read_bytes())), encoding="utf-8")
    print(f"Edit the .json files in: {WORK}")


def show(edits):
    for rel, (old, new) in edits.items():
        print(f"\n{rel.removesuffix('.gz')}")
        diff = list(difflib.unified_diff(pretty(old).splitlines(), pretty(new).splitlines(),
                                         lineterm="", n=0))[2:]
        lines = [line for line in diff if not line.startswith("@@")]
        print("\n".join("  " + line for line in lines[:40]))
        if len(lines) > 40:
            print(f"  ... {len(lines) - 40} more changed lines")


def push(yes=False):
    edits = find_edits()
    if not edits:
        print("No changes to push.")
        return
    show(edits)
    if not yes and ask(f"\nPush {len(edits)} changed file(s) to the headset? [y/N] ").lower() not in ("y", "yes"):
        print("Not pushed. Your edits are still in work/; run `push` when ready.")
        return
    require_game_closed()
    if remote_hashes() != {rel: sha(p.read_bytes()) for rel, p in files_in(BASE).items()}:
        raise Error("The save on the headset changed since you pulled it, so nothing was pushed.\n"
                    "Run `pull` again (your edits will be kept in a work-old folder) and redo them.")
    for rel, (_, new) in edits.items():
        data = gzip.compress(compact(new).encode("utf-8"), mtime=0)
        write_remote(rel, data, WORK / ".push.tmp")
        (BASE / rel).write_bytes(data)
        print(f"Pushed and verified: {rel}")
    ensure_game_access()
    print("Done. You can start the game.")


def edit(yes=False):
    pull()
    while True:
        ask("\nSave your edits, then press Enter to push (Ctrl+C to stop)... ")
        try:
            find_edits()
        except Error as e:
            print(e)
            continue
        return push(yes)


def backup_names():
    if not BACKUPS.is_dir():
        return []
    return sorted(p.name for p in BACKUPS.iterdir() if p.is_dir() and not p.name.startswith("."))


def restore(name, yes=False):
    names = backup_names()
    if name == "latest" and names:
        name = names[-1]
    if name not in names:
        raise Error(f"No backup called {name}. Run `list` to see them.")
    source = files_in(BACKUPS / name)
    require_game_closed()
    current = remote_hashes()
    changed = [rel for rel, p in source.items() if current.get(rel) != sha(p.read_bytes())]
    extra = sorted(current.keys() - source.keys())
    if extra:
        print("Not in the backup, will be left alone:\n  " + "\n  ".join(extra))
    if not changed:
        print("The headset already matches this backup.")
        ensure_game_access()
        return
    print(f"Restore from {name}:\n  " + "\n  ".join(changed))
    if not yes and ask("Overwrite these on the headset? [y/N] ").lower() not in ("y", "yes"):
        print("Nothing restored.")
        return
    if current:
        make_backup()  # so that a restore can be undone too
    for rel in changed:
        write_remote(rel, source[rel].read_bytes(), BACKUPS / ".push.tmp")
    ensure_game_access()
    print(f"Restored and verified {len(changed)} file(s).")


def main():
    global ADB
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", nargs="?", default="edit", choices=["edit", "pull", "push", "check", "list", "restore"])
    parser.add_argument("backup", nargs="?", help="backup name, for restore")
    parser.add_argument("-y", "--yes", action="store_true", help="do not ask before writing to the headset")
    args = parser.parse_args()
    if (args.command == "restore") != bool(args.backup):
        parser.error("restore needs a backup name" if args.command == "restore" else "unexpected argument")
    if args.command == "list":
        print("\n".join(backup_names()) or "No backups yet.")
        return
    ADB = find_adb()
    start_adb()
    pick_device()
    if args.command == "restore":
        restore(args.backup, args.yes)
    elif args.command == "check":
        ensure_game_access()
    elif args.command == "pull":
        pull()
    else:
        {"edit": edit, "push": push}[args.command](args.yes)


def run():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    try:
        main()
    except (Error, OSError, ValueError, zlib.error, subprocess.TimeoutExpired) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nStopped. Edits in work are kept; use `push` to send them.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    code = run()
    if len(sys.argv) == 1 and sys.stdin.isatty():
        try:
            input("\nPress Enter to close... ")  # a double-clicked window would vanish otherwise
        except (EOFError, KeyboardInterrupt):
            pass
    sys.exit(code)
