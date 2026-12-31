# v0.146 — Super Sia directional apex (work in progress)
The supplied 30 fps World 1 boss recording shows a distinct diagonal tuck at the apex of directional jumps (F623–624, F753–755, F963–965, F1115–1117). Six independently registered exposures support the visible contour; 1,317 literal RGB555 pixels are retained from F753. The upper portion is obstructed in every exposure. It is not invented: this partial cel can only appear when the original missing upper area remains clipped behind the screen/HUD. The short pose is a fitted three-stage normal tuck → apex tuck → normal tuck. Existing jump physics are unchanged and will be refined against the source cadence separately.
Both actual mGBA controller routes show the real directional takeoff, apex, descent, planted landing and resumed stride. Source projection compares every non-health pixel per native callback. Hit, dodge, shield, no-hit, loss, Continue and saved progress remain interactive. Native GBA only; physical hardware not yet tested.

| Right takeoff | Right apex | Right landing |
|---|---|---|
| ![](boss-v146-right-takeoff.png) | ![](boss-v146-right-apex-tuck.png) | ![](boss-v146-right-landing.png) |

| Left takeoff | Left apex | Left landing |
|---|---|---|
| ![](boss-v146-left-takeoff.png) | ![](boss-v146-left-apex-tuck.png) | ![](boss-v146-left-landing.png) |

All prior archive proof remains intact. 212 real source-projected native screenshots include 22 current v146 captures, with 27 older callback images refreshed after precise native timing changes. No new audio or world progression.
