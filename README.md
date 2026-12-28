# Lady Sia 2: Sword of Sia

**An independent reconstruction of an unreleased Game Boy Advance game.**

[![Native GBA validation](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml)
**Platform:** Game Boy Advance · **Status:** Work in progress · **Current build:** v0.67

| Title screen | World 1, Level 1 |
| :---: | :---: |
| ![Native GBA title screen](proof/readme/title.png) | ![Level 1 platforming and scenery running on mGBA](proof/readme/level-1.png) |
| **World 1, Level 2 — Bayou** | **World 1, Level 3 — Mountain Tops** |
| ![Bayou ledge traversal running on mGBA](proof/readme/level-2.png) | ![Mountain Tops cave entrance running on mGBA](proof/readme/level-3.png) |

*Actual screenshots from the reconstruction running in mGBA, displayed at 2× native resolution. These are not concept images or frames from the reference video.*

## About the project

*Sword of Sia* was the planned sequel to *Lady Sia*, developed for the Game Boy Advance by RFX Interactive and intended for publication by TDK Mediactive. It was cancelled in 2003, apparently very close to completion; Papacube's description of the surviving build indicates that the game was finished but never commercially released.

This project is my attempt to recreate that lost experience as faithfully as possible. The aim is a **genuinely playable native GBA game**, not a video player, an official release, or an approximation made only for screenshots. I want the reconstruction to feel like the game that might have reached players at the time, from its introduction and menus to the final boss and ending.

### The surviving footage

The primary reference is the real gameplay recorded and published on YouTube by **Papacube**. To my knowledge, this is the publicly documented playable copy of the unreleased build known to the project. Its original game binary has not been made available to this reconstruction, so the project does not depend on a release or dump of that copy. The footage is valuable evidence in its own right, and I am grateful that it was shared.

- [Papacube — Lady Sia 2 GBA: unreleased game overview](https://www.youtube.com/watch?v=IsTmiTFK1vk)
- [Papacube — Last boss, ending and credits](https://www.youtube.com/watch?v=17WG19IjmI8)
- [Unseen64 — historical information on the cancelled sequel](https://www.unseen64.net/2010/05/13/sword-of-sia-lady-sia-2-gba-cancelled/)

### Development approach

I direct the project and provide the original gameplay footage and references. An AI agent assists with the technical implementation, source-frame analysis, asset preparation and native emulator testing. This more focused, incremental workflow has made development substantially more consistent: each section is reconstructed, tested with real controller input, and verified before the next checkpoint is published.

The priorities are:

- Match the original game's sprites, backgrounds, animation, scrolling and presentation using the surviving footage as evidence.
- Recreate movement, terrain contact, combat, hazards, collectibles, puzzles, and progression so the game is genuinely interactive.
- Preserve the original feel of the menus, checkpoints, lives, Game Over and save files.
- Use supplied audio material where available and verify its gameplay triggers; document source limitations rather than invent missing music or claim exact audio stems.
- Verify every milestone on the native GBA emulator and keep the source, progress history and actual gameplay proof available in this repository.

Where footage does not expose a detail or an internal mechanic, its reconstruction is explicitly fitted rather than presented as recovered original code.

## Current progress

| Section | Status |
| --- | --- |
| Title, introduction and interactive menus | Implemented and playable |
| World 1, Level 1 | Source-supported walkthrough reconstructed through results |
| World 1, Level 2 — Bayou | Source-supported walkthrough reconstructed through results |
| World 1, Level 3 — Mountain Tops | **In progress:** final cave entry, 20 gems, 4 skulls; main ladder and upper route next |
| Remaining stages and ending | Pending reconstruction |

**Latest verified milestone: v0.67.** The source cave entrance is now playable, including the ledge hang and pull-up, two more gems, the fourth skull, and an optional same-species bird encounter. The extended, backwards-compatible save journal preserves earlier progress and the active timer. 42 native mGBA tests and 15 linked gameplay segments pass, including earlier levels, full intro validation and save-file regressions. The ROM rebuilds byte-for-byte from a fresh checkout. Physical GBA hardware testing is still pending.

- [Latest actual emulator proof](proof/v0.67/)
- [Development history and detailed milestones](DEVELOPMENT-HISTORY.md)
- [Project roadmap](LADY-SIA-2-ROADMAP.md) · [Level 2 roadmap](LEVEL-2-ROADMAP.md) · [Level 3 roadmap](LEVEL-3-ROADMAP.md)

## Build and test

The reconstruction is implemented in C and ARM assembly for the Game Boy Advance. The packed runtime assets and verified checkpoints in this repository are sufficient to build the current reconstruction; the original recordings are not included.

With Python 3 and the ARM bare-metal GCC/binutils toolchain installed:

```sh
python3 restore_assets.py
ARM_TOOLCHAIN=/usr/bin sh build.sh
```

Open the resulting `lady-sia-2-pilot.gba` in mGBA. To run the native regression suite, install NumPy, Pillow, SciPy and the mGBA libretro core, then run:

```sh
ARM_TOOLCHAIN=/usr/bin \
MGBA_LIBRETRO=/usr/lib/x86_64-linux-gnu/libretro/mgba_libretro.so \
bash qa/ci_validate.sh
```

See the [GitHub Actions validation workflow](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml) and [validation details](.github/VALIDATION.md).

**Core controls:** D-pad to move, A to jump, B to swing the sword, Up/Down to climb, Start to pause and save. Additional interactions and spells are introduced by the reconstructed in-game tutorials.

## Credits and disclaimer

- **Original game:** RFX Interactive and TDK Mediactive.
- **Original gameplay reference:** Papacube, whose publicly shared footage made this reconstruction possible.
- **Reconstruction project:** Dynamon91, with AI-assisted implementation and emulator verification.

This is an unofficial fan reconstruction, not the original unreleased ROM, and is not affiliated with or endorsed by the original developers, publisher, or footage creator. The original game, characters, art and music remain the property of their respective rights holders.

Thanks for taking a look at the project. Development is ongoing, and the repository will continue to receive verified playable milestones as more of the original experience is reconstructed.
