# v0.126 — Super Sia movement refinement (work in progress)

The user's concern that Sia held static poses inspired a player-focused
animation pass. Four new cels come from the supplied source recording:
F611 planted crouched compression, F1290 hunched recovery/ready stance,
F710 lower sword sweep and F705 return sweep. The source F717 upper arc
and F776/F1130 tucked jump and airborne kick are retained. The matte
was refined using the registered source scenery and distinct exposures.
Opaque pixels retain the observed RGB555 source colors.

A jump now visibly compresses for six native ticks before lifting;
on actual terrain contact there is another six-tick compression followed
by the source ready pose. The prior airborne velocity/gravity remains
unchanged. Air attack now transitions from tucked jump to kick and back
before landing. The odd sword strike follows ready, upper arc, lower arc,
return sweep and ready; the even strike retains the previous kick/spin.
The native collision window, damage handling, music and save model are
retained. A hit can cancel the grounded preparation.

| Planted takeoff | Planted landing | Ready |
| --- | --- | --- |
| ![Takeoff](right-prepare.png) | ![Landing](right-landing.png) | ![Ready](right-ready.png) |
| **Low sword sweep** | **Return sweep** | **Air kick** |
| ![Lower arc](right-19.png) | ![Return arc](right-20.png) | ![Air kick](air-kick.png) |

Actual 240×160 native mGBA captures, obtained with normal controller input.
Four new source cels, both facings, exact visible source-color match and
planted sprite contact are audited. The genuine six-tick jump anticipation
changes subsequent input/camera timing of 13 previous combat snapshots.
Their original screenshots remain untouched; new captures are in
[regression/](regression/). All previous unaffected proof checks remain
pinned, and the previous combat, reciprocal health, source-cel, reward,
audio, save and retry assertions still run. The new source-verified air
kick returns to the tucked jump before planting her feet.

Further run-cycle and movement refinements remain WIP. This does not claim
the full source animation or exact original combat engine has been recovered.
