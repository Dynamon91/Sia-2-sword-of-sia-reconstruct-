# v0.79 — native Marine Village interactive opening (WIP)

- The genuine Mountain Tops result now advances with normal controller input into the original-style Marine Village map: previous result values come from the earned native save, followed by 17 recovered source cursor/zoom pages, actual loading timing and the original source entry dialogue. The earlier stage frame is unwound before the new stage begins.
- The observed first fixed-camera shore/dock is now playable with the original source-derived Sia poses, companion movement, source archer and bow cels, actual independent arrow flight, sloping board collision, jump/sword, health damage, defeat/prone animation and life/retry. Four water frames use the actual stationary-camera source exposures; no actors are baked into the background. Hidden actor/recording-overlay pixels are fitted from nearby source exposures.
- A continuous 77,184-sample / 4.71-second mixed excerpt was converted from the supplied entry footage, with earlier same-game source sword/hit/landing cues reused. No missing music was reconstructed. Original independent audio stems remain unavailable.
- Authenticated Marine journal uses six disjoint 80-byte banks at 0xE00–0xFDF. Real native controller progression, aerial landing, two actual sword hits, persisted defeat, fatal contact/single life debit and cold reopening are verified. Slot 3 isolation is exercised using a relocated genuine prior-result fixture (not a full third-file campaign replay); both Marine banks and all older and other-slot SRAM are checked, plus the same journal's host sentinel/CRC fallback test.
- ROM SHA-256 `54aaf0864462dc73a192253f311986774d0a9c2f571aab94112b823f311838a1`; unpadded 31,746,000 bytes, 1,808,432 bytes free. Native mGBA proof below.
- Next: extend the real horizontal scrolling, actual adjacent hut/mace guard and moving rowboat, first source gem and plant/rope/environmental animation. Only the initial visible fixed-camera dock is currently playable; no later Marine route or unseen boss/results are claimed. Physical GBA verification pending.

Actual controller-driven native mGBA images, displayed at 2× native resolution; not source video frames or concept art.

![Actual native Marine opening](Lady-Sia-2-v0.79-mGBA-proof.png)

55 native regression tests passed locally, plus 15 linked Bayou and 22 actual Mountain Tops save handoffs; earlier native earned SRAM unchanged. Actual input-only Marine tests verify source map, dialogue, water, jump, archer wound/defeat, death/retry and both file-3 save banks.
