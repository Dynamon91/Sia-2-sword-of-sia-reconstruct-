# v0.124 — source combat animation sequences (work in progress)

Three original source-color animation cels from the supplied Village Chief
recording extend the interactive encounter: Sia's grounded kicking strike
(frame 1332), spinning follow-through with the observed white arc (frame
1337), and Chief's diagonal arm sweep (frame 892). Actor silhouettes and
effects were checked against the actual source frame, with exterior
recording pixels removed. Retained opaque pixels are original source
RGB555 colors; no generated or interpolated shape substitutes are used.

Sia alternates the existing sword strike with the ground kick and spin.
The observed three-frame kick corresponds to six native refreshes and
the four-frame turn to eight; source ground contact is maintained. The
Chief's diagonal sweep appears on the other attack cycle, separately
from the low leg sweep. The attack and recovery windows remain the
previous fitted collision rules: the tests prove at most one hit per
strike, real controller movement, both facings, and actual damage.
The original-source audio loop and native event cues remain in place.

| Chief diagonal sweep, facing left | Chief diagonal sweep, facing right |
| --- | --- |
| ![Chief left](chief-left.png) | ![Chief right](chief-right.png) |
| **Sia kick, facing right** | **Sia spin, facing right** |
| ![Sia kick right](sia-right-kick.png) | ![Spin right](sia-right-spin.png) |
| **Sia kick, facing left** | **Sia spin, facing left** |
| ![Sia kick left](sia-left-kick.png) | ![Spin left](sia-left-spin.png) |

Actual 240×160 native mGBA captures, obtained with normal controller input.
Both ground kicks match all 2,192 source-cel pixels; both spin frames match
all 1,834 source-cel pixels; 1,069 and 985 unobscured source Chief pixels
match in the two facings. All earlier source actor and audio data remain
intact. Further original attack/recoil poses, exact original physics,
and large lossless storage recovery are still required.
