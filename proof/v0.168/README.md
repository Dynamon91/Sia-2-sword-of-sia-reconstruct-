# v0.168 — Lossless source intro dictionary (WIP)

The original source visual sequence and native gameplay are unchanged. The source intro dictionary recovers **619,964 bytes** of cartridge storage for the coming World 2 areas, with 622,820 bytes available.

- Independent decoding verifies every one of 3,226 linked source visual records and all 2,626,781 destination writes. 916 historical BIOS LZ records remain.
- Native mGBA records all 3,226 source presentation VBlanks without late frames, all 6,426 video callback hashes exactly and the entire original PCM callback stream byte-exact to the prior verified intro. Existing audio is untouched; no missing music is recreated.
- All historical source proofs, native gameplay/save tests and 25 actual galleon screenshots reproduce exactly. This is a storage milestone, not new gameplay. [Actual galleon emulator screenshots](../v0.167/native-galleon-montage.png).
- Unpadded 32,931,612 bytes; ROM SHA-256 1a2185ff54f46c6a9c1316662c35bb0d611d69161f4a8413797fb1293a8ebbca.
