# VendOS upload item names

Item IDs for the `UploadedItems` list in `VendOS.json`, grouped by the game's own item categories. Read from the content file of game version `20261221A`; a game update can add, rename or remove items.

There are **630** items in the main list, plus **101** [less certain ones](#less-certain) at the end.

## How to use

Add the full ID, in quotes, to `UploadedItems`. Put a comma after every entry except the last:

```json
"UploadedItems": [
  "extref://footlong.base/UtilityKnife",
  "extref://footlong.base/NagantM1877"
]
```

Copy IDs exactly. Some contain `/Item/` and some do not, and one (`Slime Gloves`) contains a space.

## How the list was chosen

The game does not mark items as "uploadable" in the data that was read. The main list has every item that has a resource value entry (Meat, Metal and Mustard) and is visible in the item spawner. All 23 items in the save used for checking fit this rule, but not every item here has been tested in the game.

Items without a category in the game (junk, resources, modules and others) were grouped by name.

## Categories

| Category | Items |
|---|---|
| [Attachments](#attachments) | 131 |
| [Explosives](#explosives) | 12 |
| [Firearms](#firearms) | 66 |
| [Junk](#junk) | 65 |
| [Melee Weapons](#melee-weapons) | 26 |
| [Props](#props) | 16 |
| [Resources and Modules](#resources-and-modules) | 30 |
| [Round Containers](#round-containers) | 55 |
| [Rounds](#rounds) | 136 |
| [Sosig](#sosig) | 32 |
| [Tools and Toys](#tools-and-toys) | 14 |
| [Wearables](#wearables) | 47 |

## Attachments

### Bayonets (13)

| Name | ID |
|---|---|
| C7 Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/C7Bayonet` |
| CAN Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/CANBayonet` |
| D601 Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/C601Bayonet` |
| EG2000F Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/EG2000FBayonet` |
| K77 Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/K77Bayonet` |
| M1917 Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/Bayonet_M1917` |
| M7 Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/M7Bayonet` |
| M9 Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/M9Bayonet` |
| M9 Bayonet Black (also in Melee Weapons / Bayonet) | `extref://footlong.base/M9BayonetBlack` |
| Mosin Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/BayonetMosin` |
| Sterling Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/Bayonet_Sterling` |
| Trapdoor 1884 Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/Bayonet_Trapdoor1884` |
| USMC Bayonet (also in Melee Weapons / Bayonet) | `extref://footlong.base/USMCBayonet` |

### Decorative Attachments (7)

| Name | ID |
|---|---|
| CQ Sling Mount | `extref://footlong.base/Decoration_CQSlingMount` |
| Flagtachment | `extref://footlong.base/Flagtachment` |
| Gun Nut | `extref://footlong.base/Decoration_GunNut` |
| Hand Grenade Rail Charm | `extref://footlong.base/Decoration_RailCharm_Handgrenade` |
| Horseshoe Rail Charm | `extref://footlong.base/Decoration_RailCharm_Horseshoe` |
| Hot Dog Rail Charm | `extref://footlong.base/Decoration_RailCharm_Hotdog` |
| Lemon Rail Charm | `extref://footlong.base/Decoration_RailCharm_Lemon` |

### Decorative Attachments / Rail Cover (6)

| Name | ID |
|---|---|
| K Rail Cover (11-Rib) | `extref://footlong.base/Decoration_KRailCover_11Rib` |
| K Rail Cover (2-Rib) | `extref://footlong.base/Decoration_KRailCover_2Rib` |
| K Rail Cover (4-Rib) | `extref://footlong.base/Decoration_KRailCover_4Rib` |
| K Rail Cover (5-Rib) | `extref://footlong.base/Decoration_KRailCover_5Rib` |
| K Rail Cover (6-Rib) | `extref://footlong.base/Decoration_KRailCover_6Rib` |
| K Rail Cover (9-Rib) | `extref://footlong.base/Decoration_KRailCover_9Rib` |

### Foregrip (9)

| Name | ID |
|---|---|
| Banana Foregrip | `extref://footlong.base/Foregrip_Banana` |
| KVFG Foregrip | `extref://footlong.base/Foregrip_KVertForegrip` |
| Mk46 Foregrip | `extref://footlong.base/Foregrip_Mk46` |
| Mk46 Tan Foregrip | `extref://footlong.base/Foregrip_Mk46_Tan` |
| Mk46k Foregrip | `extref://footlong.base/Foregrip_Mk46k` |
| Mk46k Tan Foregrip | `extref://footlong.base/Foregrip_Mk46k_Tan` |
| MLG Airhorn Foregrip | `extref://footlong.base/Foregrip_MLGAirhorn` |
| MP Angled Foregrip | `extref://footlong.base/Foregrip_MPAngledForegrip` |
| Shift Foregrip | `extref://footlong.base/Foregrip_Shift` |

### Laser Aiming Device (5)

| Name | ID |
|---|---|
| Bask Laser | `extref://footlong.base/Laser_Bask` |
| C-Tracer Laser | `extref://footlong.base/Laser_CTracer` |
| NSun Laser | `extref://footlong.base/Laser_Nstar` |
| NSun Slim Laser | `extref://footlong.base/Laser_NstarSlim` |
| OZ Green Laser | `extref://footlong.base/Laser_OZLaser` |

### Mount (12)

| Name | ID |
|---|---|
| ACOS RM35 Mount | `extref://footlong.base/MountRMR_ACOG35` |
| ACOS TA51 Rail Mount | `extref://footlong.base/MountACOG_Rail` |
| AimPro Mikro 30mm Spacer | `extref://footlong.base/MountAMicro_Spacer30mm` |
| AimPro Mikro 39mm Spacer | `extref://footlong.base/MountAMicro_Spacer39mm` |
| AimPro Mikro Standard Mount | `extref://footlong.base/MountAMicro_Standard` |
| GhostDR RMR Mount | `extref://footlong.base/MountRMR_GhostDR` |
| MiniPrism Cantilever Spacer | `extref://footlong.base/MountACOGMini_MicroprismSpacerCantilever` |
| MiniPrism Rail Mount | `extref://footlong.base/MountACOGMini_Microprism` |
| MiniPrism Spacer | `extref://footlong.base/MountACOGMini_MicroprismSpacer` |
| RMR High Mount | `extref://footlong.base/MountRMR_HighMount` |
| RMR Low Mount | `extref://footlong.base/MountRMR_LowMount` |
| RMR Skyscraper Mount | `extref://footlong.base/MountRMR_SLMount` |

### Muzzle Device (1)

| Name | ID |
|---|---|
| Narrow Thread Protector | `extref://footlong.base/MuzzleDevice_NarrowThreadProtector` |

### Muzzle Device / Flash Hider (4)

| Name | ID |
|---|---|
| A2 Flash Hider | `extref://footlong.base/MuzzleDevice_A2FlashHider` |
| B51 Flash Hider | `extref://footlong.base/MuzzleDevice_B51FlashHider` |
| KM4 Flash Hider | `extref://footlong.base/MuzzleDevice_KM4FlashHider` |
| SF 4 Prong Flash Hider | `extref://footlong.base/MuzzleDevice_S4ProngFlashHider` |

### Muzzle Device / Muzzle Adapter (4)

| Name | ID |
|---|---|
| Muzzle Rail Adapter Quad | `extref://footlong.base/MuzzleDevice_RailAdapter_QuadNormal` |
| Muzzle Rail Adapter Quad Mini | `extref://footlong.base/MuzzleDevice_RailAdapter_QuadMini` |
| Muzzle Rail Adapter Top | `extref://footlong.base/MuzzleDevice_RailAdapter_TopNormal` |
| Muzzle Rail Adapter Top Mini | `extref://footlong.base/MuzzleDevice_RailAdapter_TopMini` |

### Muzzle Device / Muzzle Brake (1)

| Name | ID |
|---|---|
| SF Muzzle Brake | `extref://footlong.base/MuzzleDevice_SMBrake` |

### Muzzle Device / Sound Suppressor (11)

| Name | ID |
|---|---|
| KNT4 5.56mm Suppressor | `extref://footlong.base/Suppressor_KNT4` |
| KNT4 Tan 5.56mm Suppressor | `extref://footlong.base/Suppressor_KNT4_Tan` |
| Magma-45 Suppressor | `extref://footlong.base/Suppressor_Magma45` |
| Magma-45K Suppressor | `extref://footlong.base/Suppressor_Magma45K` |
| Oil Filter .46 Cal. Suppressor | `extref://footlong.base/Suppressor_OilFilter` |
| PBS-1 AK Suppressor | `extref://footlong.base/Suppressor_PBS1` |
| R2 .30 Cal. Suppressor | `extref://footlong.base/Suppressor_R2` |
| SFRC 5.56mm Suppressor | `extref://footlong.base/Suppressor_SRC` |
| SFRC Tan 5.56mm Suppressor | `extref://footlong.base/Suppressor_SRC_Tan` |
| SOL .22 Rimfire Suppressor | `extref://footlong.base/Suppressor_Sol22` |
| Vittra 12 Gauge Suppressor (10") | `extref://footlong.base/Suppressor_Vittra12_10inch` |

### Rail Adapter (11)

| Name | ID |
|---|---|
| Contender G2 Rail | `extref://footlong.base/Adapter_ContenderG2Rail` |
| Gooseneck Carry Handle Rail | `extref://footlong.base/Adapter_HandleRailGoose` |
| L4 Carry Handle Rail | `extref://footlong.base/Adapter_HandleRailFlat` |
| M16 Bayonet 1913 Mount | `extref://footlong.base/Adapter_Bayonet1913Adapter` |
| Pistol Sight Rail | `extref://footlong.base/Adapter_PistolRailUniversal` |
| Pistol Sight Rail Long | `extref://footlong.base/Adapter_PistolRailHalf` |
| Pistol Sight TriRail | `extref://footlong.base/Adapter_PistolRailBridge` |
| R10/22 Top Rail | `extref://footlong.base/R1022Classic_TopRail` |
| RSR 1913 Rail Adapter Upper | `extref://footlong.base/Adapter_RSRRailAdapter_1913Rail` |
| RSR-303M AK Adapter Lower | `extref://footlong.base/Adapter_SVDUniversal_RSR303M` |
| Škorpion Rail Adapter | `extref://footlong.base/VzSkorpionFrontRail` |

### Riser / Extender / Axis Shift (8)

| Name | ID |
|---|---|
| Angled Rail | `extref://footlong.base/RailAngled_LowSingle` |
| Angled Rail Double | `extref://footlong.base/RailAngled_LowDouble` |
| Rail Axis Shift | `extref://footlong.base/RailExtender_AxisShift` |
| Rail Axis Tilt | `extref://footlong.base/RailExtender_AxisTilt` |
| Rail Axis Tilt Double-Sided | `extref://footlong.base/RailExtender_AxisTiltDoubleSided` |
| Rail Axis Tilt Forward | `extref://footlong.base/RailExtender_AxisTiltForward` |
| Tall Angled Rail | `extref://footlong.base/RailAngled_TallSingle` |
| Tall Angled Rail Double | `extref://footlong.base/RailAngled_TallDouble` |

### Riser / Extender / Extender (2)

| Name | ID |
|---|---|
| Rail Extender Long | `extref://footlong.base/RailExtender_Long` |
| Rail Extender Short | `extref://footlong.base/RailExtender_Short` |

### Riser / Extender / Riser (3)

| Name | ID |
|---|---|
| K High-Riser | `extref://footlong.base/Riser_KRailRiserHigh` |
| Utility Quick-Riser | `extref://footlong.base/Riser_QuickRiser` |
| Vaulters Short Riser | `extref://footlong.base/Riser_UTRiserShort` |

### Sight / Iron Sight (17)

| Name | ID |
|---|---|
| A4 Carry Handle | `extref://footlong.base/IronSight_A4CarryHandle` |
| Anti-Air Front Sight | `extref://footlong.base/IronSight_AntiAircraft_Front` |
| Anti-Air Rear Sight | `extref://footlong.base/IronSight_AntiAircraft_Rear` |
| K 300m Rear Sight | `extref://footlong.base/IronSight_K300RearSight` |
| K 600m Rear Sight | `extref://footlong.base/IronSight_K600RearSight` |
| K Front Sight | `extref://footlong.base/IronSight_KFrontSight` |
| K-Micro 300m Rear Sight | `extref://footlong.base/IronSight_KMicro300RearSight` |
| K-Micro 600m Rear Sight | `extref://footlong.base/IronSight_KMicro600RearSight` |
| K-Micro Front Sight | `extref://footlong.base/IronSight_KMicroFrontSight` |
| LM8 Front Sight | `extref://footlong.base/IronSight_LM8FrontSight` |
| LM8 Rear Sight | `extref://footlong.base/IronSight_LM8RearSight` |
| MT Rear Sight | `extref://footlong.base/IronSight_MTRearSight` |
| SCAR Rear Sight | `extref://footlong.base/IronSight_SCAR` |
| Scorpion Front Sight | `extref://footlong.base/IronSight_ScorpionFrontSight` |
| Scorpion Rear Sight | `extref://footlong.base/IronSight_ScorpionRearSight` |
| Scorpion-LPA Front Sight | `extref://footlong.base/IronSight_ScorpionLPAFrontSight` |
| Scorpion-LPA Rear Sight | `extref://footlong.base/IronSight_ScorpionLPARearSight` |

### Sight / Reflex Sight (11)

| Name | ID |
|---|---|
| 1x MiniPrism (also in Attachments / Sight / Scope) | `extref://footlong.base/Scope_1xMicroprism` |
| AimPro Mikro T-2 Reflex Sight | `extref://footlong.base/Item/Reflex_MicroT2` |
| Classic HOLOsight | `extref://footlong.base/Reflex_ClassicHolosight` |
| EXP-3 Holographic Sight | `extref://footlong.base/Reflex_EXP3` |
| HC507 Reflex Sight | `extref://footlong.base/Reflex_H507C` |
| HC510 Reflex Sight | `extref://footlong.base/Reflex_H510C` |
| MegaDot Panner Reflex Sight | `extref://footlong.base/Reflex_MegadotPanner` |
| RMR Reflex Sight | `extref://footlong.base/Reflex_RMR` |
| S2 Reflex Sight | `extref://footlong.base/Reflex_S2Sight` |
| SMore Railroad Reflex Sight | `extref://footlong.base/Reflex_SeeMoreRailroad` |
| SRO Reflex Sight | `extref://footlong.base/Reflex_SRO` |

### Sight / Scope (6)

| Name | ID |
|---|---|
| 3x MiniPrism | `extref://footlong.base/Scope_3xMicroprism` |
| ACOS TA31 | `extref://footlong.base/Scope_ACOGTA31` |
| GhostDR 1x/4x Scope | `extref://footlong.base/Scope_GhostDR_1_4x` |
| Mosin 3.5x21mm PU Scope | `extref://footlong.base/Scope_MosinPU` |
| Vertex 1-6x24mm LPVO | `extref://footlong.base/Scope_VRZ_1_6x24mm` |
| Vertex 6-36x56mm HPVO | `extref://footlong.base/Scope_VRZ_6_36x56mm` |

## Explosives

### Hand Grenade (12)

| Name | ID |
|---|---|
| Chaff Grenade | `extref://footlong.base/Grenade_TechChaff` |
| Cleanse Grenade | `extref://footlong.base/Grenade_TechCleanse` |
| Cryo Grenade | `extref://footlong.base/Grenade_TechCryo` |
| Grav Sink Grenade | `extref://footlong.base/Grenade_TechGravSink` |
| M111 Grenade | `extref://footlong.base/Grenade_M111` |
| M67 Grenade | `extref://footlong.base/Grenade_M67` |
| M84 Stun Grenade | `extref://footlong.base/Grenade_M84Stun` |
| Mk 2 Grenade | `extref://footlong.base/Grenade_Mk2` |
| No. 69 Mk1 Grenade | `extref://footlong.base/Grenade_No69` |
| RGO Grenade | `extref://footlong.base/Grenade_RGO` |
| Tech Frag Grenade | `extref://footlong.base/Grenade_TechFrag` |
| Volt Grenade | `extref://footlong.base/Grenade_TechVolt` |

## Firearms

### Pistol / Breech Loading Pistol (14)

| Name | ID |
|---|---|
| Blondie | `extref://footlong.base/Blondie` |
| Contender G2 .22LR | `extref://footlong.base/ContenderG2_22LR` |
| COP .357 Derringer | `extref://footlong.base/COP357Derringer` |
| Double Down Derringer | `extref://footlong.base/DoubleDownDerringer` |
| HS22 Derringer | `extref://footlong.base/HS22Derringer` |
| Lancaster Pistol | `extref://footlong.base/LancasterPistol` |
| Model 6 Derringer | `extref://footlong.base/Model6Derringer` |
| Model 95 Derringer | `extref://footlong.base/Model95Derringer` |
| Nagant M1877 | `extref://footlong.base/NagantM1877` |
| PK1 Derringer | `extref://footlong.base/PK1Derringer` |
| Quadruple Tap | `extref://footlong.base/QuadrupleTap` |
| Rolling Block 1867 Pistol | `extref://footlong.base/RollingBlock1867Pistol` |
| S9R Derringer | `extref://footlong.base/S9RDerringer` |
| Sharps Pepperbox .22 Short | `extref://footlong.base/SharpsPepperbox` |

### Pistol / Machine Pistol (1)

| Name | ID |
|---|---|
| Škorpion vz. 61 (also in Firearms / Rifle / Submachine Gun) | `extref://footlong.base/Vz61Skorpion` |

### Pistol / Revolver (2)

| Name | ID |
|---|---|
| Model 442 .38 Special | `extref://footlong.base/Model442Revolver` |
| Python .357 6" | `extref://footlong.base/PythonRevolver` |

### Pistol / Semi Automatic Pistol (9)

| Name | ID |
|---|---|
| G17 Gen3 9x19mm | `extref://footlong.base/G17Gen3` |
| G22 Gen3 .40S&W | `extref://footlong.base/G22Gen3` |
| G31 Gen3 .357 SIG | `extref://footlong.base/G31Gen3` |
| HPoint .380 | `extref://footlong.base/HPoint380` |
| HPoint .380 Tactical | `extref://footlong.base/HPoint380Tactical` |
| M1911A1 | `extref://footlong.base/M1911A1` |
| M1911A1 Longflopper | `extref://footlong.base/M1911A1Longflopper` |
| Modern 1911 | `extref://footlong.base/Modern1911` |
| PPC .32 ACP | `extref://footlong.base/PPC` |

### Rifle / Bolt Action Rifle (3)

| Name | ID |
|---|---|
| M24A1 | `extref://footlong.base/M24A1` |
| M24A2 | `extref://footlong.base/M24A2` |
| Mosin M91/30 PU | `extref://footlong.base/Mosin9130` |

### Rifle / Breech Loading Rifle (6)

| Name | ID |
|---|---|
| Contender G2 .223 | `extref://footlong.base/ContenderG2_223` |
| Contender G2 .45-70 Govt | `extref://footlong.base/ContenderG2` |
| Martini Henry | `extref://footlong.base/MartiniHenry` |
| Rolling Block Creedmoor | `extref://footlong.base/RollingBlockCreedmoor` |
| Rolling Block Rifle 8x50mmR | `extref://footlong.base/RollingBlockRifle8x50` |
| Trapdoor 1884 | `extref://footlong.base/Trapdoor1884` |

### Rifle / Select Fire Rifle (10)

| Name | ID |
|---|---|
| AK-74 | `extref://footlong.base/AK74` |
| AKM | `extref://footlong.base/AKM` |
| AKMS | `extref://footlong.base/AKMS` |
| AKS-74 | `extref://footlong.base/AKS74` |
| AKS-74U | `extref://footlong.base/AKS74U` |
| M4A1 Carbine | `extref://footlong.base/M4A1` |
| SCAR-H | `extref://footlong.base/SCARH` |
| SCAR-H CQC | `extref://footlong.base/SCARH_CQC` |
| SCAR-L | `extref://footlong.base/SCARL` |
| SCAR-L CQC | `extref://footlong.base/SCARL_CQC` |

### Rifle / Semi Automatic Rifle (4)

| Name | ID |
|---|---|
| FP-15 | `extref://footlong.base/CivFlattopAR15` |
| R10/22 Classic | `extref://footlong.base/R1022Classic` |
| R10/22 Tactical | `extref://footlong.base/R1022Tactical` |
| S2000 Gen3 9x19mm | `extref://footlong.base/S2000` |

### Rifle / Submachine Gun (6)

| Name | ID |
|---|---|
| P90 Tactical | `extref://footlong.base/P90_Tactical` |
| P90 USG | `extref://footlong.base/P90_USG` |
| Sterling Mk4 L2A3 | `extref://footlong.base/SterlingMk4` |
| Sterling Mk5 | `extref://footlong.base/SterlingMk5` |
| Sterling Mk7 | `extref://footlong.base/SterlingMk7` |
| Škorpion vz. 68 | `extref://footlong.base/Vz68Skorpion` |

### Shotgun / Break Action Shotgun (6)

| Name | ID |
|---|---|
| Coach Gun 12ga | `extref://footlong.base/CoachGun12g_Full` |
| Coach Gun 12ga Sawed Off | `extref://footlong.base/CoachGun12g_SawedOff` |
| Coach Gun 12ga Short | `extref://footlong.base/CoachGun12g` |
| Cortari 12ga | `extref://footlong.base/CortariShotgun_12Gauge` |
| Throwback Singleshot 12ga | `extref://footlong.base/ThrowbackSingleShotgun_12Gauge` |
| Throwback Singleshot 20ga | `extref://footlong.base/ThrowbackSingleShotgun_20Gauge` |

### Shotgun / Pump Action Shotgun (3)

| Name | ID |
|---|---|
| Model 37 Extended 12ga | `extref://footlong.base/Model37_Extended` |
| Model 37 Riot 12ga | `extref://footlong.base/Model37` |
| Model 37 Steakout 12ga | `extref://footlong.base/Model37_Stakeout` |

### Shotgun / Select Fire Shotgun (1)

| Name | ID |
|---|---|
| USAS-12 | `extref://footlong.base/USAS12` |

### Shotgun / Semi Automatic Shotgun (1)

| Name | ID |
|---|---|
| SPAS-12 | `extref://footlong.base/SPAS12` |

## Junk

### Document Binders (4)

| Name | ID |
|---|---|
| Document Binder Large | `extref://footlong.base/Item/DocuBinder_Large` |
| Document Binder Medium | `extref://footlong.base/Item/DocuBinder_Medium` |
| Document Binder Small | `extref://footlong.base/Item/DocuBinder_Small` |
| Document Binder Thick | `extref://footlong.base/Item/DocuBinder_Thick` |

### Loot Items (40)

| Name | ID |
|---|---|
| Air Fryer | `extref://footlong.base/LootItem_AirFryer` |
| Air Purifier | `extref://footlong.base/LootItem_AirPurifier` |
| Beer Mug | `extref://footlong.base/Item/LootItem_BeerMug` |
| Clipboard | `extref://footlong.base/Item/LootItem_Clipboard` |
| Coffee Mug | `extref://footlong.base/Item/LootItem_CoffeeMug` |
| Desk Picture Frame | `extref://footlong.base/Item/LootItem_DeskPictureFrame_A` |
| Document Organizer | `extref://footlong.base/Item/LootItem_DocOrganizer_Empty` |
| External HDD | `extref://footlong.base/Item/LootItem_ExternalHDD` |
| Food Tray | `extref://footlong.base/Item/LootItem_FoodTray` |
| Fork | `extref://footlong.base/Item/LootItem_Fork` |
| Full Document Organizer | `extref://footlong.base/Item/LootItem_DocOrganizer_Full` |
| Full Paper Tray | `extref://footlong.base/Item/LootItem_PaperTray_Full` |
| Hair Clippers | `extref://footlong.base/LootItem_HairClippers` |
| Hair Dryer | `extref://footlong.base/LootItem_HairDryer` |
| Juice Glass | `extref://footlong.base/Item/LootItem_JuiceGlass` |
| Large Bowl | `extref://footlong.base/Item/LootItem_Bowl_Large` |
| Large Plate | `extref://footlong.base/Item/LootItem_Plate_Large` |
| Nameplate | `extref://footlong.base/Item/LootItem_Nameplate_A` |
| Napkin Holder | `extref://footlong.base/Item/LootItem_NapkinHolder` |
| Paper Tray | `extref://footlong.base/Item/LootItem_PaperTray_Empty` |
| PC Keyboard | `extref://footlong.base/Item/LootItem_PCKeyboard` |
| PC Mid Tower | `extref://footlong.base/LootItem_PCTalon` |
| PC Mouse | `extref://footlong.base/Item/LootItem_PCMouse` |
| PC Portable | `extref://footlong.base/LootItem_PCFragbox` |
| PC Rack | `extref://footlong.base/LootItem_PCRAK` |
| PC Terminal | `extref://footlong.base/Item/LootItem_PCTerminal` |
| PC Tiki | `extref://footlong.base/LootItem_PCTiki` |
| Pepper Shaker | `extref://footlong.base/Item/LootItem_ShakerPepper` |
| Power Strip | `extref://footlong.base/Item/LootItem_Powerstrip` |
| Salt Shaker | `extref://footlong.base/Item/LootItem_ShakerSalt` |
| Small Bowl | `extref://footlong.base/Item/LootItem_Bowl_Small` |
| Small Plate | `extref://footlong.base/Item/LootItem_Plate_Small` |
| Spoon | `extref://footlong.base/Item/LootItem_Spoon` |
| Stapler | `extref://footlong.base/Item/LootItem_Stapler` |
| Tablet | `extref://footlong.base/LootItem_Tablet` |
| Thermos | `extref://footlong.base/LootItem_Thermos` |
| Toothbrush | `extref://footlong.base/LootItem_Toothbrush` |
| Waste Bin | `extref://footlong.base/Item/LootItem_OfficeWasteBin` |
| Webcam | `extref://footlong.base/Item/LootItem_Webcam` |
| White Noise Machine | `extref://footlong.base/LootItem_WhitenoiseMachine` |

### Sealed Containers (9)

| Name | ID |
|---|---|
| Sealed Container Small | `extref://footlong.base/Item/SealedContainer_Small_Blue` |
| Sealed Container Small | `extref://footlong.base/Item/SealedContainer_Small_Green` |
| Sealed Container Small | `extref://footlong.base/Item/SealedContainer_Small_Orange` |
| Sealed Container Small Narrow | `extref://footlong.base/Item/SealedContainer_SmallNarrow_Blue` |
| Sealed Container Small Narrow | `extref://footlong.base/Item/SealedContainer_SmallNarrow_Green` |
| Sealed Container Small Narrow | `extref://footlong.base/Item/SealedContainer_SmallNarrow_Orange` |
| Sealed Container Small Wide | `extref://footlong.base/Item/SealedContainer_SmallWide_Blue` |
| Sealed Container Small Wide | `extref://footlong.base/Item/SealedContainer_SmallWide_Green` |
| Sealed Container Small Wide | `extref://footlong.base/Item/SealedContainer_SmallWide_Orange` |

### Squottles (12)

| Name | ID |
|---|---|
| Cell Squottle Medium | `extref://footlong.base/Item/CellSquottle_Medium` |
| Cell Squottle Small | `extref://footlong.base/Item/CellSquottle_Short` |
| Cell Squottle Tall | `extref://footlong.base/Item/CellSquottle_Tall` |
| Chem Squottle Medium | `extref://footlong.base/Item/ChemSquottle_Medium` |
| Chem Squottle Small | `extref://footlong.base/Item/ChemSquottle_Short` |
| Chem Squottle Tall | `extref://footlong.base/Item/ChemSquottle_Tall` |
| Gas Squottle Medium | `extref://footlong.base/Item/GasSquottle_Medium` |
| Gas Squottle Small | `extref://footlong.base/Item/GasSquottle_Short` |
| Gas Squottle Tall | `extref://footlong.base/Item/GasSquottle_Tall` |
| Gel Squottle Medium | `extref://footlong.base/Item/GelSquottle_Medium` |
| Gel Squottle Small | `extref://footlong.base/Item/GelSquottle_Short` |
| Gel Squottle Tall | `extref://footlong.base/Item/GelSquottle_Tall` |

## Melee Weapons

### Improvised (12)

| Name | ID |
|---|---|
| Cleaver | `extref://footlong.base/Cleaver` |
| Crowbar | `extref://footlong.base/Crowbar` |
| Fire Axe | `extref://footlong.base/FireAxe` |
| Hammer | `extref://footlong.base/Hammer` |
| Hatchet | `extref://footlong.base/Hatchet` |
| Ice Axe | `extref://footlong.base/IceAxe` |
| Kitchen Knife | `extref://footlong.base/KitchenKnife` |
| Pipe Wrench | `extref://footlong.base/PipeWrench` |
| Pocket Knife | `extref://footlong.base/PocketKnife` |
| Screwdriver | `extref://footlong.base/Screwdriver` |
| Short Sledgehammer | `extref://footlong.base/ShortSledge` |
| Utility Knife | `extref://footlong.base/UtilityKnife` |

### Meme (3)

| Name | ID |
|---|---|
| Brass Knuckles (BEAT) | `extref://footlong.base/BrassKnuckles_Beat` |
| Brass Knuckles (MEAT) | `extref://footlong.base/BrassKnuckles_Meat` |
| Sosig Rapier | `extref://footlong.base/SosigRapier` |

### Tactical (9)

| Name | ID |
|---|---|
| Kabartana | `extref://footlong.base/Kabartana` |
| Kabartana Double Sided | `extref://footlong.base/KabartanaDoubleSided` |
| Kukri | `extref://footlong.base/Kukri` |
| M3 Trench Knife | `extref://footlong.base/M3TrenchKnife` |
| Nightstick | `extref://footlong.base/Nightstick` |
| Tactical Hammer-Axe | `extref://footlong.base/TacHammerAxe` |
| Tactical Karambit | `extref://footlong.base/TacKarambit` |
| Tactical Sickle | `extref://footlong.base/TacSickle` |
| Tactical Tomahawk | `extref://footlong.base/TacTomahawk` |

### Thrown (2)

| Name | ID |
|---|---|
| Shuriken | `extref://footlong.base/Shuriken` |
| Steel Throwing Knife | `extref://footlong.base/SteelThrowingKnife` |

## Props

### Target / Ballistic Blocks (16)

| Name | ID |
|---|---|
| Ballistic Block Aluminum 10mm | `extref://footlong.base/BallisticBlock_Aluminium_10mm` |
| Ballistic Block Aluminum 20mm | `extref://footlong.base/BallisticBlock_Aluminium_20mm` |
| Ballistic Block Armor Steel 1/4" | `extref://footlong.base/BallisticBlock_AR500Steel_6_35mm` |
| Ballistic Block Armor Steel 1/8" | `extref://footlong.base/BallisticBlock_AR500Steel_3_175mm` |
| Ballistic Block Concrete 10mm | `extref://footlong.base/BallisticBlock_Concrete_10mm` |
| Ballistic Block Concrete 25mm | `extref://footlong.base/BallisticBlock_Concrete_25mm` |
| Ballistic Block Concrete 50mm | `extref://footlong.base/BallisticBlock_Concrete_50mm` |
| Ballistic Block Drywall 1/2" | `extref://footlong.base/BallisticBlock_Drywall_12_7mm` |
| Ballistic Block Drywall 1/4" | `extref://footlong.base/BallisticBlock_Drywall_6_35mm` |
| Ballistic Block Meat 150mm | `extref://footlong.base/BallisticBlock_Meat_150mm` |
| Ballistic Block Meat 300mm | `extref://footlong.base/BallisticBlock_Meat_300mm` |
| Ballistic Block Mild Steel 10mm | `extref://footlong.base/BallisticBlock_MildSteel_10mm` |
| Ballistic Block Mild Steel 3mm | `extref://footlong.base/BallisticBlock_MildSteel_3mm` |
| Ballistic Block Mild Steel 5mm | `extref://footlong.base/BallisticBlock_MildSteel_5mm` |
| Ballistic Block Wood 24mm | `extref://footlong.base/BallisticBlock_Wood_24mm` |
| Ballistic Block Wood 48mm | `extref://footlong.base/BallisticBlock_Wood_48mm` |

## Resources and Modules

### Meat, Metal and Mustard (14)

| Name | ID |
|---|---|
| Meat Chunk Large | `extref://footlong.base/Item/MeatChunk_Large` |
| Meat Chunk Small | `extref://footlong.base/Item/MeatChunk_Small` |
| Meat Container Large | `extref://footlong.base/MeatContainer_Large` |
| Meat Container Medium | `extref://footlong.base/MeatContainer_Medium` |
| Meat Container Small | `extref://footlong.base/MeatContainer_Small` |
| Metal Container Large | `extref://footlong.base/MetalContainer_Large` |
| Metal Container Medium | `extref://footlong.base/MetalContainer_Medium` |
| Metal Container Small | `extref://footlong.base/MetalContainer_Small` |
| Metal Cube | `extref://footlong.base/Item/MetalCube` |
| Mustard Blob Large | `extref://footlong.base/Item/MustardBlob_Large` |
| Mustard Blob Small | `extref://footlong.base/Item/MustardBlob_Small` |
| Mustard Container Large | `extref://footlong.base/MustardContainer_Large` |
| Mustard Container Medium | `extref://footlong.base/MustardContainer_Medium` |
| Mustard Container Small | `extref://footlong.base/MustardContainer_Small` |

### Modules (16)

| Name | ID |
|---|---|
| Actuator | `extref://footlong.base/Module_Actuator` |
| Capacitor Bank | `extref://footlong.base/Module_CapacitorBank` |
| Cogbox | `extref://footlong.base/Module_Cogbox` |
| Filter | `extref://footlong.base/Module_Filter` |
| Fuse | `extref://footlong.base/Module_Fuse` |
| Gasket | `extref://footlong.base/Module_Gasket` |
| Heatsink | `extref://footlong.base/Module_Heatsink` |
| Ignitor | `extref://footlong.base/Module_Ignitor` |
| Manifold | `extref://footlong.base/Module_Manifold` |
| Pump | `extref://footlong.base/Module_Pump` |
| Receiver | `extref://footlong.base/Module_Receiver` |
| Regulator | `extref://footlong.base/Module_Regulator` |
| Relay | `extref://footlong.base/Module_Relay` |
| Sensor | `extref://footlong.base/Module_Sensor` |
| Stabilizer | `extref://footlong.base/Module_Stabilizer` |
| Synthcoil | `extref://footlong.base/Module_Synthcoil` |

## Round Containers

### Clip (1)

| Name | ID |
|---|---|
| Mosin 5rd Stripper Clip | `extref://footlong.base/Item/StripperClip_Mosin` |

### Magazine (52)

| Name | ID |
|---|---|
| AK 10rd Stamped Magazine | `extref://footlong.base/AKMagazine_762x39_Stamped10rd` |
| AK 20rd Stamped Magazine | `extref://footlong.base/AKMagazine_762x39_Stamped20rd` |
| AK 30rd 6L10 Bakelite Magazine | `extref://footlong.base/AKMagazine_762x39_Bakelite30rd` |
| AK 30rd Stamped Magazine | `extref://footlong.base/AKMagazine_762x39_Stamped30rd` |
| AK 40rd 6L33 Bakelite Magazine | `extref://footlong.base/AKMagazine_762x39_Bakelite40rd` |
| AK 40rd Stamped Magazine | `extref://footlong.base/AKMagazine_762x39_Stamped40rd` |
| AK-74 10rd Molot Magazine | `extref://footlong.base/AK74Magazine_545x39_Molot10rd` |
| AK-74 20rd Polyamide Magazine | `extref://footlong.base/AK74Magazine_545x39_Polyamide20rd` |
| AK-74 30rd 6L20 Bakelite Magazine | `extref://footlong.base/AK74Magazine_545x39_Bakelite30rd` |
| AK-74 30rd 6L23 Plum Magazine | `extref://footlong.base/AK74Magazine_545x39_Plum30rd` |
| AK-74 30rd 6L23 Polymer Magazine | `extref://footlong.base/AK74Magazine_545x39_Polymer30rd` |
| AK-74 45rd 6L18 Bakelite Magazine | `extref://footlong.base/AK74Magazine_545x39_Bakelite45rd` |
| G17 9mm 17rd Magazine | `extref://footlong.base/GPistol_9mm_17rd_Magazine` |
| G22 15rd Magazine | `extref://footlong.base/GPistol_40SW_15rd_Magazine` |
| G31 15rd Magazine | `extref://footlong.base/GPistol_357SIG_15rd_Magazine` |
| HPoint .380 10rd Magazine | `extref://footlong.base/HPoint380_Magazine_10rd` |
| HPoint .380 8rd Magazine | `extref://footlong.base/HPoint380_Magazine_8rd` |
| M1911 8rd Magazine | `extref://footlong.base/M1911_8rd_Magazine` |
| M1911A1 7rd Magazine | `extref://footlong.base/M1911A1_7rd_Magazine` |
| M24A2 Magazine | `extref://footlong.base/Magazine_M24A2` |
| P90 50rd Magazine | `extref://footlong.base/Item/P90Magazine` |
| PPC .32 ACP 7rd magazine | `extref://footlong.base/PPC_Magazine` |
| R10/22 10rd Magazine | `extref://footlong.base/R1022_Magazine_10rd` |
| R10/22 110rd Drum Magazine | `extref://footlong.base/R1022_Magazine_110rd` |
| R10/22 25rd Magazine | `extref://footlong.base/R1022_Magazine_25rd` |
| R10/22 50rd Drum Magazine | `extref://footlong.base/R1022_Magazine_50rd` |
| SCAR-H 10rd Magazine | `extref://footlong.base/SCARH_Magazine10rd` |
| SCAR-H 10rd Magazine Tan | `extref://footlong.base/SCARH_Magazine10rd_FDE` |
| SCAR-H 20rd Magazine | `extref://footlong.base/SCARH_Magazine20rd` |
| SCAR-H 20rd Magazine Tan | `extref://footlong.base/SCARH_Magazine20rd_FDE` |
| STANAG BBnB PentaMag 50rd | `extref://footlong.base/Magazine_BBBPentamag` |
| STANAG Polymag 10rd | `extref://footlong.base/Magazine_PM_10rd` |
| STANAG Polymag 20rd | `extref://footlong.base/Magazine_PM_20rd` |
| STANAG Polymag 30rd | `extref://footlong.base/Magazine_PM_30rd` |
| STANAG Polymag 30rd Tan | `extref://footlong.base/Magazine_PM_30rd_FDE` |
| STANAG Polymag 40rd | `extref://footlong.base/Magazine_PM_40rd` |
| STANAG Polymag Window 30rd | `extref://footlong.base/Magazine_PMWindow_30rd` |
| STANAG Polymag Window 30rd Coupled | `extref://footlong.base/Magazine_PMWindow_30rd_Coupled` |
| STANAG Polymag Window 30rd Tan | `extref://footlong.base/Magazine_PMWindow_30rd_FDE` |
| STANAG USGI 20rd | `extref://footlong.base/Magazine_USGI_20rd` |
| STANAG USGI 30rd | `extref://footlong.base/Magazine_USGI_30rd` |
| STANAG USGI 30rd EPM | `extref://footlong.base/Magazine_USGI_30rd_EPM` |
| Sterling 10rd Magazine | `extref://footlong.base/SterlingShortMagazine` |
| Sterling 34rd Coupled Magazines | `extref://footlong.base/SterlingCoupledMagazine` |
| Sterling 34rd Magazine | `extref://footlong.base/SterlingStandardMagazine` |
| USAS-12 10rd Magazine | `extref://footlong.base/USAS12_BoxMagazine` |
| USAS-12 20rd Drum | `extref://footlong.base/USAS12_DrumMagazine` |
| Škorpion 10rd .32ACP Magazine | `extref://footlong.base/Vz61Skorpion_Magazine_10rd` |
| Škorpion 10rd 9x19mm Magazine | `extref://footlong.base/Vz68Skorpion_Magazine_10rd` |
| Škorpion 20rd .32ACP Magazine | `extref://footlong.base/Vz61Skorpion_Magazine_20rd` |
| Škorpion 20rd 9x19mm Magazine | `extref://footlong.base/Vz68Skorpion_Magazine_20rd` |
| Škorpion 30rd 9x19mm Magazine | `extref://footlong.base/Vz68Skorpion_Magazine_30rd` |

### Speedloader (2)

| Name | ID |
|---|---|
| HK-6 .38/357 Speedloader | `extref://footlong.base/Speedloader_HKS_357_38_6round` |
| SLV .38/357 Speedloader | `extref://footlong.base/Speedloader_SLV_357_38_6round` |

## Rounds

### Anti Materiel Round (1)

| Name | ID |
|---|---|
| .50 BMG M33 FMJ | `extref://footlong.base/Round_50BMG_FMJ_M33` |

### Full Power Round (25)

| Name | ID |
|---|---|
| .338 Lapua Magnum 248gr AP | `extref://footlong.base/Round_338LapuaMagnum_AP_248gr` |
| .338 Lapua Magnum 250gr FMJ | `extref://footlong.base/Round_338LapuaMagnum_FMJ_250gr` |
| .338 Lapua Magnum 253gr API | `extref://footlong.base/Round_338LapuaMagnum_API_253gr` |
| .45-70 Govt. 300gr +P JHP | `extref://footlong.base/Round_45_70Govt_JHP_300gr_PlusP` |
| .45-70 Govt. 300gr JHP | `extref://footlong.base/Round_45_70Govt_JHP_300gr` |
| .45-70 Govt. 405gr LRNFP | `extref://footlong.base/Round_45_70Govt_LRNFP` |
| .45-70 Govt. 405gr Tracer LRNFP | `extref://footlong.base/Round_45_70Govt_LRNFPTracer` |
| .45-70 Govt. 730gr Subsonic WFN | `extref://footlong.base/Round_45_70Govt_WFN_730gr_Subsonic` |
| .45-70 Govt. Blank | `extref://footlong.base/Round_45_70Govt_Blank` |
| .45-70 Govt. Frangible | `extref://footlong.base/Round_45_70Govt_Frangible` |
| .577/450 Martini-Henry Frangible | `extref://footlong.base/Round_577_450MartiniHenry_Frangible` |
| .577/450 Martini-Henry Mk2 LRN | `extref://footlong.base/Round_577_450MartiniHenry_LRN_Mk2` |
| 7.62x51mm Frangible | `extref://footlong.base/Round_762x51mm_Frangible` |
| 7.62x51mm M118LR Match OTM | `extref://footlong.base/Round_762x51mm_FMJ_M118LR` |
| 7.62x51mm M61 AP | `extref://footlong.base/Round_762x51mm_AP_M61` |
| 7.62x51mm M62 Tracer FMJ | `extref://footlong.base/Round_762x51mm_FMJTracer_M62` |
| 7.62x51mm M80 FMJ | `extref://footlong.base/Round_762x51mm_FMJ_M80` |
| 7.62x51mm M993 AP | `extref://footlong.base/Round_762x51mm_AP_M993` |
| 7.62x54mmR 7N1 PS FMJ | `extref://footlong.base/Round_762x54mmR_FMJ_PS` |
| 7.62x54mmR 7N37 BS AP | `extref://footlong.base/Round_762x54mmR_AP_BS` |
| 7.62x54mmR Frangible | `extref://footlong.base/Round_762x54mmR_Frangible` |
| 7.62x54mmR T46 Tracer FMJ | `extref://footlong.base/Round_762x54mmR_FMJT_T46` |
| 8x50mmR Lebel Balle M FMJ | `extref://footlong.base/Round_8x50mmR_FMJ_BalleM` |
| 8x50mmR Lebel Balle N FMJ | `extref://footlong.base/Round_8x50mmR_FMJ_BalleN` |
| 8x50mmR Lebel Frangible | `extref://footlong.base/Round_8x50mmR_Frangible` |

### Intermediate Round (26)

| Name | ID |
|---|---|
| 5.45x39mm 7BT4 AP Tracer | `extref://footlong.base/Round_545x39mm_APTracer_7BT4` |
| 5.45x39mm 7N22 BP AP | `extref://footlong.base/Round_545x39mm_AP_7N22_BP` |
| 5.45x39mm 7N40 AP | `extref://footlong.base/Round_545x39mm_AP_7N40` |
| 5.45x39mm 7N6 PS FMJ | `extref://footlong.base/Round_545x39mm_FMJ_7N6_PS` |
| 5.45x39mm 7T3 Tracer FMJ | `extref://footlong.base/Round_545x39mm_FMJTracer_7T3` |
| 5.45x39mm 7U1 Subsonic FMJ | `extref://footlong.base/Round_545x39mm_FMJ_7U1` |
| 5.45x39mm Frangible | `extref://footlong.base/Round_545x39mm_Frangible` |
| 5.56x45mm Frangible | `extref://footlong.base/Round_556x45mm_Frangible` |
| 5.56x45mm M193 FMJ | `extref://footlong.base/Round_556x45mm_FMJ_M193` |
| 5.56x45mm M196 Tracer FMJ | `extref://footlong.base/Round_556x45mm_FMJTracer_M196` |
| 5.56x45mm M855 FMJ | `extref://footlong.base/Round_556x45mm_FMJ_M855` |
| 5.56x45mm M855A1 AP | `extref://footlong.base/Round_556x45mm_AP_M855A1` |
| 5.56x45mm M856 Tracer FMJ | `extref://footlong.base/Round_556x45mm_FMJTracer_M856` |
| 5.56x45mm M856A1 Tracer FMJ | `extref://footlong.base/Round_556x45mm_FMJTracer_M856A1` |
| 5.56x45mm M995 AP | `extref://footlong.base/Round_556x45mm_AP_M995` |
| 5.56x45mm Mk262 Mod 1 OTM | `extref://footlong.base/Round_556x45mm_FMJ_Mk262Mod1` |
| 5.56x45mm Subsonic 77gr OTM | `extref://footlong.base/Round_556x45mm_FMJSubsonic_77gr` |
| 7.62x39mm 125gr JSP | `extref://footlong.base/Round_762x39mm_JSP_125gr` |
| 7.62x39mm BP AP | `extref://footlong.base/Round_762x39mm_AP_BP` |
| 7.62x39mm BZ API | `extref://footlong.base/Round_762x39mm_API_BZ` |
| 7.62x39mm Frangible | `extref://footlong.base/Round_762x39mm_Frangible` |
| 7.62x39mm LTC AP | `extref://footlong.base/Round_762x39mm_AP_LTC` |
| 7.62x39mm M67 FMJ | `extref://footlong.base/Round_762x39mm_FMJ_M67` |
| 7.62x39mm PS FMJ | `extref://footlong.base/Round_762x39mm_FMJ_PS` |
| 7.62x39mm T45 Tracer FMJ | `extref://footlong.base/Round_762x39mm_FMJTracer_T45` |
| 7.62x39mm US Subsonic FMJ | `extref://footlong.base/Round_762x39mm_FMJSubsonic_US` |

### Pistol Round (54)

| Name | ID |
|---|---|
| .22 Hornet 45gr JSP | `extref://footlong.base/Round_22Hornet_JSP_45gr` |
| .22 Hornet Frangible | `extref://footlong.base/Round_22Hornet_Frangible` |
| .22 Hornet M196 Tracer FMJ | `extref://footlong.base/Round_22Hornet_FMJTracer_M196` |
| .22 Hornet M65 FMJ | `extref://footlong.base/Round_22Hornet_FMJ_M65` |
| .22WMR 40gr FMJ | `extref://footlong.base/Round_22WMR_FMJ_40gr` |
| .22WMR Frangible | `extref://footlong.base/Round_22WMR_Frangible` |
| .32 ACP 71gr FMJ | `extref://footlong.base/Round_32ACP_FMJ_71gr` |
| .32 ACP Frangible | `extref://footlong.base/Round_32ACP_Frangible` |
| .357 Magnum 154gr JHP +P | `extref://footlong.base/Round_357Magnum_JHP_154gr_PlusP` |
| .357 Magnum 158gr JSP | `extref://footlong.base/Round_357Magnum_JSP_158gr` |
| .357 Magnum Frangible | `extref://footlong.base/Round_357Magnum_Frangible` |
| .357SIG 125gr FMJ | `extref://footlong.base/Round_357SIG_FMJ_125gr` |
| .357SIG 125gr JHP | `extref://footlong.base/Round_357SIG_JHP_125gr` |
| .357SIG Frangible | `extref://footlong.base/Round_357SIG_Frangible` |
| .38 Special 125gr JHP | `extref://footlong.base/Round_38Special_JHP_125gr` |
| .38 Special 125gr JHP +P | `extref://footlong.base/Round_38Special_JHP_125gr_PlusP` |
| .38 Special 130gr FMJ | `extref://footlong.base/Round_38Special_FMJ_130gr` |
| .38 Special 158gr LRN | `extref://footlong.base/Round_38Special_LRN_158gr` |
| .38 Special Frangible | `extref://footlong.base/Round_38Special_Frangible` |
| .380 ACP 90gr JHP | `extref://footlong.base/Round_380ACP_JHP_90gr` |
| .380 ACP 90gr JHP +P | `extref://footlong.base/Round_380ACP_JHP_90gr_PlusP` |
| .380 ACP 95gr FMJ | `extref://footlong.base/Round_380ACP_FMJ_95gr` |
| .380 ACP Frangible | `extref://footlong.base/Round_380ACP_Frangible` |
| .40S&W 155gr JHP +P | `extref://footlong.base/Round_40SW_JHP_155gr_PlusP` |
| .40S&W 180gr FMJ | `extref://footlong.base/Round_40SW_FMJ_180gr` |
| .40S&W 180gr JHP | `extref://footlong.base/Round_40SW_JHP_180gr` |
| .40S&W Frangible | `extref://footlong.base/Round_40SW_Frangible` |
| .45 ACP 230gr JHP | `extref://footlong.base/Round_45ACP_JHP_230gr` |
| .45 ACP 230gr JHP +P | `extref://footlong.base/Round_45ACP_JHP_230gr_PlusP` |
| .45 ACP Frangible | `extref://footlong.base/Round_45ACP_Frangible` |
| .45 ACP M1 Tracer FMJ | `extref://footlong.base/Round_45ACP_FMJTracer_M1` |
| .45 ACP M1911 FMJ | `extref://footlong.base/Round_45ACP_FMJ_M1911` |
| .455 Webley Frangible | `extref://footlong.base/Round_455Webley_Frangible` |
| .455 Webley MkII LRN | `extref://footlong.base/Round_455Webley_LRN_MkII` |
| .50 Remington Black Powder Frangible | `extref://footlong.base/Round_50RemingtonBlackPowder_Frangible` |
| .50 Remington Black Powder M1868 LRN | `extref://footlong.base/Round_50RemingtonBlackPowder_LRN_M1868` |
| .500 S&W 300gr THP | `extref://footlong.base/Round_500SW_THP_300gr` |
| .500 S&W 325gr SJSP | `extref://footlong.base/Round_500SW_SJSP_325gr` |
| .500 S&W 350gr JHP | `extref://footlong.base/Round_500SW_JHP_350gr` |
| .500 S&W Magnum Frangible | `extref://footlong.base/Round_500SW_Frangible` |
| 5.7x28mm Frangible | `extref://footlong.base/Round_57x28_Frangible` |
| 5.7x28mm L191 AP Tracer | `extref://footlong.base/Round_57x28_APTracer_L191` |
| 5.7x28mm SB193 Subsonic FMJ | `extref://footlong.base/Round_57x28_FMJSubsonic_SB193` |
| 5.7x28mm SS190 AP | `extref://footlong.base/Round_57x28_AP_SS190` |
| 5.7x28mm SS192 FMJ | `extref://footlong.base/Round_57x28_FMJ_SS192` |
| 9mm Belgian Frangible | `extref://footlong.base/Round_9mmBelgian_Frangible` |
| 9mm Belgian LRN | `extref://footlong.base/Round_9mmBelgian_LRN` |
| 9x19mm 115gr FMJ | `extref://footlong.base/Round_9x19mm_FMJ_115gr` |
| 9x19mm 115gr Tracer FMJ | `extref://footlong.base/Round_9x19mm_FMJTracer_115gr` |
| 9x19mm 124gr JHP +P | `extref://footlong.base/Round_9x19mm_JHP_HST124_PlusP` |
| 9x19mm 147gr JHP | `extref://footlong.base/Round_9x19mm_JHP_HST147` |
| 9x19mm 7N21 AP | `extref://footlong.base/Round_9x19mm_AP_7N21` |
| 9x19mm Frangible | `extref://footlong.base/Round_9x19mm_Frangible` |
| 9x19mm M882 FMJ | `extref://footlong.base/Round_9x19mm_FMJ_M882` |

### Shotgun Shell (19)

| Name | ID |
|---|---|
| .410 Bore #000 Buck | `extref://footlong.base/Round_410Bore_000Buck` |
| .410 Bore #000 Buck Frangible | `extref://footlong.base/Round_410Bore_Frangible` |
| .410 Bore #4 Shot | `extref://footlong.base/Round_410Bore_No4Shot` |
| 12 Gauge 1¾ #4 Buck | `extref://footlong.base/Round_12GA_1_75_No4Buck` |
| 12 Gauge 1¾ Lead Slug | `extref://footlong.base/Round_12GA_1_75_LeadRoundSlug` |
| 12 Gauge 2¾ #00 Buck | `extref://footlong.base/Round_12GA_2_75_00Buck` |
| 12 Gauge 2¾ #00 Buck Magnum | `extref://footlong.base/Round_12GA_2_75_00BuckMagnum` |
| 12 Gauge 2¾ #4 Shot Magnum | `extref://footlong.base/Round_12GA_2_75_No4ShotMagnum` |
| 12 Gauge 2¾ 1oz Lead Slug | `extref://footlong.base/Round_12GA_2_75_LeadRoundSlug` |
| 12 Gauge 2¾ Frangible #00 Buck | `extref://footlong.base/Round_12GA_2_75_00BuckFrangible` |
| 12 Gauge 3½ #00 Buck Magnum | `extref://footlong.base/Round_12GA_3_5_00BuckMagnum` |
| 16 Gauge 2¾ #1 Buck | `extref://footlong.base/Round_16GA_2_75_No1Buck` |
| 16 Gauge 2¾ #4 Shot | `extref://footlong.base/Round_16GA_2_75_No4Shot` |
| 16 Gauge 2¾ Frangible #1 Buck | `extref://footlong.base/Round_16GA_2_75_Frangible` |
| 16 Gauge 2¾ Lead Slug | `extref://footlong.base/Round_16GA_2_75_LeadRoundSlug` |
| 20 Gauge 2¾ #00 Buck | `extref://footlong.base/Round_20GA_2_75_00Buck` |
| 20 Gauge 2¾ #3 Buck | `extref://footlong.base/Round_20GA_2_75_No3Buck` |
| 20 Gauge 2¾ Frangible #00 Buck | `extref://footlong.base/Round_20GA_2_75_Frangible00Buck` |
| 20 Gauge 2¾ Lead Slug | `extref://footlong.base/Round_20GA_2_75_LeadSlug` |

### Tiny Round (11)

| Name | ID |
|---|---|
| .22 Short 29gr LRN | `extref://footlong.base/Round_22Short_LRN` |
| .22 Short Frangible | `extref://footlong.base/Round_22Short_Frangible` |
| .22LR #12 Shot | `extref://footlong.base/Round_22LR_No12Shotshell` |
| .22LR 32gr Hyper Velocity CPHP | `extref://footlong.base/Round_22LR_HVCPHP_32gr` |
| .22LR 36gr CPHP | `extref://footlong.base/Round_22LR_CPHP_36gr` |
| .22LR 40gr CPRN | `extref://footlong.base/Round_22LR_CPRN_40gr` |
| .22LR 40gr LRN | `extref://footlong.base/Round_22LR_StandardVelocity40grLRN` |
| .22LR 40gr Tracer LRN | `extref://footlong.base/Round_22LR_TracerLRN` |
| .22LR Frangible | `extref://footlong.base/Round_22LR_Frangible` |
| .41 Short Frangible | `extref://footlong.base/Round_41Short_Frangible` |
| .41 Short LRN | `extref://footlong.base/Round_41Short_Lead` |

## Sosig

### Sosig Gun (25)

| Name | ID |
|---|---|
| Sosig AA12 | `extref://footlong.base/SosigGun_AA12` |
| Sosig AA12 Suppressed | `extref://footlong.base/Item/SosigGun_AA12_Suppressed` |
| Sosig Deagle | `extref://footlong.base/SosigGun_Deagle` |
| Sosig Deagle Suppressed | `extref://footlong.base/Item/SosigGun_Deagle_Suppressed` |
| Sosig M1014 | `extref://footlong.base/SosigGun_M1014` |
| Sosig M1014 Suppressed | `extref://footlong.base/Item/SosigGun_M1014_Suppressed` |
| Sosig M870 | `extref://footlong.base/SosigGun_M870` |
| Sosig M870 Suppressed | `extref://footlong.base/Item/SosigGun_M870_Suppressed` |
| Sosig M9 | `extref://footlong.base/SosigGun_M9` |
| Sosig M9 Suppressed | `extref://footlong.base/Item/SosigGun_M9_Suppressed` |
| Sosig Mk17 | `extref://footlong.base/SosigGun_Scar17` |
| Sosig Mk17 Suppressed | `extref://footlong.base/Item/SosigGun_Scar17_Suppressed` |
| Sosig Mk18 | `extref://footlong.base/SosigGun_Mk18CQB` |
| Sosig Mk18 Suppressed | `extref://footlong.base/Item/SosigGun_Mk18CQB_Suppressed` |
| Sosig MP7 | `extref://footlong.base/SosigGun_MP7` |
| Sosig MP7 Suppressed | `extref://footlong.base/Item/SosigGun_MP7_Suppressed` |
| Sosig Nanite Launcher | `extref://footlong.base/Item/SosigGun_NaniteGrenadeLauncher` |
| Sosig R40DS | `extref://footlong.base/SosigGun_R40DS` |
| Sosig R40DS Suppressed (Somehow) | `extref://footlong.base/Item/SosigGun_R40DS_Suppressed` |
| Sosig R700 | `extref://footlong.base/SosigGun_R700` |
| Sosig R700 Suppressed | `extref://footlong.base/Item/SosigGun_R700_Suppressed` |
| Sosig SMG45 | `extref://footlong.base/SosigGun_Vector45` |
| Sosig SMG45 Suppressed | `extref://footlong.base/Item/SosigGun_Vector45_Suppressed` |
| Sosig SMG9k | `extref://footlong.base/SosigGun_APC9k` |
| Sosig SMG9k Suppressed | `extref://footlong.base/Item/SosigGun_APC9k_Suppressed` |

### Sosig Melee Weapon (7)

| Name | ID |
|---|---|
| Sosig Machete | `extref://footlong.base/Item/SosigMelee_Machete` |
| Sosig Nanite Club 1 | `extref://footlong.base/Item/SosigMelee_NaniteClub01` |
| Sosig Nanite Club 2 | `extref://footlong.base/Item/SosigMelee_NaniteClub02` |
| Sosig Nanite Club 3 | `extref://footlong.base/Item/SosigMelee_NaniteClub03` |
| Sosig Nanite Knife | `extref://footlong.base/Item/SosigMelee_NaniteKnife` |
| Sosig Nanite Sledge | `extref://footlong.base/Item/SosigMelee_NaniteSledge` |
| Sosig Nightstick | `extref://footlong.base/SosigMelee_Nightstick` |

## Tools and Toys

### General (1)

| Name | ID |
|---|---|
| ScanR | `extref://footlong.base/Item/ScanR` |

### Dev Tools (2)

| Name | ID |
|---|---|
| 5kg Tungsten Cube | `extref://footlong.base/Item/5kgTungstenCube` |
| MapR | `extref://footlong.base/Item/MapR` |

### Horseshoes (2)

| Name | ID |
|---|---|
| Horseshoe | `extref://footlong.base/Horseshoe` |
| Rusted Horseshoe | `extref://footlong.base/RustedHorseshoe` |

### Power Ups (9)

| Name | ID |
|---|---|
| Cleanse Capsule | `extref://footlong.base/Item/PowerupCapsule_Cleanse` |
| Float Capsule | `extref://footlong.base/PowerupCapsule_Float` |
| Ghost Capsule | `extref://footlong.base/PowerupCapsule_Ghost` |
| Health Capsule | `extref://footlong.base/PowerupCapsule_Health` |
| Infinite Ammo Capsule | `extref://footlong.base/PowerupCapsule_InfiniteAmmo` |
| Muscle Meat Capsule | `extref://footlong.base/PowerupCapsule_MuscleMeat` |
| Quad Damage Capsule | `extref://footlong.base/PowerupCapsule_QuadDamage` |
| Shield Capsule | `extref://footlong.base/PowerupCapsule_Shield` |
| Slowmo Capsule | `extref://footlong.base/Item/PowerupCapsule_Slowmo` |

## Wearables

### Head (5)

| Name | ID |
|---|---|
| Face Shield | `extref://footlong.base/SosigHeadwear_FaceShield` |
| Old Gas Mask 1 | `extref://footlong.base/SosigHeadwear_OldGasMask1` |
| Old Gas Mask 2 | `extref://footlong.base/SosigHeadwear_OldGasMask2` |
| Old Gas Mask 3 | `extref://footlong.base/SosigHeadwear_OldGasMask3` |
| Operator Gas Mask | `extref://footlong.base/SosigHeadwear_OperatorGasmask` |

### Head / Eyewear (11)

| Name | ID |
|---|---|
| Bookish Glasses | `extref://footlong.base/Item/SClothing_Glasses_Bookish` |
| Engineer Glasses | `extref://footlong.base/Item/SClothing_Glasses_Engineer` |
| Keyhole Glasses | `extref://footlong.base/Item/SClothing_Glasses_Keyhole` |
| KnitNight Glasses | `extref://footlong.base/Item/SClothing_Glasses_KnitNight` |
| Librarian Glasses | `extref://footlong.base/Item/SClothing_Glasses_Librarian` |
| Light Eyepro | `extref://footlong.base/SosigHeadwear_LightEyepro` |
| Medium Eyepro | `extref://footlong.base/SosigHeadwear_MediumEyepro` |
| Retro Glasses | `extref://footlong.base/Item/SClothing_Glasses_Retro` |
| Round Glasses | `extref://footlong.base/Item/SClothing_Glasses_Round` |
| Scholar Glasses | `extref://footlong.base/Item/SClothing_Glasses_Scholar` |
| Tiny Glasses | `extref://footlong.base/Item/SClothing_Glasses_Tiny` |

### Head / Helmet (3)

| Name | ID |
|---|---|
| Hard Hat | `extref://footlong.base/SosigHeadwear_HardHat` |
| Light Helmet | `extref://footlong.base/SosigHeadwear_LightHelmet` |
| Medium Helmet | `extref://footlong.base/SosigHeadwear_MediumHelmet` |

### Outfit (1)

| Name | ID |
|---|---|
| Handy Outfit | `extref://footlong.base/Item/Outfit_Handy` |

### Torso / Armor (6)

| Name | ID |
|---|---|
| Operator Light Vest | `extref://footlong.base/Item/OperatorLightRig` |
| Operator Officer Chest Rig | `extref://footlong.base/Item/OperatorOfficerRig` |
| Operator Rifler Chest Rig | `extref://footlong.base/Item/OperatorRiflerRig` |
| Scout Chest Rig | `extref://footlong.base/Item/ScoutRig` |
| SoSec Chest Rig | `extref://footlong.base/Item/SoSecRig` |
| Utility Chest Rig | `extref://footlong.base/Item/UtilityRig` |

### Torso / Backpack (12)

| Name | ID |
|---|---|
| Bandito Backpack | `extref://footlong.base/Item/SosigBackpack_Bandito` |
| Dump Pouch Large | `extref://footlong.base/Item/DumpPouch_Large_Camo` |
| Dump Pouch Small | `extref://footlong.base/Item/DumpPouch_Small_Camo` |
| Food Backpack | `extref://footlong.base/Item/SosigBackpack_FoodBag` |
| HEDC Backpack | `extref://footlong.base/Item/SosigBackpack_HEDCSling` |
| HSling Backpack | `extref://footlong.base/Item/SosigBackpack_HSling` |
| Rack Backpack | `extref://footlong.base/SosigBackpack_Rack` |
| Rifle Bag Long | `extref://footlong.base/Item/SosigBackpack_RifleBagLong` |
| Rifle Bag Short | `extref://footlong.base/SosigBackpack_RifleBagShort` |
| Ruuso Backpack | `extref://footlong.base/Item/SosigBackpack_Russo` |
| Tesr Backpack | `extref://footlong.base/Item/SosigBackpack_Tesr` |
| Work Backpack | `extref://footlong.base/Item/SosigBackpack_WorkPack` |

### Torso / Belt (9)

| Name | ID |
|---|---|
| Carpenter Work Belt | `extref://footlong.base/Item/Belt_Work_Carpenter` |
| Chemist Leather Belt | `extref://footlong.base/Item/Belt_Civ_Chemist` |
| Competitor Tactical Belt | `extref://footlong.base/Item/Belt_Tac_Competitor` |
| Machinist Leather Belt | `extref://footlong.base/Item/Belt_Civ_Machinist` |
| Rookie Tactical Belt | `extref://footlong.base/Item/Belt_Tac_Rookie` |
| Specialist Tactical Belt | `extref://footlong.base/Item/Belt_Tac_Specialist` |
| Veteran Tactical Belt | `extref://footlong.base/Item/Belt_Tac_Veteran` |
| Welder Work Belt | `extref://footlong.base/Item/Belt_Work_Plumber` |
| Welder Work Belt | `extref://footlong.base/Item/Belt_Work_Welder` |

## Less certain

These have a resource value but do not show up normally in the item spawner. They may do nothing in VendOS.

### Hidden in the item spawner (34)

#### Resources and Modules / Modules (1)

| Name | ID |
|---|---|
| CHIP | `extref://footlong.base/Module_CHIP` |

#### Round Containers / Magazine (1)

| Name | ID |
|---|---|
| STANAG Polymag 40rd Banana | `extref://footlong.base/Magazine_PM_40rd_Banana` |

#### Special / Meatmas Decorations (15)

| Name | ID |
|---|---|
| Hand Grenade Tree Topper | `extref://footlong.base/TreeTopper_Handgrenade` |
| Horseshoe Tree Topper | `extref://footlong.base/TreeTopper_Horseshoe` |
| Hotdog Tree Topper | `extref://footlong.base/TreeTopper_Hotdog` |
| Squlb (Red) | `extref://footlong.base/Squlb_Red` |
| Squlb (White) | `extref://footlong.base/Squlb_White` |
| Squornament (Bullseye) | `extref://footlong.base/Squornament_Pattern07_Color1` |
| Squornament (Checkered) | `extref://footlong.base/Squornament_Pattern04_Color1` |
| Squornament (Gold Swirl) | `extref://footlong.base/Squornament_Pattern01_Color1` |
| Squornament (Gold) | `extref://footlong.base/Squornament_Pattern00_Gold` |
| Squornament (Meatmas Sweater) | `extref://footlong.base/Squornament_Pattern02_Color1` |
| Squornament (Red) | `extref://footlong.base/Squornament_Pattern00_Red` |
| Squornament (Starry) | `extref://footlong.base/Squornament_Pattern06_Color1` |
| Squornament (Striped) | `extref://footlong.base/Squornament_Pattern05_Color1` |
| Squornament (Sunburst) | `extref://footlong.base/Squornament_Pattern03_Color1` |
| Squornament (White) | `extref://footlong.base/Squornament_Pattern00_White` |

#### Special / Security Cards (9)

| Name | ID |
|---|---|
| SecCard L0 | `extref://footlong.base/SecCard_L0` |
| SecCard L1 | `extref://footlong.base/SecCard_L1` |
| SecCard L2 | `extref://footlong.base/SecCard_L2` |
| SecCard L3 | `extref://footlong.base/SecCard_L3` |
| SecCard L4 | `extref://footlong.base/SecCard_L4` |
| SecCard L5 | `extref://footlong.base/SecCard_L5` |
| SecCard L6 | `extref://footlong.base/SecCard_L6` |
| SecCard L7 | `extref://footlong.base/SecCard_L7` |
| SecCard WRH | `extref://footlong.base/SecCard_WRH` |

#### Wearables / Gloves (8)

| Name | ID |
|---|---|
| Furry Gloves 1 | `extref://footlong.base/Item/Gloves_Furry_1` |
| Furry Gloves 2 | `extref://footlong.base/Item/Gloves_Furry_2` |
| Furry Gloves 3 | `extref://footlong.base/Item/Gloves_Furry_3` |
| Furry Gloves 4 | `extref://footlong.base/Item/Gloves_Furry_4` |
| Furry Gloves 5 | `extref://footlong.base/Item/Gloves_Furry_5` |
| Furry Gloves 6 | `extref://footlong.base/Item/Gloves_Furry_6` |
| Furry Gloves 7 | `extref://footlong.base/Item/Gloves_Furry_7` |
| Furry Gloves 8 | `extref://footlong.base/Item/Gloves_Furry_8` |

### Not in the item spawner (67)

#### Sosig / Ammo Cells (5)

| Name | ID |
|---|---|
| SosigAmmoCell Energy | `extref://footlong.base/SosigAmmoCell_Energy` |
| SosigAmmoCell Ordnance | `extref://footlong.base/SosigAmmoCell_Ordnance` |
| SosigAmmoCell Pistol | `extref://footlong.base/SosigAmmoCell_Pistol` |
| SosigAmmoCell Rifle | `extref://footlong.base/SosigAmmoCell_Rifle` |
| SosigAmmoCell Shotgun | `extref://footlong.base/SosigAmmoCell_Shotgun` |

#### Sosig / Clothing (5)

| Name | ID |
|---|---|
| SosigBackpack PositivePressureAirTank | `extref://footlong.base/Item/SosigBackpack_PositivePressureAirTank` |
| SosigClothing NPC Cannedmeat Glasses | `extref://footlong.base/Item/SosigClothing_NPC_Cannedmeat_Glasses` |
| SosigClothing NPC Cannedmeat Hat | `extref://footlong.base/Item/SosigClothing_NPC_Cannedmeat_Hat` |
| SosigClothing NPC Foremeat Glasses | `extref://footlong.base/Item/SosigClothing_NPC_Foremeat_Glasses` |
| SosigClothing NPC Foremeat Helmet | `extref://footlong.base/Item/SosigClothing_NPC_Foremeat_Helmet` |

#### Special / Debris and Props (5)

| Name | ID |
|---|---|
| PCG Dstr FuelCellB | `extref://footlong.base/Item/PCG_Dstr_FuelCellB` |
| PressureMineDebris01 | `extref://footlong.base/PressureMineDebris01` |
| PressureMineDebris02 | `extref://footlong.base/PressureMineDebris02` |
| PressureMineDebris03 | `extref://footlong.base/PressureMineDebris03` |
| PressureMineDebris04 | `extref://footlong.base/PressureMineDebris04` |

#### Special / Squoins (8)

| Name | ID |
|---|---|
| Squoin 1 | `extref://footlong.base/Item/Squoin_1` |
| Squoin 10 | `extref://footlong.base/Item/Squoin_10` |
| Squoin 100 | `extref://footlong.base/Item/Squoin_100` |
| Squoin 1000 | `extref://footlong.base/Item/Squoin_1000` |
| Squoin 20 | `extref://footlong.base/Item/Squoin_20` |
| Squoin 5 | `extref://footlong.base/Item/Squoin_5` |
| Squoin 50 | `extref://footlong.base/Item/Squoin_50` |
| Squoin 500 | `extref://footlong.base/Item/Squoin_500` |

#### Wearables / Gloves (44)

| Name | ID |
|---|---|
| Gloves Camo 1 | `extref://footlong.base/Item/Gloves_Camo_1` |
| Gloves Camo 2 | `extref://footlong.base/Item/Gloves_Camo_2` |
| Gloves Camo 3 | `extref://footlong.base/Item/Gloves_Camo_3` |
| Gloves Camo 4 | `extref://footlong.base/Item/Gloves_Camo_4` |
| Gloves Camo 5 | `extref://footlong.base/Item/Gloves_Camo_5` |
| Gloves Camo 6 | `extref://footlong.base/Item/Gloves_Camo_6` |
| Gloves Camo 7 | `extref://footlong.base/Item/Gloves_Camo_7` |
| Gloves Camo 8 | `extref://footlong.base/Item/Gloves_Camo_8` |
| Gloves LeatherDriving 1 | `extref://footlong.base/Item/Gloves_LeatherDriving_1` |
| Gloves LeatherDriving 2 | `extref://footlong.base/Item/Gloves_LeatherDriving_2` |
| Gloves LeatherDriving 3 | `extref://footlong.base/Item/Gloves_LeatherDriving_3` |
| Gloves LeatherDriving 4 | `extref://footlong.base/Item/Gloves_LeatherDriving_4` |
| Gloves LeatherDriving 5 | `extref://footlong.base/Item/Gloves_LeatherDriving_5` |
| Gloves LeatherDriving 6 | `extref://footlong.base/Item/Gloves_LeatherDriving_6` |
| Gloves LeatherDriving 7 | `extref://footlong.base/Item/Gloves_LeatherDriving_7` |
| Gloves LeatherDriving 8 | `extref://footlong.base/Item/Gloves_LeatherDriving_8` |
| Gloves SausageLeather 1 | `extref://footlong.base/Item/Gloves_SausageLeather_1` |
| Gloves SausageLeather 2 | `extref://footlong.base/Item/Gloves_SausageLeather_2` |
| Gloves SausageLeather 3 | `extref://footlong.base/Item/Gloves_SausageLeather_3` |
| Gloves SausageLeather 4 | `extref://footlong.base/Item/Gloves_SausageLeather_4` |
| Gloves SausageLeather 5 | `extref://footlong.base/Item/Gloves_SausageLeather_5` |
| Gloves SausageLeather 6 | `extref://footlong.base/Item/Gloves_SausageLeather_6` |
| Gloves SausageLeather 7 | `extref://footlong.base/Item/Gloves_SausageLeather_7` |
| Gloves SausageLeather 8 | `extref://footlong.base/Item/Gloves_SausageLeather_8` |
| Gloves Slime Blue | `extref://footlong.base/Item/Gloves_Slime_Blue` |
| Gloves Slime Orange | `extref://footlong.base/Item/Gloves_Slime_Orange` |
| Gloves Slime Pink | `extref://footlong.base/Item/Gloves_Slime_Pink` |
| Gloves Tactical 1 | `extref://footlong.base/Item/Gloves_Tactical_1` |
| Gloves Tactical 2 | `extref://footlong.base/Item/Gloves_Tactical_2` |
| Gloves Tactical 3 | `extref://footlong.base/Item/Gloves_Tactical_3` |
| Gloves Tactical 4 | `extref://footlong.base/Item/Gloves_Tactical_4` |
| Gloves Tactical 5 | `extref://footlong.base/Item/Gloves_Tactical_5` |
| Gloves Tactical 6 | `extref://footlong.base/Item/Gloves_Tactical_6` |
| Gloves Tactical 7 | `extref://footlong.base/Item/Gloves_Tactical_7` |
| Gloves Tactical 8 | `extref://footlong.base/Item/Gloves_Tactical_8` |
| Gloves Utility 1 | `extref://footlong.base/Item/Gloves_Utility_1` |
| Gloves Utility 2 | `extref://footlong.base/Item/Gloves_Utility_2` |
| Gloves Utility 3 | `extref://footlong.base/Item/Gloves_Utility_3` |
| Gloves Utility 4 | `extref://footlong.base/Item/Gloves_Utility_4` |
| Gloves Utility 5 | `extref://footlong.base/Item/Gloves_Utility_5` |
| Gloves Utility 6 | `extref://footlong.base/Item/Gloves_Utility_6` |
| Gloves Utility 7 | `extref://footlong.base/Item/Gloves_Utility_7` |
| Gloves Utility 8 | `extref://footlong.base/Item/Gloves_Utility_8` |
| Slime Gloves | `extref://footlong.base/Item/Slime Gloves` |
