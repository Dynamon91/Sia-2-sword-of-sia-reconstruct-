# Native reconstruction validation

The current main branch is the continuously verified native reconstruction,
not the superseded November/December sampled-route prototype. Historical Actions runs belong to
their original commits and branches, and are left intact. For example, the
last old run (#190) failed the shared-world scrolling bank assertion in
`tools/prepare_scroll_assets.py`; that tool and pipeline are not part of the
current reconstruction.

The active workflow restores all checksummed checkpoint parts, builds the
native 32 MiB cartridge using ARM GCC and binutils, verifies the GBA header
and SRAM marker, verifies source-derived packed banks, and runs real
mGBA/libretro controller tests covering the linked Level 1, Bayou, Mountain Tops
and current Marine Village route, actual menus and map handoffs, source timing,
terrain/enemy/collectible collision, alternate routes, death/retry, and independent
cold save slots. Native proof galleries are captured from actual controller input.
Native host C compilation and execution are mandatory for the five additional
Marine geometry, tray state, boat state, boat save, and save-layout audits.
The workflow installs host GCC and C library headers separately from the ARM
toolchain. Each audit must compile, execute successfully, and print its own
PASS marker. A missing compiler, compile failure, or failed assertion fails CI.

It does not copy the original reference recordings or modify gameplay. Run the same command locally if the dependencies are
installed (including host GCC and standard C library development headers):

```sh
ARM_TOOLCHAIN=/usr/bin MGBA_LIBRETRO=/usr/lib/x86_64-linux-gnu/libretro/mgba_libretro.so bash qa/ci_validate.sh
```

As reconstruction advances, extend this suite with the relevant new
controller tests while retaining all earlier regressions. A failure is useful
evidence, not a workflow status to hide.

## Historical failed-check audit

The [66-run audit](../qa/HISTORICAL-ACTIONS-AUDIT.md) classifies every old
failure from its actual job logs. To keep relevant issues from recurring,
the suite now includes the full intro frame/audio comparison, the actual
source loading-screen duration and pixels, native bridge/crawl and lever
revisits, checkpoint, summit gate collision, older save migration and
full options/three-slot cold-restart testing. Historical prototype failures
remain visible; the current main build is tested on its own merits.


## v0.97 additions

The native hanging-ladder controller regression verifies airborne grip, standing and off-center negative controls, all eight source sprite masks, hold, reverse descent, cold upper crest and reverse gap. It rejects missed native VBlank planning and verifies all previous save bytes. Exact linked row-bank and near-composite audits verify the source pixels without changing earlier renderer timings.


## v0.98 additions

The native upper-left route controller regression tests real airborne eighth/ninth gem acquisition, standing negative controls, actual second skull strike/contact and persistent tally, all seven source skull poses, 14 source particle cels and all four actual source player switch poses, three independent switch poses, source closed/open board and observed beam change, native source HUD tally 2, cold save and reverse return. The linked source masks and actual native foliage comparison test changed and unchanged visible pixels separately. No historical checks are skipped.


## v0.99 additions

The native right-dock controller case continues from the genuine prior v0.98 earned save, checks standing/vertical miss, actual airborne source orb contact, landing, source full/glow HUD and independent boat, rope and net source pixels, cold resumption, duplicate prevention, reverse jump, palette restoration and old bank identity. All 70 controller cases retained. Linked audits verify the actual compact overlapping source dictionaries and all exact previously decoded pages, new full and cropped far row banks, explicit sky repair, source native before/after mask and palette usage. No original video or additional external audio needed to build.


v0.100 adds an exact linked pan/fixed bank audit and controller-driven magic/rope/creature sequence, third skull contact, reverse descent, opened dock and cold-save regression.

## v0.101 exact opening packing

The linked opening base, index/value halfwords and phase offsets decode to all four historical source pages exactly. Palette usage audits still count the original decoded phases rather than index data. Native controller-driven entry compares 60 full screen hashes and four individual water phase hashes to v0.100 from the same earned save. No test is skipped.

## v0.102 source lower dock

The staged bank is audited against linked ROM bytes, exact decoded sparse planes, original overlap and upper support. Six source held-out views improve relative to the earlier private reconstruction. Actual controller entry from the earned v100 cleared-dock save verifies upper barrel walkway, airborne tenth gem, lower dock landing, native source bird cels at both x parities, source ramp, two new save anchors, cold restart and reverse jump/old bank restoration. No raw reference footage or external music is included.

The actual old/new bank seam is bounded to six pixels per native step in both directions. An independent walk-off without jumping reaches the lower board with nine gems, while the jump earns ten.
