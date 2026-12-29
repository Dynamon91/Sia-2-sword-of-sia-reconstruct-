# v0.78 — lossless cartridge preparation for The Marine Village (WIP)

- New World 1 Level 4 source is verified: 4,564 frames, 152.137143 seconds. The source shows the seaport opening through a final confrontation and fade; no resolved boss fight or Level 4 results are shown.
- Lossless 12-byte native dictionary packing reconstructs all 26 previously stored title, Mountain Tops map-zoom and Mountain/Bayou dialogue pages byte-for-byte. The 655 exterior terrain rows are cropped to occupied source ranges, with guard bands and native DMA parity preserved. No previous visual/audio material discarded. Actual title refresh intervals remain 9/17 and all six zoom cels retain six-refresh intervals, matching the prior native build.
- ROM SHA-256 `370ed38cce99fa4eb7c298ba61c7b80890ffea95f3bedabe5d852d3229a84074`; unpadded 30,877,252 bytes. Net 1,487,144 bytes recovered, 2,677,180 bytes free; existing Levels 1–3 remain intact. Native mGBA proof below.
- Next: reconstruct the real Marine Village map/entry and opening dock using the new reference; [Level 4 roadmap](../../LEVEL-4-ROADMAP.md). No playable Level 4 section is claimed yet. Physical GBA testing pending.


Actual mGBA screenshots from the packed build preserve previous source images, title animation and terrain. Level 4 gameplay has not yet been implemented.

![Actual native previous-level captures](Lady-Sia-2-v0.78-mGBA-proof.png)

52 native tests passed locally, plus 15 linked Bayou segments and 22 actual Mountain Tops save handoffs. Actual 102 captures (title poses, six visible zoom pages, menu, opening, final cables, lower fog) compared byte-for-byte against v0.77; title 9/17-refresh and zoom 6-refresh intervals retained. Genuine earlier Mountain Tops result and lower-route SRAM hashes are unchanged.
