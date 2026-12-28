# Native reconstruction validation

The current main branch is the v0.45 reconstruction, not the superseded
November/December sampled-route prototype. Historical Actions runs belong to
their original commits and branches, and are left intact. For example, the
last old run (#190) failed the shared-world scrolling bank assertion in
`tools/prepare_scroll_assets.py`; that tool and pipeline are not part of the
current reconstruction.

The active workflow restores all checksummed checkpoint parts, builds the
native 32 MiB cartridge using ARM GCC and binutils, verifies the GBA header
and SRAM marker, and runs real mGBA/libretro controller tests for the linked
Bayou campaign, alternate endings, maps, death/retry, and Level 1/save slots.
It does not copy the original reference recordings, suppress failures, or
modify gameplay. Run the same command locally if the dependencies are
installed:

```sh
ARM_TOOLCHAIN=/usr/bin MGBA_LIBRETRO=/usr/lib/x86_64-linux-gnu/libretro/mgba_libretro.so bash qa/ci_validate.sh
```

As development moves beyond v0.45, extend this suite with the relevant new
controller tests while retaining earlier regressions. A failure is useful
evidence, not a workflow status to hide.
