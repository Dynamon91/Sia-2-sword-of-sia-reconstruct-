# v0.147 — Source-fitted jump movement (work in progress)
Four distinct original jumps from the supplied World 1 Village Chief recording are independently registered against the near dock and source cels, with unreliable RGB matches excluded. Fitted native fixed-point vertical velocity/gravity now follows that observed trajectory more closely: RMS fit residual 14.03 → 3.46 pixels. This is a fitted approximation based on 30 fps footage, not the original physics code. Whole-jump held-out evaluation (only first reliable exposure used to calibrate held-out start phase) improves all four jumps: 11.23 → 3.90, 14.11 → 2.68, 20.56 → 4.85 and 13.89 → 4.17 px RMS. Independently fitting candidate parameters on the other three also gives held-out errors below 5 px.

Real mGBA controller playback in both directions measures a 53-refresh jump, instead of the previous approximately 45–47 observed refreshes. The actual directional tuck, descent, planted landing and immediate held-direction resume remain distinct. The recovered source tuck remains safely screen-clipped; no missing upper art is invented. Source-confirmed combat still uses actual contact boxes, with genuine dodge timings and full boss win/loss/Continue. Existing levels and saves remain intact. No new areas or music.

| Right takeoff | Right apex | Right landing |
|---|---|---|
| ![](boss-v147-right-takeoff.png) | ![](boss-v147-right-apex-tuck.png) | ![](boss-v147-right-landing.png) |

| Left takeoff | Left apex | Left landing |
|---|---|---|
| ![](boss-v147-left-takeoff.png) | ![](boss-v147-left-apex-tuck.png) | ![](boss-v147-left-landing.png) |

234 actual source-projected native callbacks, 22 new captures. Historical proof retained. Native GBA only; physical hardware not yet tested.
