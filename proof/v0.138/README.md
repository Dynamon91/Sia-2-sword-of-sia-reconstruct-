# v0.138 — Sia's genuine ready stance (work in progress)

A source-specific correction solves a major visual ambiguity in the World 1 Chief encounter: the original reconstruction's logical idle pose was drawn from source F606, after Sia had already been struck. The source health bar has 320 green-classified pixels before F598, falls through 307 and 294 to 288 by F602, and still has 288 at F606. The previously named idle cel is thus a damaged lean, not a neutral stance.

The native renderer now maps logical idle to the existing, source-extracted F1290 side-ready cel. Both the drawing and dirty-rectangle calculation use that cel, leaving the collision, control, timer, save, music and damage logic unchanged. The actual F873 recoil remains reserved for real hit reactions; planted recovery returns naturally to the side-ready stance rather than snapping back into the incorrect damage silhouette.

## Native emulator proof
| Full HP, facing right | Full HP, facing left | Actual wound: 9 HP |
| --- | --- | --- |
| ![Right neutral](boss-v138-right-neutral.png) | ![Left neutral](boss-v138-left-neutral.png) | ![Actual recoil](boss-v138-actual-recoil.png) |

| Planted recovery | Ready after hit | Neutral after hit |
| --- | --- | --- |
| ![Plant](boss-v138-plant.png) | ![Recovered ready](boss-v138-recovered-ready.png) | ![Recovered neutral](boss-v138-recovered-neutral.png) |

The independent native test verifies 2,069/2,069 source pixels in both neutral facings and both recovery checks, and 2,354/2,354 visible F873 pixels during real recoil. One genuine wound decreases HP from 10 to 9 and emits one hit cue; the save remains unchanged. The source-evidence audit checks the retained original bar crops and both source pose masks, including all 2,693 pixels of the historically mislabeled F606 cel. No artwork was invented, no missing music is recreated, and the original unreleased executable is still unavailable.

This is a work-in-progress boss polish milestone, not a claim that the full game is finished.

ROM SHA-256: `84dcb05f1cb2816599cb7c85d147b9de2e4994e89b784a89a8cd371d963da984`; unpadded 33,542,600 bytes; cartridge headroom 11,832 bytes. All 18 prior boss controller tests pass; twelve prior captures are superseded in tightly bounded sprite regions, with unchanged pixels outside those regions. Original proofs remain preserved.
