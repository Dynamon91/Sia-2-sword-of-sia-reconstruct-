# v0.143 — lossless Bayou cartridge-space recovery

The native GBA cartridge had just 8,672 bytes of headroom after v0.142.
This data-only capacity milestone keeps the complete original shared
Bayou dictionary and camera-index pages exactly recoverable, through a
frequency-selected direct hot bank and deduplicated cold row banks. The
decoder uses the existing 208-byte instruction-RAM budget, with the
byte-identical original Marine decoder installed for that stage. Stack
margin is unchanged. Earlier tested variants that missed frame deadlines
were discarded.

- **428,920 net bytes recovered**; 437,592 bytes free within the 32 MiB cartridge.
- All 64,774 original blocks and all camera pages reconstructed byte-for-byte.
- The complete native Bayou campaign regression retains 202 screenshots and the exact full-clear battery (24 gems; rating 89).
- Actual warm Bayou → Marine → Bayou menu transitions within one mGBA core preserve the five screenshots, gameplay telemetry and three entire saved batteries against v0.142. The test starts with genuine already-earned native save fixtures, relocating the prior result to file 3 for isolation coverage only.
- The native renderer's deadline, overflow and terrain-contact checks still apply.

| Actual Bayou panorama | Actual Marine panorama | Actual warm return to Bayou |
| :---: | :---: | :---: |
| ![Bayou](overlay-v143-bayou-moved.png) | ![Marine](overlay-v143-marine-moved.png) | ![Warm return](overlay-v143-bayou-warm-return.png) |

No new World 2 areas, speculative features, visual or musical replacements.
ROM SHA-256 `02f1f5d82a6728f5b5098fa6a0783fa09beed66d19f73784a71e9362f1f9c3fa`;
33,116,840 bytes unpadded. Physical cartridge testing remains unconfirmed.
