# v0.117 — lossless cartridge expansion (work in progress)

The rebuilt GBA ROM uses 32,876,892 bytes before padding, compared with
33,549,420 bytes in v0.116: 672,528 bytes recovered, 677,540 bytes free within
the native 32 MiB address space.

The existing source intro records are packed losslessly using GBA BIOS LZ77.
The extended 12 KiB bound is safe in the recorded native emulator traces
except for source frames 111 and 112, which remain unpacked to avoid missing
their original VBlank. All compressed records are checked against the exact
original bytes; no audio data, source image, asset palette or gameplay logic
is changed. The actual mGBA run renders 6,426 refreshes byte-identically to
v0.116, plus the same complete PCM callback byte stream. All 3,226 source
frames are presented at their previous refresh, with zero late frames.
The one-tick maximum timer telemetry difference does not change presentation.

| Actual mGBA source frame 600 | Actual mGBA source frame 1260 |
| --- | --- |
| ![Frame 600](audit-intro-0600.png) | ![Frame 1260](audit-intro-1260.png) |
| ![Frame 2205](audit-intro-2205.png) | ![Frame 3225](audit-intro-3225.png) |

These are direct native 240×160 captures from the reconstructed cartridge,
not mockups. Levels 1–4 remain the current source-supported playable scope.
