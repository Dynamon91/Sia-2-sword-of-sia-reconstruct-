# v0.115 — source-measured visual foot contact (work in progress)

All images in this gallery are actual native 240×160 mGBA captures, not generated mockups. The [before/after gallery](Lady-Sia-2-v0.115-native-contact-proof.png) shows unchanged source player cels moved only to the observed deck contact line.

| Source evidence (private supplied recording) | Visual-only refinement |
| --- | --- |
| Marine Village F602–608, F654–658 | Rowboat: visible sole row 137, collision/rim row 129. Grounded render root +9 px. |
| Mountain Tops F9825/9830/9845 | Sloping rope platform: +7 px (bounded masked registration 7–8). |
| Mountain Tops F10080/10090 | Vertical wooden lifts: +6 px. |
| Mountain Tops F12092/12104/12128, F12610/12630/12710/12810 | Exterior and three final cable boards: +5 px (bounded measured 5–6). |
| Mountain Tops F6700/7100 | Lower cave wooden moving boards: +2 px. |

The perspective of these wooden decks and hulls means the source character's visible soles overlap the interior surface. These are fitted visual roots, not changes to the logical swept contact plane, jump trajectory, input, weapon/collectible collision, carrier displacement, audio, or save coordinates. Airborne and static ground roots remain unchanged. The Bayou raft/lily contact and existing Level 1 source-fitted terrain contact were retained rather than globally shifting every sprite. Source clips with obscured or ambiguous foot contact are not assigned arbitrary offsets.

The native audit uses original linked OBJ tile masks and the exact older mGBA PNGs. For every listed capture, it checks that the original opaque cel is translated by its observed offset with identical pixels and that every pixel *outside* the union of the old/new cel masks is unchanged. Historical archives and the previous screenshot hash references remain intact. Physical hardware verification is pending.
