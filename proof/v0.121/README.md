# v0.121 — Native Chief low sweep and recovery (work in progress)

Two additional actual Chief animation poses are taken from the supplied
World 1 boss recording: the low sweeping kick with its original white
effect (frame 964) and the planted-hand recovery (frame 1018). Both are
independently matted to remove source scenery at the edges. All retained
opaque colors are the original source RGB555 pixels. The poses alternate
with the prior arm strike; the collision and recovery windows remain
the fitted v0.120 rules pending further frame-specific combat refinement.

| Actual left-facing sweep | Actual left-facing recovery |
| --- | --- |
| ![Sweep facing left](left-sweep.png) | ![Recovery facing left](left-recovery.png) |
| **Actual right-facing sweep** | **Actual right-facing recovery** |
| ![Sweep facing right](right-sweep.png) | ![Recovery facing right](right-recovery.png) |

Actual 240×160 mGBA captures, obtained with controller input.
For the four pictures, the native test independently checked 1,043,
1,220, 1,193 and 1,449 unobscured sprite pixels respectively: every
checked pixel exactly matches its intended source value. The player
really crosses the Chief with a jump; earlier campaign save bytes remain
unchanged. All prior source cels remain byte-identical after lossless
DEFLATE storage of their prefix together with the two new cels. The arena
retains only the four actually drawn lower-water bands, and scratch
buffers are explicitly disjoint. The 12 native fight regression frames
are frozen in the v0.121 checkpoint; v0.119 proof is retained unchanged.

Cartridge size: 33,542,660 bytes unpadded (11,772 bytes free).
This is 3,936 more free bytes than v0.120 despite the two additional poses.
A larger intro packing trial was rejected because it changed source
presentation timing. No degraded intro, invented soundtrack or external
music is included. The full battle soundtrack, additional source attack
and recoil animations, and exact original collision timing remain WIP.
