# Capture-overlay and native visual quality gate

The aim is an authentic, clean GBA presentation: no recording title, creator stamp, black mask, white fringe, text ghosts, artificial seams, mirrored shapes or unrelated overlay remnants. This applies to every new source video and to earlier levels. Source footage is kept private; credit remains in the project README. In-game HUD, genuine white flash/star/magic effects, text, actor silhouettes, terrain contours and art must remain intact.

## Required before extending a route

1. Sample the full footage and inspect the capture header, corner stamp, dialogue, sprites, scenery and HUD at native 240×160. Distinguish the moving game layers from screen-space overlay pixels. Use held-out camera phases and alternate exposures, especially vertical scrolls, to recover what the recording hid.
2. Prefer exact registered pixels from the supplied source. Fit only permanently covered regions using adjacent source material of the same layer; no generated or unrelated artwork. Don't present unrecoverable hidden pixels as exact original art.
3. Inspect each candidate at 1× and 2× nearest-neighbor. Reject black/white outlines, copied actors, rectangular cutouts, reflected trees/buildings, abrupt bands, stretched pixels and artificial-looking water edges. Check both scrolling directions and independent near/far/environmental animation.
4. Store explicit repair masks; verify untouched source-derived pixels byte-exact outside each mask. Keep authentic HUD, spell flashes, collision and source motion intact. Maintain the existing source audio rather than reconstructing missing tracks.
5. Capture real emulator before/after proof with matching input, run the current native suite and cold persistence checks, rebuild from a fresh repository checkout, and publish only verified WIP milestones. A green check does not by itself prove subjective image quality.

## Current scope

v0.81 audited all currently implemented stages and fixed specific title/menu, intro, Level 1, Level 2, Level 3 and Level 4 artifacts. Some obscured or fitted textures (including water, forest joins and vertically occluded cliff/sky areas) remain imperfect. Reinspect them before further route extension; visual completion is not claimed. Continue targeted refinements until the actual native captures are convincing, without replacing genuine original detail merely to hide a seam.

## Animation quality gate (all levels and all future footage)

The user clarified that clean visuals must not become static scenery. Inspect supplied source footage in stationary-camera intervals before deciding which elements move independently; separate real sprite changes from camera parallax and video compression. Keep genuine static objects static, but recover every observed meaningful animation wherever the source exposes it. Verify at native 1× and 2×: ground/air/land/climb/hang/pull/crawl/attack/hurt/prone/victory transitions; enemy idle, anticipation, weapon extension, recoil and defeat; companion motion; trees/clouds/fog/water/lilies/rafts/ropes/moving platforms/checkpoint/spell/UI effects. Test independent environmental movement with no controller input and capture real native multi-frame clips where useful. Do not claim hidden or unseen frames are recovered originals. All stages must undergo this audit before final completion.

v0.82 specifically fixes Marine lower-water shadow registration and adds the actual source guard wind-up, extended strike, and white hit-flash poses; the prior levels' existing proven animation systems remain unchanged, and the remaining cross-level refinements are still WIP.

**v0.83:** Final Bayou far bank: 1,350 independently supported source samples from 172 registered frames, 1,249 palette pixels changed; RGB MAE 16.81 → 2.30 against those measured samples. Original earlier observed pixels and first 42 overlap columns remain unchanged. Eight source-observed moving mist cels before actors; four-pixel boundary taper avoids a rectangular edge while preserving board contact. This is a bounded improvement, not a declaration that all forest joins are clean.

**v0.84:** Source-visible distant pillar only: 584 indexed pixels corrected, five held-out source frames improve affected-area RGB MAE from 23.03–24.52 to 5.65–5.94. Native gradient indices stay dynamic only where source shows sky, bird/rock colors use stable indices; no flat rectangular overlay. The original source full loop and unobserved areas remain unknown.

**v0.85:** Marine opening/45 camera views: conspicuous header remnants and disjoint fitted green fragments in permanently concealed upper rows corrected using actual source cloud exposures, preserving source exposed rows except the recording badge area. Five independently held-out later source views of the concealed sky improve masked RGB MAE (21.21→11.07, 15.27→5.04, 18.58→5.82, 20.05→6.01, 20.09→6.03). Fifteen actual native before/after captures are exactly identical outside the explicit repair; all 44 moving camera phases match the new hidden sky at median RGB MAE 1.0, beating the old sky in all 44. Hidden top pixels remain fitted, not recovered original.

**v0.86:** The source hut and net are reconstructed with 26 additional registered camera phases, original exposed pixels preserved in ten exact camera views outside explicit actor/capture masks. Source-only alternatives fill actor-covered pixels; the covered header remains a fitted continuation. Original indexed water x0–327 is unchanged; new x328–379 water uses authentic source exposures, with obscured edge pixels fitted from adjacent water. Native captures are tested both directions through the exact bank boundary. Do not equate this with complete Level 4 or perfect hidden art.
