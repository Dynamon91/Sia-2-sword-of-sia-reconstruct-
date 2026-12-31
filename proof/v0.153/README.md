# v0.153 — Bayou ordinary Sia stride (work in progress)

Actual 240×160 native GBA mGBA captures, both directions, eight distinct
ordinary Sia running poses. The supplied Bayou footage exposes all eight at
frames 562–589. Their fitted native refresh durations are 6, 6, 6, 10, 6, 6,
10 and 6 (56 total). Animation advances only on actual directed ground
travel after raft carry, not on idle, falls, combat or automatic transport.

| Right | Left |
| --- | --- |
| ![Right phase 0](bayou-v153-right-phase0.png) | ![Left phase 0](bayou-v153-left-phase0.png) |
| ![Right phase 5](bayou-v153-right-phase5.png) | ![Left phase 5](bayou-v153-left-phase5.png) |

All 16 native source projections are exact in the GBA OBJ palette. Old/new
native regression captures retain the same root and facing, with 15,816
changed pixels across 17 pairs and zero changes outside the source sprite
union. The full-clear save is byte-identical across the 202-frame isolated
Bayou campaign; 186 captures are unchanged from v0.152. A separate native
24-callback passive raft test verifies no unwanted stride or contact drift.
No audio or scenery changes. Not a complete game.
