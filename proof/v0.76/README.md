# v0.76 — independent Mountain Tops sky (WIP)

- The original Mountain Tops sky shifts vertically at approximately one tenth of the camera movement, independently of the distant cliffs (one fifth). The native palette now follows that observed gradient rather than baking different sky colors into rectangular terrain patches.
- Measured 94 registered source poses; trained on 47 and improved all 42 usable held-out poses. Weighted RGB mean absolute error on validated sky-class pixels fell from 10.104 to 2.880. Only 293,746 indexed sky pixels in the reachable crop changed; non-sky pixels, original actors, lower fog and the previous terrain remained unchanged.
- Actual native cable-route captures verify the independent palette at 16 camera positions, with normal final landing, results, reverse traversal, fall/retry and cold saves. Source-obscured art remains fitted. Original recording stays private.
- ROM SHA-256 `e02bd92357f59eb2201eef1a858fb09aac26734ed2c47d9c682d6b55b70cfb78`; unpadded 32,357,820 bytes, 1,196,612 bytes free. Native mGBA proof below.
- Next: final chronological and gameplay continuity audit, including the inherited charge/release mechanic from the earlier levels. No Level 4 content is invented. Physical GBA verification pending.

Actual controller-driven emulator screenshots, shown at 2× native resolution. No video or concept art is used as emulator proof.

![Actual mGBA captures](Lady-Sia-2-v0.76-mGBA-proof.png)
