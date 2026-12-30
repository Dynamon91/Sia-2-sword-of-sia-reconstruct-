# v0.122 — lossless storage recovery (work in progress)

Seven original static screens are packed into a smaller native GBA bank.
The loading card and three result cards share the existing fast native
12-byte dictionary renderer, so the interactive frontend and dynamic
result digits retain their prior presentation. The three selection maps
use native BIOS LZ77 decoding before display. No source pixels or audio
samples were discarded.

| Source loading screen | Level 1 result |
| --- | --- |
| ![Loading](audit-loading.png) | ![Level 1 results](variant-results.png) |
| **Island selector** | **Bayou selector** |
| ![Island selector](bayou-v45-world-map.png) | ![Bayou selector](bayou-v45-bayou-map.png) |
| **Bayou result** | **Mountain Tops selector** |
| ![Bayou results](bayou-v45-actual-full-results.png) | ![Mountain Tops selector](mountain-v47-selected-map.png) |
| **Mountain Tops result** | |
| ![Mountain Tops results](mountain-v69-source-native-results.png) | |

Actual 240×160 native mGBA captures. The seven source assets are checked
independently against the linked ROM and their original RGB555 bytes.
The new native regression compares actual gameplay-generated screens to
the v0.121 captures, not generated reference images. Intro and existing
combat/terrain/save regressions remain active. Level 1 loading retains
its measured 172 visible native refreshes. Map decode is performed
before presenting the source map; no gameplay-frame decompression.

The packed screens save 366,868 bytes of source asset data. Net
cartridge recovery is 366,776 bytes; 378,548 bytes now remain within the
32 MiB cartridge. This prepares room for further World 1 boss work,
including an original-source audio interval. No new music is introduced
in this storage-only milestone.
