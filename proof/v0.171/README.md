# v0.171 — Fifth source hull and blue energy gauge (WIP)

![Actual mGBA captures, not a mockup](native-fifth-hull-montage.png)

- Source F1917–1975 shows the energy HUD anchored at bottom left, immediately after the blue pickup. Five source glow phases recovered (4,100 exact source texels), with the original transparent gauge aperture. No invented enemy or later magic ability. Existing same-game source orb cue reused; source music unchanged.
- Source F1950–2075 independently registers the repeated fifth hull in 25 actual exposures and 3,371 interior sample pixels. The next green gem is visible in seven independent source camera positions. The source run shows four green gems at this point; native QA collects one earlier optional gem too, for five. The blue pickup is distinct, persisted separately.
- Real native fifth-hull jump/landing, cold resume, reverse to fourth boat and forward return tested with actual controller input and no gameplay RAM writes. Prior-stage and other-slot SRAM unchanged.
- Previous 15 native gameplay states identical. Exactly 2,143 source-projected hull/gem/HUD pixels in four prior screenshots differ; zero unrelated. All 11 new proof captures generated in native mGBA. Sky 784×96 extends 69,120 prior exact pixels with 4,193 new source pixels and 1,951 explicitly fitted hidden source-neighbor samples.
- ROM SHA-256 `367a38671ed473016cb58acc10904378231ff3608537fa20e5490c01371f8da4`; unpadded 33,090,056 bytes; 464,376 bytes free.

The fifth hull is not the end of Pirate Ships. The original beach, checkpoint and remaining ship route are still work in progress.
