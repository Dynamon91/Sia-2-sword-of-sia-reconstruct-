# v0.127 — Super Sia running and recovery refinement (work in progress)

Three additional cels come from the supplied video: F1292 low directional
crouch preceding the dash, F809 compact passing stride (also visible at
F880), and F1103 planted recovery after recoil. The matte compares actual
registered source scenery and repeated exposures; colors remain exact
source RGB555.

Normal running now advances a movement-local clock rather than the
global scene time. The previous extended stride exposures F1014/F1016
are followed by the genuinely different compact passing stride.
Releasing directional input shows the source recovery artwork as a
planted visual stop without new movement or drift. A grounded
directional crouch shows the low hand-planted preparation while Sia
remains stationary; release down to run. This mapping is a fitted
reconstruction, not a claim that the original input code was recovered.
A real hit transitions from the upright recoil to the original F1103
recovery. Established movement speed, collision, attack windows, audio
and save behavior are retained.

| Planted directional crouch | Extended stride | Compact passing stride |
| --- | --- | --- |
| ![Prep](right-21.png) | ![Run](right-1.png) | ![Pass](right-22.png) |
| **Planted stop** | **Reversed passing stride** | **Recovery after actual damage** |
| ![Stop](right-23.png) | ![Reverse](left-22.png) | ![Damage](damage-recover.png) |

Actual 240×160 native mGBA captures, obtained with normal controller input.
Both directions, preserved root contact, movement-local stride progression,
no drift after releasing input, and genuine damage recovery are verified.
Ten previous combat timing/stop snapshots are intentionally recaptured
under [regression/](regression/); previous milestone proof files remain
untouched, all unaffected checks remain pinned. All 15 v0.126 movement
proof screenshots remain byte-identical.
