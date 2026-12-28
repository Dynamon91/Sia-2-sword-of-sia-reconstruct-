# Native mGBA verification (v0.63 WIP)

Actual native GBA framebuffer reads, real controller inputs, previous genuinely earned save. Private footage F10425–10460 and F11590–11630 is source reference. The left shelf, sagging bridge, actual bow creature, right sign rock and actual gem are interactive. The source archer's ready, tumble and prone poses are source-derived; optional wind-up and projectile timing are fitted using the same previous source-bow cels.

- 720 grounded contact checks and 3,855 emulator frames in the new native test.
- Actual step-off to gem 16, jump bypass, reverse ledge grab and pull, independent body and projectile damage, one slash defeat, reverse bridge traversal and cold p40 save.
- Actual earned save SHA-256 `f297de749164348448c0a13f46f8e6897f0785e680e0a3aabbabb76611904a34`. True final-life fall/Game Over/Continue returns own 16-gem state to 9 and restores archer; warm/cold retry state agrees.
- ROM SHA256 `76743e7cdca41e2ddb7bf0254caf9d883b8d31532e4b4383b65b973cfd9f32da`. Unpadded 31,858,700 bytes, 1,695,732 free.

Existing supplied source audio assets preserved. Unseen collision/rock edges and optional mechanics are fitted. Physical hardware and full game completion not claimed.

![Actual native screenshots](Lady-Sia-2-v0.63-mGBA-proof.png)
