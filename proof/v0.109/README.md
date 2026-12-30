# v0.109 lossless cartridge headroom

The reconstruction's gameplay and source artwork are unchanged. Mountain Tops' far background now stores three contiguous source rectangles containing every reachable viewport, with no row-table lookup in the real-time renderer. Actual original source pixels and the independently animated sky are preserved. The most timing-sensitive checkpoint and cable traversal were played in mGBA, and the 45 native captures in the proof manifest match v0.108 byte for byte.

| Native checkpoint | Native cable platform |
|---|---|
| ![Checkpoint](mountain-v57-statue-revealed.png) | ![Cable](mountain-v69-second-board-landing.png) |
| **Checkpoint recovery** | **Native final landing** |
| ![Checkpoint rollback](mountain-v57-continue-rollback-nest.png) | ![Final landing](mountain-v69-source-final-landing.png) |

Actual 240×160 screenshots; no rendered mockup. The Marine Village remains work in progress through the fourth pursuit board, following v0.108.
