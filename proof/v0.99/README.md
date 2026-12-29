# Actual native v0.99 Marine Village gameplay proof (WIP)

All individual images are direct 240×160 native mGBA/libretro video captures from actual controller input, not footage recreations or concept art. The contact sheet displays them at exact nearest-neighbor 2× for readability. The historical v0.98 before capture was produced with the same genuine v0.98 earned save, identical controller position x1648/foot−76, camera x1536/y−172, tick13. Current source-only background repair and independent blue orb cause only the explicitly measured pixel changes. Earlier controller state and foreground outside those source masks are byte-exact.

- Real standing/vertical miss, airborne blue-energy pickup, actual right-board floor contact, direct source full/glow energy HUD.
- Independent source barrel platform, suspension rope and cargo visible; later charge/projectile/cargo release is not implemented yet.
- Actual save/cold restart and reverse jump retain energy; original lower stage palette restored on reverse.
- Source recording overlays are absent from actual game art. Source occluded sky is explicitly fitted from the same source. No original ROM or physical GBA verification claimed.

See [native checksum manifest](native-proof-hashes.json), [source chronology](../../LEVEL-4-ROADMAP.md) and [visual quality](../../VISUAL-QUALITY.md).

Prior local regression across actual v0.94–v0.97 native screenshot galleries: all 88 captures byte-identical (25 + 23 + 20 + 20). All 31 prior v0.98 views also compared: 144,022 changed pixels total, zero changes outside source-confirmed high sky/blue orb masks. The actual v0.98 earned save and source switch trace retain their original SHA-256 digests. The [per-view native mask comparison](prior-v98-pixel-regression.json) records the inspected camera and pixel totals.
