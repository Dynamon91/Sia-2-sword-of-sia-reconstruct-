# v0.151 — Original ground sword displacement (work in progress)
The supplied Village Chief footage has two separate stationary sword animation cycles with the same registered left-facing world-root sequence across all five source phases: 12, 1, 0, 7 and 9 pixels relative to the low sweep. The native artwork and active sword geometry now follow those measured offsets, mirrored by facing. Physical input, collision floor and position remain independent of the animation root.

Both real native facing sequences retain the 34-refresh choreography, exact boot contact and no involuntary physical drift; the actual game continues to verify genuine contact, misses, blocks, damage and recovery. No new areas or new music; physical hardware remains untested. All 278 source-projected framebuffer references are preserved and checked.

| Wind-up | Initial arc | Low sweep |
|---|---|---|
| ![](boss-v151-right-43.png) | ![](boss-v151-right-44.png) | ![](boss-v151-right-19.png) |
| ![](boss-v151-left-43.png) | ![](boss-v151-left-44.png) | ![](boss-v151-left-19.png) |

| Upper arc | Return |
|---|---|
| ![](boss-v151-right-5.png) | ![](boss-v151-right-20.png) |
| ![](boss-v151-left-5.png) | ![](boss-v151-left-20.png) |
