# v0.140 — Level 1 life count and genuine Continue (work in progress)

The first-level reconstruction previously reset health at a lethal hit or void fall, without a persistent life count or a real Continue prompt. Level 1 now starts with three lives, debits one for each actual fatal hit or void fall (not for ordinary jumps or hits), and reuses the already observed source portrait/life-count HUD during retry. The existing original-style checkpoint destinations, earned items, enemies, and gem count are retained. Exactly zero lives triggers the genuine source countdown and full dice acceptance. Cold and warm retries restore three lives and health, using the existing source loading transition. Decline/timeout returns to files with the pending zero-life record intact.

A version-compatible lifetime encoding uses previously unused flags 27–28, defaulting old/virgin saves to three lives without migration. Actual Level 1 loss was not present in the supplied Level 1 walkthrough, so the lifecycle is a fitted reconstruction using the authentic later-stage portraits, Continue scene, and retry behavior rather than recovered executable code.

## Native emulator proof
| First loss, two lives | Second loss, one life | Zero lives, source Continue |
|---|---|---|
| ![Two lives](level1-v140-life-2.png) | ![One life](level1-v140-life-1.png) | ![Continue](level1-v140-continue-ten.png) |

| Source nine countdown | Full acceptance | Warm retry with three lives |
|---|---|---|
| ![Nine](level1-v140-continue-nine.png) | ![Acceptance](level1-v140-accept-4.png) | ![Warm retry](level1-v140-warm-continue-three.png) |

![Cold retry](level1-v140-cold-continue-three.png)

Native input test collects the actual first gem, falls until losing three lives, cold-loads life state, exercises timeout and decline, accepts via all four source dice phases, then repeats the loss and warm retry. The actual gem, previous files and slots are retained. The source 10/9 cards and four dice frames match the verified Mountain Tops native captures exactly. All eleven earlier targeted Level 1 tests and the new lifecycle test passed. Future source-specific animation refinement remains ongoing; no new World 2 areas yet.

ROM SHA-256 `e7ccaffab7856400bfc6672507d74c2682d50384b986991cd88e822fc0b1e7d4`; 33,543,408 bytes unpadded; 11,024 bytes headroom.
