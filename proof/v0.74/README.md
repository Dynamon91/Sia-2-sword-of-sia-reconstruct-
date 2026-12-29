# v0.74 — source-observed distant cliffs and cloud bank (WIP)

Actual mGBA captures from the reconstructed Level 3 cable route, at 2× native resolution. No reference video frame or mockup is included.

A correction of 23,363 indexed far-layer pixels from aligned original gameplay observations improves the cloud bank and distant rock transitions, preserving geometry, source palette, and scrolling. In 53 held-out source frames, weighted RGB MAE on confidently sampled regions fell from 9.874 to 7.514 (24% lower). Sixteen actual gameplay captures confirm the changed layer is drawn at the camera-relative native coordinates; the source results, normal controller route, reverse traversal, fall/retry and cold saves remain intact. Unsampled/occluded regions still contain earlier fitted artwork.

ROM SHA-256 `9753066c514d70b79a3f8e39c68c8185e1cd186b3fc85403b37a4cff3c9c39bc`. Physical GBA hardware has not been tested.

![Actual mGBA captures](Lady-Sia-2-v0.74-mGBA-proof.png)
