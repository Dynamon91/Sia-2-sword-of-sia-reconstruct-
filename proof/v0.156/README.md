# v0.156 — source-confirmed ordinary sprite edge cleanup (work in progress)

All four World 1 levels share the independently recovered ordinary Sia
stride. This checkpoint removes **19 source-confirmed background pixels**
from the E/F/H source poses, and intentionally keeps three ambiguous pixels
(including boot-edge texels) and the original A cel intact.

Every changed pixel was tested against four independent original source
capture sets, with at least one nearby, movement-aligned reference exposure
where the exact background texel is visible without Sia. Twenty-nine
registered comparison patches plus 19 independent ±1-pixel stable holdouts retain the original source RGB values and
background masks. The 19 palette indices are set to transparency; every
other tile pixel, sprite silhouette component and sole root is unchanged.

The actual 32 MiB cartridge byte comparison proves that the new ROM differs
from v0.155 only at those 19 verified source OBJ bytes. Code, audio, scenery,
collision, and all other data are unchanged.

All 64 actual both-facing native running captures keep the same movement
telemetry and exact source palette projections, with 152 corrected
edge-pixel appearances and zero unrelated changes. Across 1,742 actual freshly recaptured overlapping native screens, 50 differ (24 direct and 26 historical main-run frames), exactly 304 source edge pixels with zero changes outside the confirmed masks. The complete isolated
Bayou campaign's 202 screens and native full-clear save verify six further
source-only corrected captures and byte-identical progress.

The authentic environmental details (dark rock forms, forest mist, clipped
red flag, cave openings, and source lighting effects) were checked against
corresponding original footage and retained. No broad erasure or invented
background fills. More source-specific inspection remains ongoing.
