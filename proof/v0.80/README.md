# v0.80 — Marine Village hut (work in progress)

![Actual mGBA captures from the playable native reconstruction](Lady-Sia-2-v0.80-mGBA-proof.png)

This montage is assembled from actual controller-driven mGBA output at 240×160, nearest-neighbor doubled, not video footage or generated concept art. Camera x0–88, near displacement 2 pixels/step and far displacement 1 pixel/step. The original source exposed separate archer and mace guard encounters; the reconstructed actors' independent combat paths, weapon/body contact and above-weapon clearance are exercised in `qa/test_marine_v80_scroll.py`. Both defeated enemies remain defeated after saving and cold reopening.

Source-matched art is fitted where the capture overlay or actors occlude a pixel. The boat, first collected gem and later Marine Village route are pending. This is native GBA software, not tested on physical hardware. Original source recordings are not included.

Native observed visual shifts: 43/43 consecutive far landmark shifts of 1 pixel and 43/43 near dock-post shifts of 2 pixels; 44 reverse landmark matches (RGB MAE 0). 857 grounded contact checks. Independent water variation at fixed camera and native sprite budget checks passed.

ROM SHA-256 `a643b6c1103466dbc39716623fab66b366993114253ab8212ffb9447ea1f507e`; unpadded 33,001,380 bytes; remaining cartridge space 553,052 bytes. The next expansion will need another lossless packing pass. Camera pages 1,218,304 bytes, 34,697 unique 4×8 indexed blocks.
