# v0.119 — First playable World 1 boss combat (work in progress)

This is the actual native Game Boy Advance reconstruction of the Village
Chief encounter, not a video playback or a project mockup. It continues
from v0.118's source dialogue and transformation using a genuine earned
Marine Village save. The player controls Super Sia; the Chief independently
approaches, points, blocks and attacks.

- Eleven source-color cels/effects are independently rendered from the
  user-supplied footage: side stance, two running cels, crouch, jump,
  sword swing, airborne kick, Chief point/block/swing, and the original
  white hurt star. Matte boundaries have been fitted and checked against
  actor-free source exposures. Every opaque color remains a source pixel.
- A continuous arena uses independently registered source far and near
  camera displacements (99 and 154 pixels). The planks and their upper
  water reflections scroll together; lower water has four source states.
- Fitted native controls: D-pad movement/crouch, A jump, B attack,
  Start return. Grounded source-cel feet share the native dock plane.
  Actual player and enemy collision updates both ten-segment health bars,
  with block/recovery, jump dodge, knockback and invulnerability. The
  first native test proves reciprocal damage, no-hit control, full right
  scroll and reverse traversal, two jump/landing cycles, and unchanged
  earlier SRAM.
- Actual recorded impact intervals F480–491 and F598–609 are each 6,007
  signed native PCM samples at 16,384 Hz. These are short supplied mixed
  audio clips, not recovered isolated stems or a reconstructed missing
  soundtrack. The native no-hit control is silent; actual damage triggers
  the corresponding recorded cue. The transform recording remains intact.
- Dirty rectangle drawing preserves unchanged source scenery during
  stationary exchanges; actual mGBA refresh intervals are normally two
  for stationary updates and up to three while scrolling. Physics and
  attack ages use the measured native refresh clock, rather than slowing
  simulation when a more complex view takes a refresh longer.

The full fight is still WIP: additional original attack/recoil animations,
the boss's final defeat, reward dialogue, save/retry lifecycle, and a
source-supported battle music excerpt/loop remain. No false boss-clear
flag or World 2 unlock is written. The exact original inputs are not
visible in the recording; controls and behavior are source-fitted.

| Native movement | Native attack |
| --- | --- |
| ![Initial](initial.png) | ![Sword attack](sword-nohit.png) |
| ![Jump](jump.png) | ![Actual Chief damage](chief-hit.png) |
| ![Source hurt star](hit-star.png) | ![Full right scroll](right-scroll.png) |
| ![Reverse scroll](reverse-scroll.png) | ![Actual reciprocal damage](sia-wound.png) |

Actual 240×160 mGBA captures, not generated sprites or art mockups.
