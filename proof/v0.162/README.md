# Marine Village companion — native GBA WIP proof

![Actual mGBA captures of eight original flight phases](native-companion-poses.png)

The companion's wing motion had been reduced to three generic poses and the
original source-facing direction was missing. The native GBA engine now uses
eight source-derived poses in measured order/cadence, with a consistent rooted
body and a measured initial upward/rightward flight. The original source
left-facing switch-tower path, shore loops and retry flight are retained rather
than mirrored globally. Cold checkpoint re-entry normally begins already
airborne; the original retry near Sia is treated separately. The source first
pursuit has no visible following bird, so no additional character is invented.

Source provenance: the supplied Marine Village reference (Papacube), checked
against the same repeated pose in the supplied Level 1 footage. All colors
fit the original native palette shared by normal gameplay and dialogue; twenty
confirmed tree fringe pixels were removed, while six original alternative
edge colors are restored from independently registered Level 1 exposures. The
full source paths and still crops live in `visual_qa/v161-companion/` after
restoring the versioned checkpoint. Explicitly identified offscreen-follow
and cold-entry coordinates are fitted where video has no observation.

`opening/` contains an independent prior/candidate native input run: 68 matched
logical ticks and 86,466 changed native RGB pixels, all inside the exact union
of the independently decoded old/new companion silhouettes. Sia’s position,
camera, health, lives and gems match. All eight original source pose crops
match the exposed native RGB palette projection within 5 RGB levels. Actual
native far-shore controls also exercise all eight phases, four original water
phases and valid OBJ allocation (10,368 bytes peak).

ROM SHA-256: `9707c3205a5f00e9b5ed1c2ab71df787a7c6b6d70dbf242c25c108b8e8495910`.
Raw 33,189,632 bytes; remaining cartridge headroom 364,800 bytes. The exact
v0.161 prior cartridge is independently rebuilt and hash-checked. No audio,
physics, collision, save format, underlying wreck scenery or chase motion was
changed. Physical GBA verification pending. Earlier-level companion corrections
remain a separate WIP milestone; World 2 awaits supplied footage.

## Historical regression results

Independently booted v0.161 and v0.162 with the same actual controller routes:
491 previously certified Marine Village screenshots, plus landing/ascent and
new chase and two warm Marine proofs, for 508 exact comparisons. 186 changed screenshots contain
130,859 companion-only pixels, all inside the exact union of the independently
measured OAM silhouettes and zero unrelated changes. All 29 battery files
(including intermediate earned anchors and recorded-route saves) are
byte-identical. Both exact v0.161 runner opening/ending control CSVs retain
all 275/115 logic ticks and source runner state. After the final conversation,
the companion no longer reappears as a clipped edge fragment; actual dialogue
accepted screens are identical to the previous native result at ticks 295/127.

All 33 Marine-specific historical/native tests, six isolated landing/contact
tests, and two independent companion tests were replayed without failures.
The archived earlier 102 runner-only and 25 original wreck-only source masks
remain untouched, and the complete 1,754-image historical proof overlay
validator passes. A fresh complete project CI is required before publication.

Five further actual airborne callbacks were independently captured to check
an older alternate/wrong-pose color comparison. Across 3,594 companion-only
changed pixels, exactly six incidental wrong-pose color matches changed; they
are explicitly verified inside the companion OAM silhouette. Every actual
Sia pose count, camera/player state, control tick and source landing remains
exact. See `air-overlap/` and its strict independent source-palette audit.

The warm Bayou → Marine → Bayou switch is independently replayed in one native core, with two Marine captures adding 2,368 source-companion-only pixels. All Bayou frames, every telemetry field and all three warm battery hashes remain exact. The original v0.143 packed presentation audit is preserved without modification to gameplay.
