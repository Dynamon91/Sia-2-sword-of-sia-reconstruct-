# v0.118 — World 1 boss entry (work in progress)

The supplied World 1 Boss recording (2,241 video frames, SHA-256
`20a17fcd685a1bc5053925bdc962ea769c225cbca172d32834d1933918d201e5`)
identifies The Village Chief as the next campaign encounter. The clip begins
at the Island world selector; the actual button sequence immediately after
the previous Marine Village results is not shown. The current native
handoff follows the established campaign architecture and preserves the
earned result, rather than substituting the recorded 93 rating or 01:46.

* Island, Marine Village earned rating/time, animated Chief map cursor,
  VS emblem, zoom and existing source loading screen.
* Five source-derived, independently advanced confrontation dialogue pages.
* Eighteen timed actor-region transformation poses over the source arena,
  with four independently selected water states. Exact sparse native RGB555
  deltas decode to the source-derived patches. All selected source pose
  timestamps match the native emulated display clock (148 refreshes from
  F288 to F362, zero late pose changes).
* The actual supplied mixed transformation audio interval F288–F368,
  converted to native mono signed 8-bit/16,384 Hz PCM. It is not a recreated
  score or a separately recovered music stem. Native audio correlation and
  timing are audited.
* The recording obscures part of the top HUD. The visible original artwork
  is preserved below the bounded repair mask; concealed pixels are fitted
  using the visible source HUD ornaments and actual Chief dialogue portrait. The refined HUD avoids duplicate reflected shapes; 10 real native captures change only 1,736 pixels each inside the bounded recording-obscured region, and six other captures remain byte-identical. All 16 retain identical pixels outside the repair mask.

The boss battle controls, approach scrolling, complete combat animation,
boss health/damage/retry, and the post-battle reward dialogue are **not yet
implemented**. This milestone does not mark the boss defeated or unlock
World 2. No new or old campaign save data are modified by this entry.

| Earned previous result | Source boss selector |
| --- | --- |
| ![Marine earned result](marine-earned-map.png) | ![Village Chief VS](chief-selection.png) |
| ![Original dialogue](dialogue-0.png) | ![Source transformation](transform-13.png) |
| ![Source confrontation](transformed-confrontation.png) | ![Island selector](island.png) |

Actual mGBA captures, not generated graphics or mockups.
