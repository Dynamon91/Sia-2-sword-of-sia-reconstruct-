# v0.77 — Mountain Tops native gameplay and final source audit (WIP)

- Fitted inherited charge/release controller behavior from the earlier stages using the existing source-derived charge pose, six orb animation cels and HUD. The Mountain Tops source shows blue energy pickups, not a clear cast; no original Level 3 internal charge rule is claimed.
- Native actual B-edge sword, held charge and directional release, weak/medium/full shot, swept one-contact projectile collision, persistent guard defeat and spent energy. Cold save, medium ranged attack, spent weak-cast fallback and checkpoint rollback are tested. The actual spent-energy final cable route yields a dynamic score of 48; the standard unspent route remains 73.
- Final chronological source review covers all supplied 13,053 frames at sampled landmarks and earlier dense source registration, including the early optional bridge, deaths, retries, lower fog branch, final cable route and results. The 22 Mountain Tops controller save handoffs are audited from the fresh 15-segment Bayou clear to genuine native results; these are linked segments, not uninterrupted playback. [Level 3 final audit](../../LEVEL-3-FINAL-AUDIT.md).
- ROM SHA-256 `6b2a8467d5afe1d31fae1c75a444f6d38e7fed3496f860c59cb5d590e2022866`; unpadded 32,364,396 bytes, 1,190,036 bytes free. Native mGBA proof below.
- The supplied Level 3 route is reconstructed through the original-style results, including observed alternate paths. Exact hidden original code, full isolated soundtrack and physical GBA hardware remain unverified. The overall game remains **work in progress**, with Level 4 and later content pending its reference footage.


Actual screenshots from the native ROM running in mGBA, displayed at 2× native resolution. No video or concept art is used as emulator proof.

![Actual mGBA gameplay and charge proof](Lady-Sia-2-v0.77-mGBA-proof.png)

![Actual native chronological route proof](Lady-Sia-2-v0.77-level3-route.png)
