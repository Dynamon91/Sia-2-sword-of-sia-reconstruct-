# v0.12 engineering preparation — not a new level-content release

The playable endpoint is unchanged (v0.11, 5:10 source). This engineering
checkpoint removes the cartridge-space bottleneck before the remaining route.
The verified delivered v0.11 remains intact in Library.

- Rebuilt original v0.11 from its archived source with GNU ARM GCC 14.2.1 and
  binutils 2.44, producing exactly the original SHA-256
  40d8fabfb219235168998cf33dcd6be608f824fc7befb31a05a9cbb0801236ca.
- Original unpadded binary: 32,729,392 bytes; headroom: 825,040 bytes.
- New unpadded binary: 30,099,172 bytes; headroom: 3,455,260 bytes.
  Net ROM bytes freed: 2,630,220. Full 32 MiB padded ROM still normal.
- Sparse terrain stores only the 400,296 opaque pixels, plus aligned padding
  (408,900 bytes total) and expanded row descriptors. Every terrain pixel
  reconstructs exactly. The palette, panorama phases, UI, distant mountains,
  sprite assets, and supplied source audio remain unchanged. No animation
  frames removed. Build checks actual ROM load-end and unpadded size.
- Exact 30/30 native mGBA screenshot pairs against freshly rebuilt v0.11
  from the same route/busy scripts. Busy peak background time 170,432 to
  175,616 cycles; main route peak 194,048 to 198,912; highest regression
  (summit) 254,272 < 280,896 frame cycles. Zero observed overruns.
- Actual native mGBA busy Water+weapon+pickup, full skyway, reverse travel,
  cold save, earlier ridge, summit, and checkpoint pass. Not hardware-tested.
- Prep ROM SHA-256 27c3a1113221182f99e0a29d68693da74bb1dca9f014cd7e8931cb3d308d9c93.
  Intro source-audio SHA-256 remains 85e130dbe0de0161840e17b995aa3e9cfd2fd623b05775824a9870901cbcc7f7.

## Restore the build environment
A new temporary execution workspace did not have the previous shared
development folder. The delivered Library source archive verified exactly;
it is sufficient to recover the code. Install/extract the Debian trixie
packages gcc-arm-none-eabi (15:14.2.rel1-1), binutils-arm-none-eabi
(2.44-3+23+b1), and libretro-mgba (0.10.5+dfsg-1). For a non-root
installation, use apt-get download and dpkg-deb -x in a writable directory.
Expected layouts: ../tooling/arm/usr/bin and
../tooling/emulator/usr/lib/x86_64-linux-gnu/libretro/mgba_libretro.so.
Override ARM_TOOLCHAIN or MGBA_LIBRETRO respectively if needed. Build
with sh build.sh. Header patching uses the already-verified v0.11 cartridge
header and FF padding; it reproduced the exact original ROM when used on
unmodified source. Current mGBA exposes EWRAM through standard libretro
memory descriptors; QA uses those if SYSTEM_RAM is unavailable. Input
fixture saves are included under qa/fixtures, independent of old folders.

## Next
Continue from actual saved game x1292, y−955, 18 gems and two skulls.
Next source 5:10 onward: tall ladder, third skull, green gems 19–20,
cliff/ledge combat and traversal, then hanging obstacles measured relative to
fixed world anchors. Reach source results at 6:06–6:08 before requesting
the next clip. Original ending mechanics and additional audio remain unverified.
