# v0.128 — Chief approach and Super Sia aerial sword (work in progress)

Five additional cels come from the supplied video. Chief F731 crossed
step, F735 lifted step and F738 wide step are used with the existing
F741 pointing step. The approach now uses its own clock tied to actual
Chief movement and stops cycling when he stops. The low sweep begins
with its previously recovered planted kneeling stance, as seen at F908.
Sia's airborne sword uses the original F799 upper arc and F802 lower
arc, alternating with the existing flying kick. An early aerial sword
returns to the tucked jump and normal landing; a later aerial sword
finishes the two source sweep phases even if the foot meets the deck
during the stroke, as seen in the source F799–804 sequence. The
existing one-hit window, airborne physics, collision and source
audio remain unchanged. The source mask was refined against
registered source scenery and independent repeated exposures.

| Chief crossed step | Chief lifted step | Wide stride |
| --- | --- | --- |
| ![Cross](chief-left-24.png) | ![Lift](chief-left-25.png) | ![Wide](chief-left-26.png) |
| **Chief mirrored stride** | **Sia upper sword near landing** | **Sia low sword at contact** |
| ![Mirror](chief-right-26.png) | ![Upper](sia-landing-27.png) | ![Low](sia-landing-28.png) |

Actual native 240×160 mGBA captures, obtained with normal controller input.
Chief source walk in both directions and Sia's upper/lower aerial sword
in both directions are verified against actual source-color pixels.
The landing test independently observes 2,484 and 2,236 exact visible
source pixels for upper and lower sword cels at contact. No fabricated
extra strike or damage is introduced.

The 15 previous combat captures affected by the new Chief walk are stored
separately in [regression/](regression/); every pixel outside the Chief's
source walk rectangle is byte-identical to the prior native capture,
including previous Sia animation, parallax, white effects, water and HUD.
Previous proof directories and unaffected assertions are retained.
