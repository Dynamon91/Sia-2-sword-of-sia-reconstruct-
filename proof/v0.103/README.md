# v0.103 — Lossless Bayou cartridge space (work in progress)

All four native screenshots on this page were captured again from the v0.103 ROM using real controller inputs in mGBA. They are pixel-identical to the v0.102 native ROM. The full isolated linked Bayou traversal reproduces all 202 native 240×160 captures and the exact earned full-clear save. The CI freezes their decoded RGB checksums, not screenshot compression metadata.

| Rope catch | Lily contact |
| --- | --- |
| ![Rope](bayou-v39-second-rope-catch.png) | ![Lily](bayou-v42-gem18-native-lily.png) |
| **Source ledge hang** | **Native full result** |
| ![Ledge](bayou-v45-source-ledge-hang.png) | ![Results](bayou-v45-actual-dynamic-results.png) |

305 + 103 camera index pages are recovered exactly by independent 12-page keyed groups with per-row shifts/literals. Net cartridge recovery: **411,084 bytes**, leaving **475,576 bytes**. No change to prior appearance, original supplied sound, gameplay or saved progress. The next Marine crate traversal is being prepared; it is not included in this optimization release.

Native mGBA verification, not physical hardware. See the [native baseline manifest](../../qa/bayou-v103-native-baseline.json).
