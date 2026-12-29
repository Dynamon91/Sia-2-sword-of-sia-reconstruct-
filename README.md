# Lady Sia 2: Sword of Sia

**A fan-led reconstruction of the unreleased, near-complete Game Boy Advance sequel to *Lady Sia*.**

[![Native GBA validation](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml)
**Platform:** Game Boy Advance · **Status:** Work in progress · **Current build:** v0.72

| Title screen | World 1, Level 1 |
| :---: | :---: |
| ![Native GBA title screen](proof/readme/title.png) | ![Level 1 platforming and scenery running on mGBA](proof/readme/level-1.png) |
| **World 1, Level 2 — Bayou** | **World 1, Level 3 — Mountain Tops** |
| ![Bayou ledge traversal running on mGBA](proof/readme/level-2.png) | ![Mountain Tops optional upper bridge running on mGBA](proof/readme/level-3.png) |

*Actual screenshots from the reconstruction running in mGBA, displayed at 2× native resolution. These are not concept images or frames from the reference video.*

## About the project

*Sword of Sia* was the planned sequel to *Lady Sia*, developed for the Game Boy Advance by RFX Interactive and intended for publication by TDK Mediactive. It was cancelled in 2003, apparently very close to completion; Papacube's description of the surviving build indicates that the game was finished but never commercially released.

The goal of this project is to bring that lost experience back as faithfully as possible in the form of a **genuinely playable, native Game Boy Advance game**. Rather than simply recreating a few scenes, I want to reconstruct the complete experience, from the introduction and menus to the final boss and ending, with the attention to detail and polish that a commercial GBA release would have deserved. This is a reconstruction, not the original game binary or a video playback project.

### The surviving footage

The primary reference is authentic gameplay footage recorded and published on YouTube by **Papacube**. As far as I know, the footage documents the only known surviving playable copy to have surfaced publicly. No public ROM dump of that copy is known to me, and a public release may never happen. Even so, having genuine footage of this near-finished build is far better than having no record of it at all. It offers an invaluable opportunity to study how the game looked, played and progressed, and I am grateful to Papacube for making that footage available.

- [Papacube — Lady Sia 2 GBA: unreleased game overview](https://www.youtube.com/watch?v=IsTmiTFK1vk)
- [Papacube — Last boss, ending and credits](https://www.youtube.com/watch?v=17WG19IjmI8)
- [Unseen64 — historical information on the cancelled sequel](https://www.unseen64.net/2010/05/13/sword-of-sia-lady-sia-2-gba-cancelled/)

### Development approach

For transparency, I am using an **AI development agent** to help build the reconstruction. My role is to direct the work, supply the authentic gameplay footage, review the results and guide the project toward the original game's quality. This approach has been much smoother and more productive than my earlier attempts: instead of rushing through the entire game, we work through each section carefully, refine its presentation and mechanics, and verify playable milestones with real controller input in mGBA before publishing them.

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
| World 1, Level 3 — Mountain Tops | **In progress:** main recorded route reaches native results; early alternate bridge, original Continue screen and lower cave branch playable; final source audit pending |
| Remaining stages and ending | Pending reconstruction |

**Latest verified milestone: v0.72.** Mountain Tops' lower cave now includes the source red nest bird's launch, descent beside the ladder, dive at the moving platform, genuine player contact and retreat. The lower sword guard uses its own source-derived olive costume, walking, hit and defeat poses instead of the earlier generic same-species cels. The original source music passage now loops for 8.0503 seconds at a measured matching boundary. The main route, alternate bridge, lower cave, original Continue scene and dynamic results remain playable. Final visual and audio fidelity verification is still in progress. 48 native mGBA tests and 15 linked gameplay segments verify this build, including the previous levels, full intro and save-file regressions. Physical GBA hardware testing is still pending.

- [Latest actual emulator proof](proof/v0.72/)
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

Thank you for taking the time to check out this project. It is still a work in progress, and I hope it will eventually allow fans of *Lady Sia* and the Game Boy Advance to experience what this unreleased sequel could have been. Please explore the screenshots, follow the development history and check back for future verified milestones.
