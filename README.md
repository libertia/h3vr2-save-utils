# h3vr2-save-utils

Back up, edit and restore your *Hot Dogs, Horseshoes & Hand Grenades 2* save on a Meta Quest over USB. No root needed.

This is an unofficial tool. Editing a save can break it, so keep your backups.

## Requirements

- A Quest with [developer mode](https://developers.meta.com/horizon/documentation/native/android/mobile-device-setup/) on, connected by USB
- Python 3.9 or newer (no extra packages)
- `adb` on your `PATH` (Android platform tools)

It was developed on Linux with a Quest 3 and game version `20261221A`.

The first time you connect, put the headset on and accept **Allow USB debugging**.

## Edit your save

1. Quit the game fully on the headset, not just to its menu.
2. Run:

   ```sh
   ./h3vr2-save.py
   ```

3. The script makes a backup and unpacks the save into `work/` as readable JSON.
4. Edit and save the files, then press Enter in the terminal.
5. Check the list of changes and answer `y` to push them.

Start small: change one value, then check it in the game.

## Windows

Use `h3vr-win-save.py` instead. It has the same commands and works on its own, without the other files. It was tested with Windows Python and `adb.exe` under Wine, but not yet on a real Windows PC.

1. Install [Python](https://www.python.org/downloads/windows/).
2. Download [Android SDK Platform-Tools](https://developer.android.com/tools/releases/platform-tools) and unzip it next to the script, so that `platform-tools\adb.exe` exists. Skip this if `adb` is already on your `PATH`.
3. If the headset is not found, install the [Meta Quest ADB driver](https://developers.meta.com/horizon/downloads/package/oculus-adb-drivers/).
4. Double-click `h3vr-win-save.py`, or run it in a terminal:

   ```bat
   py h3vr-win-save.py
   ```

For the other commands, replace `./h3vr2-save.py` with `py h3vr-win-save.py`, for example `py h3vr-win-save.py restore latest`.

## Commands

| Command | What it does |
|---|---|
| `./h3vr2-save.py` | Back up, unpack, wait for your edits, push |
| `./h3vr2-save.py pull` | Back up and unpack only |
| `./h3vr2-save.py push` | Push the edits in `work/` |
| `./h3vr2-save.py check` | Check that the game can read and write its save, and fix it if possible |
| `./h3vr2-save.py list` | List backups |
| `./h3vr2-save.py restore latest` | Restore the newest backup |
| `./h3vr2-save.py restore <name>` | Restore a backup by its name from `list` |

Add `-y` to skip the confirmation before writing to the headset.

## What to edit

Each profile has its own folder: `work/SaveData/Profile0/footlong.base/`, `Profile1`, and so on.

| File | Contents |
|---|---|
| `Economy.json` | Money, Meat, Metal, Mustard |
| `Experience.json` | XP |
| `Inventory.json` | Stored items |
| `Flags.json` | Level unlocks and base upgrades |
| `Settings.json` | Game settings |

For example, `Economy.json` looks like this:

```json
{
  "Version": 0,
  "Data": {
    "Money": 1000,
    "Meat": 100,
    "Metal": 100,
    "Mustard": 100
  }
}
```

Change only what is inside `Data`, and leave `Version` alone. The script checks that the JSON is valid, but not that the game will accept your values. Take care with item names such as `extref://footlong.base/Item/...`.

Saved guns and objects from the in-game vault are in `work/Vault/`.

## Safety

- Every pull makes a new, verified backup in `backups/<date_time>/`.
- A restore backs up the current save first, so you can undo it.
- Nothing is pushed while the game is running, or if the save on the headset changed since you pulled it.
- Only files you changed are written, and each one is read back and verified.
- After a push or restore, the script checks that the game can still read and write its save.
- If you pull again with unpushed edits, they are moved to `work-old-<date_time>/`.

Git ignores `backups/`, `work/` and `work-old-*/`. Backups are never deleted automatically.

## Troubleshooting

**"No Quest found"**: check the cable (some only charge) and that developer mode is on.

**"Several devices are connected"**: choose one by its serial number from `adb devices`:

```sh
ANDROID_SERIAL=<serial> ./h3vr2-save.py
```

**"The save on the headset changed since you pulled it"**: the game saved after your pull. Run `pull` again, then redo your edits. Your old ones are in the `work-old-*` folder.

**The game does not load the save properly**: quit the game and restore a backup from before the edit. `list` shows them all; `latest` may already include the edit if you have pulled since.

## How it works

The save is in `/sdcard/Android/data/com.rustltd.h3vr2/files/`, in `SaveData` and `Vault`. Each file is gzip-compressed JSON. The script unpacks them for editing and packs the changed ones again when it pushes.
