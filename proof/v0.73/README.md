# v0.73 — actual mGBA reconstruction proof (work in progress)

All six images are actual native 240×160 emulator frames, enlarged 2× with nearest-neighbor sampling. They follow genuine controller input, source lower ladder, reverse traversal on the low board, combat and cold restart; the reference video is not included.

The source-derived cave cloud is now a spatial foreground layer, registered relative to the terrain and independently scrolling at approximately 1.45× horizontal and 1.20× vertical camera motion. It uses a local hardware background palette for the cloud gradient, preserving every existing actor, edge and other scene's palette. The underlying transparent-looking section is fitted where footage obscures it. Cloud over textured edges and characters is not fully isolated; the existing depth wash remains.

The native test checks the actual emulator's displayed RGB pixels against the independently positioned source-derived field at five distinct camera positions: 93.8–100% of sampled wall pixels within 9 RGB values; sprite occlusion accounts for remaining differences. 61,868 original wall pixels were selected without touching underlying collision. Six held-out original video frames had fitted alpha mean absolute error 0.020–0.027.

ROM SHA-256 `5f104bfc77c3f8b99b43a17bc4ebbddafc5c545cace50f2d29ea572fe4f64ba4`. Physical GBA hardware unverified; final source/audio presentation audit continues.

![Actual native mGBA proof](Lady-Sia-2-v0.73-mGBA-proof.png)
