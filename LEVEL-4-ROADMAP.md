# World 1, Level 4 — The Marine Village (Seaport) (WIP)

The newly supplied reference is 152.137143 seconds / 4,564 frames at 30 fps, SHA-256 `84d90c1d6bd19ca56518a8a2ab4fc6cc7d767190dea0cf45a1db2c292ce1da8b`. The original recording remains private; only runtime reconstruction assets and validation are included.



## v0.82 — Source water registration and guard animation (work in progress)

- The lower 12 native water rows now use a 328-pixel near-world atlas, so source dock shadows follow full-speed near scenery rather than the old half-speed repeated strip. Four independent actual source phases retain the exact original first 240 indexed pixels and recover the newly visible hut region from stationary-camera source F542/F546/F550/F552. All seven held-out source poses improve (mean RGB MAE about 6.03 → 3.14). No fake motion is added to static source props.
- Added source-cropped guard anticipation F526, extended weapon pose F542, and actual white hit form F550. Native animation uses the existing combat timing and independent damage/defeat states, and a previously unused duplicate palette slot supplies true white without changing prior scenery or sprite pixels. All three native cels match their expected visible pixels; water reaches native median RGB MAE 0.97, with 43/43 near and far scroll steps and 857 grounded contacts. Existing collision/save/audio unchanged.
- The user requested animation accuracy across all stages, including living backgrounds rather than static scenes. [Cross-level animation checklist](ANIMATION-QUALITY.md), [continuing visual QA](VISUAL-QUALITY.md) and [actual native motion proof](proof/v0.82/) record the current scope and remaining work. ROM SHA-256 `9774ede6fff5eaef764f56b3e49ff9fe0edb11fb8858c16d54de140646e06e22`, 32,943,540 bytes unpadded / 610,892 bytes headroom. The real moving boat and remaining route are not implemented yet; continue visible artifact and missing animation refinement. Physical GBA verification pending.


## v0.81 — Cross-level capture-overlay and seam cleanup (work in progress)

- The user requested cleanup before further gameplay reconstruction, including previous stages and all future footage. Reviewed native level/menu/intro captures against all four private supplied recordings. Title/menu dark fringe and a stray glyph, a visibly smeared night-sky sequence (56 intro frames), the one-pixel transparent Level 1 terrace seam (38 pixels), five reflected Bayou far scenery banks, the Mountain Tops opening dialogue header, and the complete 45-page Marine opening header/stamp area were refined. Visible unmasked source pixels and genuine in-game white effects are retained; permanently obscured pixels remain fitted rather than exact originals.
- Visual-only indexed patch, independent mask/outside-region SHA audit and exact linked runtime asset checks. Intro changes confined to the specified scene, full 3,226-frame native timing and original PCM retained; 23 audio files are byte-identical. Game code, collision, saves and progression unchanged.
- [Real native before/after proof](proof/v0.81/) and [continuing visual QA checklist](VISUAL-QUALITY.md). ROM SHA-256 `af514d98497ac69355c1873730320c63655ebc2e297694a52e7b338097dcbfee`, 32,919,276 bytes unpadded / 635,156 bytes cartridge headroom. Native mGBA, not physical hardware. Some permanently occluded textures still require further source-led polish. No additional Marine route or boat implemented in this cleanup release.


## v0.79 — Marine Village interactive opening pilot (work in progress)

- The genuine Mountain Tops result now advances with normal controller input into the original-style Marine Village map: previous result values come from the earned native save, followed by 17 recovered source cursor/zoom pages, actual loading timing and the original source entry dialogue. The earlier stage frame is unwound before the new stage begins.
- The observed first fixed-camera shore/dock is now playable with the original source-derived Sia poses, companion movement, source archer and bow cels, actual independent arrow flight, sloping board collision, jump/sword, health damage, defeat/prone animation and life/retry. Four water frames use the actual stationary-camera source exposures; no actors are baked into the background. Hidden actor/recording-overlay pixels are fitted from nearby source exposures.
- A continuous 77,184-sample / 4.71-second mixed excerpt was converted from the supplied entry footage, with earlier same-game source sword/hit/landing cues reused. No missing music was reconstructed. Original independent audio stems remain unavailable.
- Authenticated Marine journal uses six disjoint 80-byte banks at 0xE00–0xFDF. Real native controller progression, aerial landing, two actual sword hits, persisted defeat, fatal contact/single life debit and cold reopening are verified. Slot 3 isolation is exercised using a relocated genuine prior-result fixture (not a full third-file campaign replay); both Marine banks and all older and other-slot SRAM are checked, plus the same journal's host sentinel/CRC fallback test.
- ROM SHA-256 `54aaf0864462dc73a192253f311986774d0a9c2f571aab94112b823f311838a1`; unpadded 31,746,000 bytes, 1,808,432 bytes free. [Actual native mGBA proof](proof/v0.79/).
- Next: extend the real horizontal scrolling, actual adjacent hut/mace guard and moving rowboat, first source gem and plant/rope/environmental animation. Only the initial visible fixed-camera dock is currently playable; no later Marine route or unseen boss/results are claimed. Physical GBA verification pending.

## v0.78 — lossless native cartridge preparation

- [x] Verified the new source, reviewed every 120th frame plus dense opening and end sequences.
- [x] Recover cartridge space without discarding any previous game pixel or audio sample. Lossless 12-byte dictionary for all 26 original title, map-zoom and dialogue pages; row-crop the 655 actual Mountain Tops exterior rows, preserving every index and native DMA addressing.
- [x] Native title poses and prior animation interval verified in mGBA (9/17 native refreshes), exact source frame data at the GBA's original stored RGB555 precision. Previous maps, dialogue pages and Level 3 terrain retained. All earlier content remains playable.
- [ ] Next: actual Mountain Tops result → island map → The Marine Village selection, map zoom/loading and authentic entry dialogue, followed by independent controller-driven opening dock, archer and guard. Register near terrain and independently moving far background from clean source exposures, not blurred panoramas or baked actors.

## Source chronological coverage (observed, not yet implemented)

| Source frame range | Reference content |
|---|---|
| 0–442 | Previous Mountain Tops map result, cursor moves to seaport, zoom/loading, “There he is!! Just have to run across that seaport.” |
| 448–720 | Opening sloping wooden dock, companion flight, first archer and second guard, real jump onto moving rowboat, first green gem, next ladder and guards |
| 720–1080 | Suspended plank/net, second gem, skull, lower boat and world heart, third gem |
| 1080–1920 | Independent ladder platforms, lever mechanisms, pink pipes, large pale creature, upper route and skull pickups |
| 1920–2880 | Lower/upper dock routes, guards and moving platforms, more collectibles, blue orb/HUD, source checkpoint |
| 2880–3480 | Checkpoint statue, orange jumping creatures, crates and gem route; actual death/life tally and checkpoint return |
| 3480–4280 | Successful repeat crossing, blue orb, additional gems through the recorded 22-gem tally |
| 4320–4563 | Confrontation dialogue, two characters at dock/hut, fade to black |

The clip ends at the confrontation; a resolved boss encounter, Level 4 results screen or subsequent level is not present. Do not invent these. Continue the recorded route, then request the continuation if required. As always, exact original code, hidden source details and isolated soundtrack are unavailable. Physical GBA testing remains pending.

## Verification

Start with the genuinely earned v0.77 Mountain Tops cleared save, preserve prior results and all three save files. Add native controller regressions for every actual new reachable section, including reverse travel, collision, original enemy behavior, pickups, moving platforms, damage and retries. Every verified milestone is committed to GitHub with an exact fresh-clone rebuild, green Actions and real mGBA captures. The entire game remains work in progress.


## v0.80 — Marine Village opening scroll and hut (work in progress)

- Extends the genuine native v0.79 handoff into a playable world x8–319. Native camera x0–88 in two-pixel phases, separately measured far x0–44 in one-pixel phases, including odd far crops; no source actor baked into the new stage on purpose. The packed 45 source-registered viewport pages preserve the exact v0.79 opening page. Four independently animated open-water strips retain actual prior supplied source variation.
- Actual source references F448–502 for the camera anchors (near x0,9,18,26,29,32,38,42,52,58,64,76,82,88), and F502/F534/F586 for the second guard ready/raised/prone. The projection preserves visible source exposures and separately removes game actors and the recording title/stamp; hidden material is fitted from registered source samples. The 5,883 unmeasured far-atlas samples are explicitly fitted, not claimed recovered original assets. Background seams/occlusions and unseen engine behavior remain subject to refinement.
- Source archer and mace guard have separate world-space blade, projectile, body and weapon contact; second guard's source poses and attack cadence are fitted to observed interactions. Native controller route tests actual projectile damage, separate mace weapon damage, clearance above weapon, body contact, two sword hits per enemy, reverse traversal, terrain-foot checks, both defeats persisted in the existing authenticated journal, and unchanged earlier SRAM.
- Native mGBA verification measures actual far tree and dock-post motion through adjacent phases, both directions, including source-plate seams. The first boat, first gem and remaining Marine Village are **not implemented**. Continue with registered hut exit F534–610 and original moving boat F620–682, subject to cartridge space optimization. Never fabricate the source ending.

**Build evidence:** 45 camera pages (1,218,304 bytes, 34,697 blocks); 857 terrain contacts, 43/43 actual far 1px and near 2px shifts across adjacent phases, 44 reverse checks RGB MAE 0. ROM SHA-256 `a643b6c1103466dbc39716623fab66b366993114253ab8212ffb9447ea1f507e`, 33,001,380 unpadded bytes, 553,052 bytes headroom. Next lossless packing before boat extension. [Actual emulator proof](proof/v0.80/).

## v0.86 — Hut and dock lip (work in progress)

- Native source camera extends from x0–88 to x0–140, 71 total views. Separate 16-bit dictionary bank: 26 new pages, 24,421 blocks, 515,536 bytes; original 45-page bank remains exact. Source references F504–534 and alternate unobstructed hut views through F588. Ten exact source camera phases preserve every exposed indexed pixel outside explicit actor/capture masks. Hidden source sky and occluded material are fitted from registered source exposures, not claimed exact original code.
- Controller-driven terrain now reaches x369, with the dock lip and real fall/life-debit/retry beyond it. Both guard defeats remain independent. New fifth save location resumes at x348; previous campaign saves preserved. Actual four-phase water extends to the new viewport using source F574–580, retaining all original water indices.
- Lossless UI run pixels save 1,023,069 bytes; all 31 source indexed UI frames round-trip exactly and current native code uses aligned DMA. No music/audio changes.
- Actual emulator proof: [v0.86](proof/v0.86/). Native original camera phase checks and all 26 new forward/reverse views, collision and cold persistence. ROM SHA-256 `2df0c66ba83a5e1e6ab011064286328f0071118ff02af800ccdcd744a40b5c54`, unpadded 32,190,948 bytes, 1,363,484 bytes remaining.
- Next: actual first boat sprite, water platform carry, first green gem, and next dock. Later confrontation/boss and results remain unsupported beyond the supplied footage; do not invent them. Physical GBA verification pending.

## v0.87 — Source first moving boat and green gem (work in progress)

- Extends the camera from x0–140 to x0–320 (161 total two-pixel phases). Three separate new 16-bit dictionary banks preserve all previous 71 camera pages byte-exact. Dense actual source exposures F536–620 and independent near / half-speed wreck / one-fifth-speed sky registration. 31 exact source phases preserve 781,132 exposed palette pixels outside explicit actor/capture masks. Hidden pixels are fitted only from supplied source material. Four independent water phases extend to world x560 while preserving v86 original strip.
- Source F582 empty hull and F598 green gem are independent native sparse sprites. Source deck y129, world x374→448; actual cruise 74 pixels in 100 measured mGBA refreshes (about 1.67s), matching source ~0.75 pixels per refresh, even when logic draws every second refresh. Single fixed-point hull state controls sprite, swept downward foot contact and carrier displacement. Delayed or missed jump does not depart the ferry; the boarding wait and explicit return-to-dock behavior are fitted recovery rules, not source-confirmed idle cycle.
- Actual first gem x494/y95, independent HUD and existing user-source pickup sound. The player can board, collect it, save from the carrier, cold-resume on static dock x348 with the gem and both defeats intact, reboard without duplicate pickup, return and jump back to dock, and fall/retry with life debit. Pre-statue retained pickup and safe anchor are fitted rules; actual source statue remains later.
- Exact intro packing: 793 bounded GBA BIOS LZ77 source records save 920,608 bytes, all 3,226 original deltas byte-identical; actual native first visible VBlank indices identical, zero late/missing/mismatched frames, unchanged source audio sync.
- [Actual native emulator proof](proof/v0.87/). ROM SHA-256 `8502acddc42c864d98b6eaeb3e73d48b3ed4b6b1b1e793c80d3930ea3a37bf5e`, unpadded 32,869,708 bytes, 684,724 remaining. Physical console not yet verified. Next: actual next shore/ladder and flying creature, second gem and remainder of recorded route. Do not invent the unseen boss resolution.
