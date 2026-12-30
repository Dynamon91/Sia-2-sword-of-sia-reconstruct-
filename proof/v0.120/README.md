# v0.120 — Village Chief defeat and reward (work in progress)

Native GBA controller input now reaches the original source-supported ending
of the World 1 boss encounter. The player can really lose, continue, retry,
then defeat the Chief in ten successful attacks. The resulting health is
rendered dynamically; the final strike triggers a short excerpt of the
**user-supplied mixed audio**, not a synthesized or recovered isolated stem.

All eighteen source reward dialogue pages are preserved as exact RGB555
source pixels (lower 240×60 region). The original instruction for
Super Sia is shown; the unlock is committed only after the final page.
A separate CRC-validated two-bank save journal preserves incomplete
dialogue and the earned clear across a cold restart, without modifying
earlier campaign save data. No World 2 stage or new use of the ability is
invented beyond the supplied footage.

| Actual defeat flash | Original reward dialogue |
| --- | --- |
| ![Defeat](source-defeat.png) | ![Reward](reward-0.png) |
| ![Continue after real loss](continue.png) | ![Cold resumed dialogue](cold-reward-4.png) |
| ![Reward page](reward-10.png) | ![Original Super Sia instruction](reward-17.png) |

Actual native 240×160 mGBA captures, not generated mockups.
The cold restored instruction screen is pixel-identical to the warm one.

The full fight remains WIP: more source combat animation, approach and
source-supported battle music are still to be refined. Reward page groups
currently decode on target in approximately one second (60–72 refreshes);
pages within a decoded group appear in two refreshes. No claim of exact
dialogue timing is made. The intro's lossless packing recovered 196,784
cartridge bytes, preserving its full native refresh and audio stream.
