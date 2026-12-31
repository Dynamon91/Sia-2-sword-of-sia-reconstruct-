# v0.137 — Village Chief: visible damage and recoil (work in progress)

The player reported that the boss fight still felt incomplete and Sia's incoming damage was not clear. The supplied footage shows Sia's thrown-back torso and hair held through the recoil (F1089–1102, also F873 and F1020–1044), then the planted recovery in F1103. The existing recovered source-color cels are now used for the sustained impact, planted recovery and return to ready. The prior six-refresh reaction allowed the player to immediately cancel it into attack/movement; the revised fitted hitstun holds the backward lean for approximately 22 simulation refreshes before recovery. Inputs cannot cancel an active recoil; the direction is latched towards the actual attacker. Knockback moves away from the contact and feet stay correctly planted or resolve normal airborne landing. The last real damaging strike remains visible before the existing Continue screen rather than immediately cutting away. Exact original engine code and loss animation are unavailable.

## Actual native mGBA captures

| Real impact | Sustained recoil | Planted recovery | Ready again |
| --- | --- | --- | --- |
| ![Impact](boss-v137-impact.png) | ![Sustained recoil](boss-v137-sustained-recoil.png) | ![Plant](boss-v137-recovery-plant.png) | ![Ready](boss-v137-ready.png) |

| Second real damage | Last hit (zero HP) | Fatal recoil | Continue |
| --- | --- | --- | --- |
| ![Second damage](boss-v137-second-hit-health.png) | ![Fatal impact](boss-v137-fatal-impact.png) | ![Fatal recoil](boss-v137-fatal-recoil.png) | ![Continue](boss-v137-game-over.png) |

![Retry from actual loss](boss-v137-retry.png)

Native input test `qa/test_boss_v137_damage.py` deliberately approaches the Chief and is hit ten times until actual health reaches zero. It checks input lock during the damage state, one HP debit and audio-event count, position/grounded contact, visible final recoil, Continue and fresh retry, with earlier campaign SRAM untouched. The separate v0.136 full mixed ground/air victory still clears with ten genuine hits and nine HP, all 18 reward pages and the cold unlock; all nine v0.136 master screenshots are byte-identical. Earlier source-color and contact assertions still run. Fifty-one earlier boss screenshots were recaptured and compared with original proof: 12 water-phase-only changes, 39 impact/route timing changes; fixed upper HUD is unchanged. Earlier proofs are retained, and new exact screenshot, old/new SHA-256 and changed-region assertions run in CI.

ROM SHA-256 `81b5208903b9a8b16c258da4909237f48aeb898fa78b7e39eaffebab8f0fbb5e`, unpadded 33,542,584 bytes, 11,848 bytes headroom. No visual assets, soundtrack data or previous stage progression changed. This is native GBA emulator verification, not physical hardware testing or a recovered original ROM. Further boss animation polish remains open before World 2.
