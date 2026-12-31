# v0.141 — source-supported damage bar animation (work in progress)

The logical health is reduced by the actual sword/kick or Chief contact, just as before. The visible departing 8×4 cell now retains the exact RGB555 pixels from the supplied video exposures (Sia F598, F599, F1230; Chief F664, F1261, F1263); transparent positions are not filled with source-video scenery. Five health remains green for approximately 24 GBA refreshes and then turns red (Sia F1090–1102, Chief F664–676). This is a fitted native timer, not recovered original engine code. The final Chief cell uses individually sampled F1347, F1349, and F1352 shapes for exactly 4, 6, and 2 actual native video callback frames before the original defeat sequence. The accepted strike continues its relevant pose without any added damage, free movement, or extra cue.

| Real wound | Green partial cell | Five health red warning |
|---|---|---|
| ![Sia](boss-v141-sia_green_a.png) | ![Sia fragment](boss-v141-sia_green_b.png) | ![Warning](boss-v141-sia-five-red.png) |

| Actual last hit 4 refreshes | 6 refreshes | 2 refreshes |
|---|---|---|
| ![Chief last A](boss-v141-chief_final_a.png) | ![Chief last B](boss-v141-chief_final_b.png) | ![Chief last C](boss-v141-chief_final_c.png) |

A native controller loses ten health cells and retries with the authentic Continue; a separate native route wins with ten genuine mixed sword/kick/air hits, a genuine dodge, accepts 18 reward pages, and verifies cold unlock exactly once. Earlier native playthrough and save proofs remain intact. Twenty-seven historical boss captures change only within the two health bar rectangles; every other pixel in those captures is identical. Exact old and new SHA-256 values are retained in the regression manifest and the complete native audit is available after restoring assets. The other actor/camera/scene proofs remain unchanged.

ROM SHA-256 `2a02c1a2da1a0bcf9ed28e494b84bec8e324e286ed95b30dec37229810d69f54`; unpadded 33,545,608 bytes; headroom 8,824 bytes. Native mGBA, not confirmed physical hardware. No additional music or fabricated source assets are introduced.
