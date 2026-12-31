# v0.145 — Sia's native locomotion refinement (work in progress)

All images are actual mGBA captures, not gameplay footage substituted into the ROM. The supplied 30 Hz recording shows F1014 and F1016 as the same extended stride translated by five source pixels; their previous equal local anchors produced a false five-pixel slide. The corrected anchor retains the exact original colors and mask. F1014–1016, F805–809, F1295–1297 and F877–880 source motion was registered against the near dock independently of screen motion. The extended stride is fitted at 1.75 px/native refresh, the compact pass at 0.9375, with a low-speed initial source launch; the original input and engine timing are unknown.

| actual launch | extended stride | passing step | moving jump |
|---|---|---|---|
| ![](boss-v145-right-launch.png) | ![](boss-v145-right-stride0.png) | ![](boss-v145-right-passing.png) | ![](boss-v145-right-airborne.png) |
| ![](boss-v145-left-launch.png) | ![](boss-v145-left-stride0.png) | ![](boss-v145-left-passing.png) | ![](boss-v145-left-airborne.png) |

| planted landing | immediate stride resume | planted stop |
|---|---|---|
| ![](boss-v145-right-landing.png) | ![](boss-v145-right-resume.png) | ![](boss-v145-right-plant-stop.png) |
| ![](boss-v145-left-landing.png) | ![](boss-v145-left-resume.png) | ![](boss-v145-left-plant-stop.png) |

Ordinary movement now includes the source low launch without requiring Down, a compact pass that cannot be skipped by a 3-refresh native redraw, planted takeoff/landing compression instead of sliding, and immediate held-direction stride after landing rather than a second artificial crouch. Source ground feet project to measured world y117/118/120 relative to the dock; logical floor/contact remains y116. Native no-hit right and left uninterrupted trajectories verify 108/107 callbacks, all 37,600 non-health pixels and 2,271 exact source boot pixels. Full current source proof archive comprises 190 screenshots; prior v144 reference images remain unchanged. Actual combat hits, evasion, Continue, ten-hit loss/win and reward persistence are retained. The whole game remains in progress; no World 2 areas, wider arena, or music changes.
