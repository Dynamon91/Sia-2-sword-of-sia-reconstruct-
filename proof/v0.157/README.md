# v0.157: Native source-confirmed sprite edge cleanup (work in progress)

Eleven additional background pixels removed from the original ordinary Sia stride, for 30 total across v0.156 and v0.157. All source colors, silhouettes, foot anchors, scenery, code and audio otherwise remain unchanged. Actual mGBA captures, no mockups.

![Native before/after comparison](v157-native-edge-before-after.png)

| Level 1 | Bayou |
|---|---|
| ![Native](v157-level1-v155-clean.png) | ![Native](v157-bayou-v153-clean.png) |

| Mountain Tops | Marine Village |
|---|---|
| ![Native](v157-mountain-v154-clean.png) | ![Native](v157-marine-v152-clean.png) |

The independent source patch, alternate exposure and native regression audits are restored by restore_assets.py. The current ROM differs only at eleven source-confirmed transparent palette indices. 64 direct native captures (88 corrected appearances), 60 matched historical screens (166 pixels), and ten isolated Bayou chain screens (33 pixels) verify the correction without unrelated changes. All 134 native regression tests pass. The overall game remains work in progress.
