# Development history — Lady Sia 2 native GBA reconstruction (WIP)

Independent reconstruction of the unreleased original for native Game Boy Advance. Source-supported gameplay, art, animation, collision, supplied audio and progression are reconstructed interactively. This is not a recovered original ROM or engine.



## v0.171 — Fifth source hull and transient blue energy gauge (WIP)
- Actual source F1917–1975 shows a fixed bottom-left energy HUD after the blue orb, not a moving sea creature. Five glow phases and 4,100 source texels recovered, with transparent unstable gauge aperture; the blue pickup now plays the existing same-game orb cue, not the green gem cue. No new soundtrack or unsupported magic behavior.
- 25 distinct actual source exposures and 3,371 sampled interior hull pixels justify using the original repeated fifth hull, located at world x2051. Source seventh camera witness places the next real green gem at x2039/y67. Source run counts four green gems here; native QA route collects the optional earlier gem too (five), with blue separately persisted. Native direct jump and floor contact, cold cp9, reverse to fourth vessel, return and prior journal preserved.
- Expanded source sky 784×96, 69,120 prior native pixels byte exact, 4,193 new source pixels and 1,951 explicitly fitted hidden source-neighbor samples only. All 15 previous native gameplay states are exact; four prior screenshots differ by exactly 2,143 source-projected hull, gem and HUD pixels, zero unrelated. Eleven new actual proof screenshots. Unpadded 33,090,056 bytes / 464,376 headroom. ROM SHA-256 367a38671ed473016cb58acc10904378231ff3608537fa20e5490c01371f8da4. [Actual native proof](proof/v0.171/).
- Next source section: green gem above water, fifth hull to beach, checkpoint light and genuine enemy encounters. The original source executable and later gameplay remain unavailable/unfinished, not claimed complete.

## v0.170 — Long source raft, black pirate and fourth hull (WIP)
- Source frames F1740–1910 establish the 341-pixel long rope raft, distinctive barrel lid animation, static barrel/rope props, next black pirate and actual fourth unsailed hull. Source actual registered eyes/soles and weapon poses; no invented room or spawn. The fourth green gem and visible blue pickup are collected by real controller contact, with separate saved flags; blue is not counted as a green gem.
- Actual drifting raft ride to source end, genuine jump and landing, reactive barrel sword contact, long pirate inflicts damage and requires four actual sword hits, two observed prone poses, then actual fourth rowboat landing and cold checkpoint. Optional reverse landing on previous raft and forward return are both native. All five defeats, four gems, blue item, HP, lives and prior SRAM persist. Source energy behavior only as observed, later magic remains WIP.
- 25,232 original art texels including 1,765 explicitly fitted same-phase original rope pixels; 24-pixel tile period independently matched. Eighty source patches verify both distant repeated wreck placements. Extended sky 720×96 retains all 55,296 prior native pixels exactly, adds 10,169 actual source sky pixels and 3,655 explicitly fitted hidden-source-neighbor pixels. Original audio unchanged.
- All 46 earlier actual native states identical. Exactly two earlier images receive 378 newly exposed source-projected pixels, zero unrelated differences. 15 actual new native proof captures. Unpadded 33,077,744 bytes; 476,688 bytes headroom. ROM SHA-256 d8632ff3e4687854e7fa7c13e02612130c6f41c89acaa29acf660b0eeaf9cc1a. [Actual native proof](proof/v0.170/).

## v0.169 — Continuous sword-hook crossing and third boat (WIP)
- Source frames F1435–1480 establish the distinct third sailing vessel, small raft, rocks, three actual one-handed sword-hook hang cels and seven source pull cels. Controller input performs the real ledge catch and climb in the continuous scroll; deliberately missing the hook causes a fall and returns to the fixed upper galleon checkpoint. A reverse jump from the third boat reaches the first raft, and the forward source route resumes.
- Actual third gem collection, drifting-raft landing/carry, deliberate fall and return to the fixed third boat, with four defeats and all collected gems retained. Moving raft never becomes a save point. Cold restart preserves journal and all earlier-stage SRAM; no room changes, fabricated routes or unseen boss handoffs.
- Expanded 576×96 sky tracks one-quarter camera in both axes rather than clamping the opening panorama. 34,919 exact source pixels, 7,245 retained old visible pixels and 13,132 explicitly fitted covered pixels from same-layer source neighbors. Thirty source island patches verify an 80-pixel prior parallax placement error. Earlier 25 true native gameplay states are identical; source-layer changes verified by exact RGB projection, zero unrelated differences.
- Native source crossing art, ten hook and pull cels and exact palette/witness audits pass. 46 current actual mGBA screenshots. Unpadded 33,030,308 bytes; 524,124 bytes headroom. ROM SHA-256 28f9f85cc68a0ba5bfe68c7d5abe094413e086774880201c827012086534c996. [Actual native proof](proof/v0.169/). Work in progress.

## v0.168 — Lossless intro dictionary, no gameplay changes (WIP)
- Recover 619,964 visual bytes for later source-supported World 2 areas. The actual native decoder expands 3,226 records with 2,626,781 exact destination writes; 916 historical BIOS LZ blocks retained. All 6,426 actual video callback hashes and complete PCM callback byte stream match the original prior verified build. No changes to source music, gameplay, artwork, timing or save format.
- Unpadded 32,931,612 bytes; 622,820 bytes headroom. Full local historical native validation and 25 exact current galleon images pass. [Reproducible verification](proof/v0.168/). ROM SHA-256 1a2185ff54f46c6a9c1316662c35bb0d611d69161f4a8413797fb1293a8ebbca.

## v0.167 — Source galleon route (WIP)

- Native actual route through the second vessel, first and second gems, galleon gap/raft, ladder ascent and reverse descent, and red and black pirate fights. Four real defeats, actual additional damage and cold checkpoint persistence. Earlier save journals remain unchanged.
- 36,207 registered near-galleon source pixels and 6,308 independently registered mid-layer wreck pixels. Source palette preserves all 164 previously referenced slots, uses 92 formerly unused slots, and independently witnesses the island, guard, strike and prone cels. Separate source-fitted horizontal/vertical parallax.
- Direct parity-safe indexed spans with 49,560 bytes recovered by deduplicating existing base near-span addressed storage; no change to the original terrain-renderer path. Source music unchanged. Earlier far-row packing attempts did not meet native timing and were not shipped.
- Unpadded 33,551,576 bytes; 2,856 bytes headroom. [25 actual recaptured native image hashes and controller proof](proof/v0.167/). Native ROM SHA-256 93ca9f402c3297a83c6cbd8aa92ce6cf38c2381a414c82fd83db87a047bf7006. The stage remains incomplete.

## v0.166 — World 2 Pirate Ships native opening (WIP)

- The genuine earned World 1 boss journal unlocks the observed rotating Whirlpool/Pirate Ships selectors and original loading/entry dialogue. No unseen reward-to-map transition is fabricated.
- Source registered terrain, independently matted rowboats, source pirate cels, original normal Sia/companion poses and clean source waters render interactively. Far clouds use one-quarter source-fitted horizontal and vertical parallax, removing stretched sky during jumps. The first deck, genuine damage/recoil, five sword hits, first gem, second deck, real falls, Continue and cold save are verified. Earlier campaign and unrelated SRAM remain exact.
- Exact three-second supplied source PCM slice and source event cues; no new soundtrack reconstruction. Separate source evidence/masks and sixteen genuine native captures in [proof/v0.166](proof/v0.166/).
- Native unpadded ROM 33,537,012 bytes; 17,420 bytes free. Next: lossless cartridge recovery and next source-supported route. All World 2 level/boss recordings supplied. Project remains WIP.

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

## v0.78 — Marine Village source received and lossless cartridge preparation (WIP)

- New World 1 Level 4 source is verified: 4,564 frames, 152.137143 seconds. The source shows the seaport opening through a final confrontation and fade; no resolved boss fight or Level 4 results are shown.
- Lossless 12-byte native dictionary packing reconstructs all 26 previously stored title, Mountain Tops map-zoom and Mountain/Bayou dialogue pages byte-for-byte. The 655 exterior terrain rows are cropped to occupied source ranges, with guard bands and native DMA parity preserved. No previous visual/audio material discarded. Actual title refresh intervals remain 9/17 and all six zoom cels retain six-refresh intervals, matching the prior native build.
- ROM SHA-256 `370ed38cce99fa4eb7c298ba61c7b80890ffea95f3bedabe5d852d3229a84074`; unpadded 30,877,252 bytes. Net 1,487,144 bytes recovered, 2,677,180 bytes free; existing Levels 1–3 remain intact. [Actual mGBA proof](proof/v0.78/).
- Next: reconstruct the real Marine Village map/entry and opening dock using the new reference; [Level 4 roadmap](LEVEL-4-ROADMAP.md). No playable Level 4 section is claimed yet. Physical GBA testing pending.

## v0.77 — Level 3 source-supported route and inherited charge controls

- Fitted inherited charge/release controller behavior from the earlier stages using the existing source-derived charge pose, six orb animation cels and HUD. The Mountain Tops source shows blue energy pickups, not a clear cast; no original Level 3 internal charge rule is claimed.
- Native actual B-edge sword, held charge and directional release, weak/medium/full shot, swept one-contact projectile collision, persistent guard defeat and spent energy. Cold save, medium ranged attack, spent weak-cast fallback and checkpoint rollback are tested. The actual spent-energy final cable route yields a dynamic score of 48; the standard unspent route remains 73.
- Final chronological source review covers all supplied 13,053 frames at sampled landmarks and earlier dense source registration, including the early optional bridge, deaths, retries, lower fog branch, final cable route and results. The 22 Mountain Tops controller save handoffs are audited from the fresh 15-segment Bayou clear to genuine native results; these are linked segments, not uninterrupted playback. [Level 3 final audit](LEVEL-3-FINAL-AUDIT.md).
- ROM SHA-256 `6b2a8467d5afe1d31fae1c75a444f6d38e7fed3496f860c59cb5d590e2022866`; unpadded 32,364,396 bytes, 1,190,036 bytes free. [Actual mGBA proof](proof/v0.77/).
- The supplied Level 3 route is reconstructed through the original-style results, including observed alternate paths. Exact hidden original code, full isolated soundtrack and physical GBA hardware remain unverified. The overall game remains **work in progress**, with Level 4 and later content pending its reference footage.

## v0.76 — independent source-measured sky scrolling (work in progress)

- The original Mountain Tops sky shifts vertically at approximately one tenth of the camera movement, independently of the distant cliffs (one fifth). The native palette now follows that observed gradient rather than baking different sky colors into rectangular terrain patches.
- Measured 94 registered source poses; trained on 47 and improved all 42 usable held-out poses. Weighted RGB mean absolute error on validated sky-class pixels fell from 10.104 to 2.880. Only 293,746 indexed sky pixels in the reachable crop changed; non-sky pixels, original actors, lower fog and the previous terrain remained unchanged.
- Actual native cable-route captures verify the independent palette at 16 camera positions, with normal final landing, results, reverse traversal, fall/retry and cold saves. Source-obscured art remains fitted. Original recording stays private.
- ROM SHA-256 `e02bd92357f59eb2201eef1a858fb09aac26734ed2c47d9c682d6b55b70cfb78`; unpadded 32,357,820 bytes, 1,196,612 bytes free. [Actual mGBA proof](proof/v0.76/).
- Next: final chronological and gameplay continuity audit, including the inherited charge/release mechanic from the earlier levels. No Level 4 content is invented. Physical GBA verification pending.

## v0.75 — source-matched Level 3 sound (work in progress)

- One continuous 65,948-sample source excerpt from actual quiet lower cave lift F7035–7156; source boundary waveform correlation 0.902. Original mixed source only, not a reconstructed soundtrack.
- Actual non-contact sword sample from F4806–4811, repeated waveform matched 37 of 41 other candidate slash-event windows; several correlations above 0.94. Native 2,624-sample cue on real button edge, no repeated triggers while held or phantom damage/save changes. Prior source gem/checkpoint cues independently corroborated; other effects not all isolated.
- ROM SHA-256 `72efd97089f599a5dcd0d4514107111eb253651b67a18bbca3aaf180fea207bd`; unpadded 31,769,420 bytes, 1,785,012 bytes free. [Actual mGBA proof](proof/v0.75/).
- Remaining final visual transitions and chronological source audit pending.

## v0.74 — source-observed far cloud and cliff layer (work in progress)

- 109 registered exterior video poses; 55 training observations, 53 usable held-out poses. 92,215 confidently measured pixels; correction of 23,363 native indexed pixels, weighted RGB MAE 9.874 → 7.514 after original palette quantization. No change outside selected positions.
- Actual 16 native cable route captures show corrected camera-relative far layer; final landing, results, reverse traversal, fall, retry and cold save remain intact. The original source frames and mixed recording remain private.
- ROM SHA-256 `9753066c514d70b79a3f8e39c68c8185e1cd186b3fc85403b37a4cff3c9c39bc`; unpadded 31,832,620 bytes, 1,721,812 bytes free. [Actual mGBA proof](proof/v0.74/).
- Final chronological animation and audio trigger audit remains pending; no claim of completion or original internal code.

## v0.73 — source-measured spatial fog and smooth native palette (work in progress)

- F6860–7160 source wall cloud fit from 63,633 measured pixels. Independent foreground camera shift approximately 1.45× horizontal and 1.20× vertical; six held-out alpha MAEs 0.020–0.027.
- Native disjoint far/near/cloud spans preserve original occupancy; 61,868 selected wall pixels, no added pass over the full framebuffer. Local 28-entry GBA palette ramp uses duplicate slots absent from every linked indexed actor and reachable lower background; switches at VBlank, no other palette changed.
- Actual lower native playback checks 5 camera positions and pixel matches, 988 grounded contacts, 2,955 frames, cold fixture byte-identical to v0.72. No original recording included. Fog over detailed textures and actors remains fitted; comprehensive presentation and sound audit continues.
- ROM SHA-256 `5f104bfc77c3f8b99b43a17bc4ebbddafc5c545cace50f2d29ea572fe4f64ba4`, unpadded 31,832,620 bytes, 1,721,812 bytes free, IWRAM 27,356 bytes. [Actual native proof](proof/v0.73).

## v0.72 — source descending bird, distinct sword guard and source audio (work in progress)

- Actual same red nest bird F6580–6740 launches beside the tenth ladder and dives at the first moving lower platform. Flight path is fitted to the observed behavior; actual body overlap, one HP debit, hurt flash, retreat and normal controller evasion. Previous bird's defeat flag is shared; no additional enemy spawned. Companion is not shown on the source lower route, and the reconstruction now respects that.
- Actual lower olive sword guard source cels from F6860/65/75 and F6891/93 provide a distinct costume, walking pose, ready, white hit, settling and prone cels, with both orientations and exact sparse-span verification. Corpse disappears after the source-observed defeat interval; two real sword hits and cold persistent defeat verified. Source frames with Sia's green arc obscuring the guard were not used for hidden pixels.
- Continuous source-provided PCM passage at 359.115s, 131,896 samples at 16,384 Hz (8.0503s), boundary waveform correlation 0.9664. Exact supplied source conversion to signed 8-bit PCM; no external music or generated replacement. Native timer/mixer wrap and gameplay hit/landing triggers verified (251,270 stereo sample values, RMS ~1,300). This remains a mixed source passage, not a verified full isolated soundtrack.
- ROM SHA-256 `16f0a3af031a03ae40176a048106c82339b187ba894138824eae790cfda5c319`, unpadded 31,437,888 bytes, 2,116,544 bytes free, IWRAM 26,940 bytes. [Actual native proof](proof/v0.72). Remaining spatial fog/presentation and source audio fidelity audit before Level 3 completion; physical GBA hardware untested.

## v0.71 — source lower cave branch (work in progress)

- Actual F6620–7360 lower ladder extends to measured source rung end, original fixed deck/sign, source registered dark wall and fog-obscured edges, lower archer board, two independent actual source vertical boards. Lossless span-packing of legacy terrain frees 1,953,597 raw bytes before linked changes. New lower strip extends through world y1100 with disjoint compositing; no old source art is discarded. Source fog wash fitted using native BG2 brightness.
- Source guard and archer use independent body/sword/arrow-tip collisions and genuine source sprites; actual lower world heart is distinct from HUD. Reverse source lip hang/pull, real unsupported fall/debit, original Continue? map, checkpoint, and warm/cold equality. Source timings and occluded pixels fitted; no recovered original binary claim.
- Earlier cable and cave regressions now assert newly restored lower terrain catches their formerly unsupported drops, then test genuine lower voids and identical checkpoint rollback. Native lower route captures 993,012 mixed audio samples (RMS 1,194), gameplay event requests gem/hit/landing/sword 1/5/4/3. Existing exact supplied source audio retained; no isolated stems claimed.
- ROM SHA-256 `02ed8acd7b9c16e53dda4055f46b72ec8f09fcaff000a09cb6ee8e48b6402990`, unpadded 31,303,444 bytes, 2,250,988 free. [Actual native proof](proof/v0.71). Final source fidelity audit remains before Level 3 completion. Physical GBA untested.

## v0.70 — source early alternate route and original Continue? scene (work in progress)

- Source F2300–2670 actual upper cliff/wood brace and two static boards, decorative skull sign, separate source whip guard and lower rock archer. Source actual near textures registered directly, earlier baked far rectangular preview replaced with source-registered continuous pillars and cloud gradient; occluded segments fitted only from supplied scene texture. Actual two additional green pickups, not a second skull or a world heart (the source red heart in this sequence is HUD). Independent high gem bits 23/24 and enemy flags beyond the existing clear flag preserve old saves.
- Native controller route from genuine cleared Bayou: independent whip arc/body and arrow swept-tip damage, real sword defeat, deliberate missed gem, backtracking and later pickup, lower archer defeat, actual reverse ledge hang/pull-up, first original ladder/lower bank and cold return with three collected gems including two alternate pickups. Genuine fall, one-life durable debit and warm/cold identical opening retry. 799 grounded contacts / 3,459 emulator frames. Native audio capture 930,468 samples, RMS 1,170; source-event requests gem/hit/land/sword 2/4/5/2.
- Source full-footage audit found genuine animated Continue? illustration F7420–7520 (earlier fallback was incomplete). Actual observed 10/9/8 countdown and acceptance cels, native countdown/quit/timeout, exact supplied mixed idle and accept cue excerpts from F7430–7510, actual source map/zoom and checkpoint or legacy retry. Hidden source room edges and remaining countdown numbers are fitted from genuine source pixels/glyphs. 153 grounded contacts / 2,261 native frames, 425,734 actual audio samples. Wait deadlines updated only for the added source animation/map; previous state assertions retained. Earlier Level1/2, existing v69 results, all 3 slots, source Game Over and actual current native regressions retained.
- ROM SHA-256 `2ef7fed48e0d7f515f008eb0eed467164dc1ff5180d76e54bd0c1ff28f853424`, unpadded 33,016,348 bytes / 538,084 free. [Actual native proof](proof/v0.70). Source audit additionally identifies lower cave path F6620–7360 from earlier unsuccessful attempt (lower ladder, boards, two enemies, lift/return, fall). This remains pending before Level3 source-supported completion; no later stage invented. Physical hardware untested.

## v0.69 — final Mountain Tops cables and source results (work in progress)

- Actual source F12570–12930 three independent moving cable decks; registered near attachment rocks and final shelf, independently scrolling pillars/clouds, source board cel and pulley/slings. Source occluded top and hidden rock pixels fitted from neighboring supplied texture; no baked character, HUD, gem or recording graphics. Near width 3584, far width 2560; preserved previous terrain and validated all 225,120 even-camera disjoint span projections.
- Actual normal-input timed launch and swept deck collision, per-deck dwell/reversal and no-input carry, separate pickup bits for source gems 21–23, real final rock terrain ramp. The source victory pose and results are native, not video playback. Fully dynamic score from actual state: 23 gems, four skulls, 5 health points, 25 energy, rating 73. The v68 inherited timer starts after legacy migration; example results 00:30 from 1,808 ticks, not the original recorded 02:12. MTN2 clear flag bit3 freezes results; prior bank format/slots and checkpoint snapshots retain compatibility.
- Actual reverse jump to cave, cold 21-gem restore, unsupported fall and own checkpoint rollback to nine gems, warm/cold result and retry equivalence, unchanged earlier slot regions. Native result cue is the exact previously supplied mixed audio, verified against Level3 at 431.418 sec; native result audio capture 82,292 samples/RMS 2,707. No external or synthesized music. 1,167 grounded contacts / 3,199 native frames. Unpadded 32,630,864 bytes / 923,568 free, ROM SHA-256 `45a92453353f0b4e6ccef1995c2be50986c56782edfe460b584a29350564be48`. [Actual native proof](proof/v0.69).
- Next: earlier alternate bridge F2320–2620, source presentation and animation/audio audits, full source-supported completion before requesting later footage. Full game WIP, physical hardware untested.

## v0.68 — main cave ladder, upper flying creature and final launch (work in progress)

- Registered source F12300–12570 lower sign deck, actual main ladder and upper shelf, clean right cliff and source cable pole. Source-visible lower rungs can be traversed down and up; their unseen destination is not invented. Actual source ladder catch, pause, reversal and both upper/lower landings. Native expanded indexed banks retain earlier near/scenery; source sky/cloud silhouettes remove the prior far rectangular seam, 100,240 projection rows exact.
- Actual source orange spin cel F12390 separated from prior same-species source wing and falling cels. Independent upper flyer with fitted pursuit/spin/body collision; actual contact damage, source spin, three real blade strikes, falling defeat and durable independent state (MTN2 extra flag bit2). Native optional upper path reaches right source cable pole; next suspended board/gem are source previews, not yet reachable.
- Native cold upper shelf save retains 20 gems, four skulls and actual defeated flyer; full reverse ladder and re-ascent, true unsupported lower-deck drop, warm/cold checkpoint20→9 restores source upper flyer and preserves all old SRAM bytes and other slots. 686 grounded contacts / 3,273 emulator frames. Unpadded 32,062,664 bytes / 1,491,768 headroom, ROM SHA-256 `9bf14675b4907ba6a50fa9db55e2860f527a79ca0956ce78cc7f77d4e6d6f488`. [Actual native proof](proof/v0.68). Existing supplied audio assets unchanged; exact original AI and unseen areas fitted, physical hardware untested.
- Next source F12570–12930 three final suspended boards/gems/landing and F12950 actual results, earlier alternate bridge F2320–2620, final presentation/audio QA. Full game WIP.

## v0.67 — Mountain Tops final cave entry and backward-compatible save journal (work in progress)

- Registered F12240–12400 actual cliff lip, sloping cave wall and floor, source main ladder / upper shelf and lower sign deck previews. Actual source two nest cels, independent skull and both gems. Source upper rock is recovered from later clean frames and source-obscured edges fitted; no recording overlays or baked actors. Actual clean alternate controller jump, source-style Up hang and pull-up onto p44, correct floor contact, 19th/20th gems and slash-only fourth skull. The next ladder / upper route remains WIP.
- Source idle nest remains unprovoked on the recorded route. Optional close airborne contact causes genuine HP damage and provokes same-species fitted flight. Three real sword strikes defeat it with falling source cels, durable independent state and source-derived empty nest. Main source-route fixture retains the live nest; optional defeat fixture is separate.
- Journal MTN2 uses a disjoint 60-byte bank at SRAM 0xC00, two banks per slot, full-record CRC and magic last; legacy 48-byte records remain byte-exact and migration triggers only on new durable cave content. Actual independent extra flags, original source checkpoint snapshot, active timer (legacy historic time unavailable), cold 20-gem/four-skull restore, deliberate newest CRC failure recovers previous v2 bank; both bad recover genuine v0.66 legacy save. Reverse to cable and cold cave anchor, true gap fall and own checkpoint20→9 warm/cold byte-identical.
- Retained old near/far bank indices and exact new cave span composition; 36,960 source projection rows checked. New cave renderer skips hidden far pixels, and native Bayou→Mountain handoff unwinds the earlier stack before the next level. This resolved a real stack exhaustion in dense cave retry and native plan-late issue; actual before/after shared gameplay captures are pixel-identical. 1,403 grounded contacts / 6,099 native frames in new test. Unpadded 31,846,316 bytes / 1,708,116 headroom. Native ROM SHA-256 `a687c761e0174f6711d0633f71b34f3d98e44a72a2c5c20102f3c67839a149a4`. [Actual native proof](proof/v0.67). Existing supplied audio assets unchanged; physical hardware untested.

## v0.66 — Mountain Tops second suspended cable board (work in progress)

- Source F12060–12240 actual moving deck, separate slings/pulley and clean source cable, new independent far pillar, source sky gradient (removed previous upper pale seam) and cloud exposures, right cliff and two source nest preview cels; no actors or recording UI baked into scenery. Occluded cliff interior and return timing fitted. The next cave ledge, skull, bird and gems are visible source previews and not yet reachable; no full-level completion claim.
- Actual 153-pixel cable travel x2193→2346, foot y750→707; ~1 pixel/native tick with measured left dwell and fitted far dwell/return. Real braked jump onto board, swept top, no-input horizontal/vertical rider carry through both reversals and normal reverse jump to safe upper island. Actual source gem x2279/y717 (18th gem) and independent blue orb x2330/y695 from body contact during ride; timed source orb HUD and existing supplied cue.
- Unsigned independent orb bit31 preserved by previous 48-byte journal layout, real cold board recovery to prior safe island retains 18 and orb without duplicate reward. Actual unsupported right approach fall commits one life, Continue restores own 9-gem checkpoint including cleared new pickup bit; warm/cold retry byte-identical. 745 grounded contacts / 2,110 native frames in new test. Unpadded 31,686,244 bytes / 1,868,188 free. Native ROM SHA-256 `db071919503ef75429950a7c97685567efc599d8599832e04d388f584d00d8d8`. [Actual mGBA captures](proof/v0.66). Existing supplied audio assets unchanged; physical hardware untested. Next: final cave, source skull/enemy, ladder and result; backwards-compatible journal extension needed beyond bit31.

## v0.65 — Mountain Tops upper cable anchor and spike rock (work in progress)

- Registered F11980–12100; recovered the actual upper rocky island, wooden cable pole and visible cable, spike rock and actual guard ready cel. Same-species source hit/tumble/prone cels retained; two visible sword hits fit the source. Hidden geometry is fitted, not presented as recovered engine data.
- Corrected the moving deck from a fitted upper y762 to source-observed y810 with a 100-tick stationary dwell. Actual board carry, controller jump onto upper island, guard body contact damage, two sword hits, cold defeated state, reverse board jump, real spike head collision and unsafe anchor protection. Actual gap fall restores the player's own 9-gem checkpoint, warm/cold retry identical. 17 gems/3 skulls retained.
- Lossless exterior strip packing stores changed x1024–2559 rows445–1004 and reuses the unchanged left bank. Recovered 517,260 bytes net headroom; original cave retained. 820 terrain contact checks, 3,549 native frames in new test. Unpadded 31,662,680 bytes / 1,891,752 free. Native ROM SHA-256 `93af997859f43e502261e448b1a4a66bdbae773b204330ae663ba0f19cbfaa1d`. [Actual mGBA captures](proof/v0.65). Existing source audio remains unchanged; physical hardware untested. Next: moving cable and final cave.

## v0.64 — Mountain Tops vertical moving board and diagonal archer (work in progress)

- Registered F10460–10560 and repeat F11650–11760. Recovered actual independent wooden deck cel and lower floating island, direct source crest exposures (small occluded gap fitted), and source archer ready/draw/tumble/prone species poses. Extended only the exterior atlas width, preserving all earlier cave pixel indices and timings; clean source sky continuation, no recording overlay or actors baked.
- Actual board x2065..2118 moves ~1 native pixel/tick, measured lower dwell around 100 native ticks, fitted upper endpoint/dwell. One-way swept collision, synchronized visible top/feet and real no-input carry through upper and lower reversals. Cold save while riding resumes the last true static platform. Real gem x2068/y834, 16→17, and genuine jump onto the lower archer island.
- Actual separate bow creature and source diagonal arrow cel; fitted aiming/two projectile angles, one slash defeat and durable independent state. Native arrows really reduce HP, and lethal airborne hit commits a single life debit, then actual fall to rock, source-style kneel, prone and life tally. Warm/cold pending retry byte-identical. Genuine 17→9 checkpoint rollback restores source archer and pickups. Existing original supplied audio assets unchanged.
- 1,467 grounded contacts / 4,482 emulator frames in new test. Native ROM 32,179,940 bytes unpadded /1,374,492 free, SHA-256 `654197e8e18f7a7b1c04c67acc4f1f8b1d0e19849ca4a21e67ad1ad2b67cf7ef`. [Actual mGBA captures](proof/v0.64). Still WIP, physical hardware untested; next upper cable anchor island, guard and moving cable.

## v0.63 — Mountain Tops lower archer bridge (work in progress)

- Registered supplied F10425–10460 and repeated F11590–11630, including full exposed rock shelf, sagging wooden bridge, right sign pillar and visible foliage. Source lower deck/rock contacts use measured visible crest and fitted collision. Separately recovered continuous source sky and clean cloud strips. Hidden rock continuation fitted, non-solid; no source recording overlays or baked actors.
- Actual independent green gem at x1897/y856, with a genuine step-off from p37 onto the lower rock p38, or a full jump bypass to the bridge. Native sixteenth gem, p38–40 connected contour, reverse bridge traversal and actual mirrored right-lip jump/Up grab/pull back onto p37 (source-style reverse mechanic fitted).
- First lower bridge archer uses actual source ready/tumble/prone cels and previously recovered identical bow aim/loose cels; one slash as observed in the supplied walkthrough, independent optional arrow and body damage, fitted wind-up on a slower approach, durable defeat. Source sword/hit/gem/landing cues reuse supplied runtime audio; no new soundtrack.
- Native actual p40 cold save, 16 gems and 3 skulls; genuine unsupported fall, 16→9 checkpoint rollback restoring defeated archer, warm/cold retry equivalence. 720 grounded contacts / 3,855 emulator frames in new test. Native ROM 31,858,700 unpadded /1,695,732 free; SHA-256 `76743e7cdca41e2ddb7bf0254caf9d883b8d31532e4b4383b65b973cfd9f32da`. [Actual mGBA captures](proof/v0.63). Still WIP, physical hardware untested; next moving board, next gem and independent diagonal archer.

## v0.62 — Mountain Tops lower skull deck and next island (work in progress)

- Registered supplied F10280–10395 against the actual deck and rock island (clean island matches up to NCC .998), with separate far-layer registration. Recovered wooden deck support, small source sign, actual lower rock and yellow foliage, and the next plain floating island. Recovered continuous source sky gradient and clean visible source clouds without copying the recording overlay or actors into scenery. Hidden pillar continuation below recorded rows is fitted and not solid; no claim that unseen artwork is exact.
- Lower p36 wooden deck and p37 island have one-way swept foot contact, actual source-height separation, reverse jump to the earlier sign ledge and island-to-deck. Raised/lowered purple skull collectible uses the original source cels, real blade-facing overlap and source dissolution, no damage on body overlap and no automatic tally. Earned third skull uses existing source-style HUD glyph.
- Actual independent green gems at x1792/y760 and x1852/y800; real bypass, airborne collection and later return, native 13→14→15 gem tally. Genuine cold save p37 at x1828/y831 with 15 gems, 3 skulls and earlier defeat flags. Actual unsupported gap and Game Over/Continue restore player’s own 9-gem/2-skull checkpoint; 15→9 and 3→2 verified; interrupted retry warm/cold byte-identical.
- Native ROM 31,540,920 bytes unpadded / 2,013,512 bytes headroom, SHA-256 `9e580764cba32c596c1368439d17bb448f481b621cdc08107f964e44fac6722b`. [Actual mGBA captures](proof/v0.62). Existing source audio assets preserved and actual sword, hit, landing and pickup cues trigger. Level 3 WIP: next lower gem x1899/y856, archer and bridge, remaining source routes and earlier alternate bridge, full fidelity/audio/results. Physical GBA untested.

## v0.61 — lossless cartridge-space recovery (work in progress)

- Store the exterior foreground's changed full-width rows 445–813 once; reuse the earlier bank on every other row, preserving exact indexed colors and spans, both far banks and the non-exterior cave strip.
- Recovered **1,730,180 bytes** of real ROM headroom without reducing image quality, animation, scrolling, gameplay, music or sound assets. Native ROM 31,341,720 unpadded / 2,212,712 bytes headroom, SHA-256 `b4a879bc3d90ea192a30d894469aaa4ed08c7af20803742a15b07ea306d14a49`.
- All 36 native tests and 15 linked segments pass. Compared against the original v0.60 native build: 532 actual captured PNGs and 14 earned Mountain save files match byte-for-byte; dense cave (5,478 frames) and vertical lifts (5,869 frames) raw callback streams have matching SHA-256. [Native mGBA captures and verification](proof/v0.61). No source gameplay changes or new gems in this checkpoint.
- Next: reconstruct actual lower skull deck, optional green gem, lower island and next descending source route. Level 3 and the full game remain WIP; physical GBA untested.

## v0.60 — Mountain Tops two vertical elevators and lower sign ledge (work in progress)

- Source F10030–10280 reveals two independent vertically moving wooden decks; removed the former baked preview, extracted both clean source cels from F10120, and implemented a one-way swept top, actual input jump, distinct per-lift support/carry, and independent vertical phase. Board 1 starts at y556, observed descent ~1 pixel/native tick; native arrival y607 close to source F10080 y609, fitted dwell/reversal between y556–646. Board 2 source phase at y683→652 then descends towards y715, fitted endpoint dwells and reversal. Native tests prove foot==actual moving top on both, no input carry through reversal, transient cold save uses last real static island/ledge. No scripted teleport or fake ground.
- Actual next spike rock, source left wall, three source star-wheel cels, source lower right distant pillar and mist. Individual spike-tip boxes: the observed jump transfer strikes overhead spikes and reduces HP, an alternative careful step-off reaches lift 2 undamaged. Actual wheel/body contact reduces HP, and source-sampled left cliff profile blocks wall passage. Earlier cave retains its own byte-exact full near bank and original fast renderer. A compact renderer attempt exceeded crowded cave timing; the verified v60 uses separate near banks to restore timing. Cartridge headroom must be recovered losslessly before further growth. Some occluded wall pixels/physics are fitted and the farther next deck is scenery-only until the next milestone.
- Actual lower sign ledge p35 and independently patrolling source guard ready/walk/hit-flash/tumble/prone (F10190–10240). Real enemy body damage, fitted two-hit sword defeat, durable live/dead cold states, 13 earned gems retained. Native reverse transfer from new ledge to lift 2, cold restores ledge; actual fall/Game Over 13 and Continue restore own 9-gem checkpoint, including later enemies/HP/collectibles, warm/cold interruption byte-identical. Prior deliberate-miss routes now use an actual gap because formerly unimplemented lower source terrain has been recovered; genuine previous earned saves unchanged.
- Native ROM 33,071,900 unpadded / 482,532 bytes headroom, SHA-256 `ab32b1b67952edad232229e3b95bd163b805f33169438b7f6d7413022b6cfead`. [Actual mGBA captures](proof/v0.60). Existing supplied mixed audio preserved; no external music or recording playback. **Next:** source lower skull creature, further actual gems and rock descent, original earlier alternate bridge and remaining presentation/audio/collision/results. Full game WIP, physical GBA untested; no claim of original engine source.

## v0.59 — Mountain Tops right arch and lower island route (work in progress)

- Native moving-board jump now reaches the original right fixed deck and arch (F9890–9970). Retained original summit silhouette, arch opening, pink shelf, wood and rope. Direct source registration +73,-50 F9910, +103,+14 F9920, clean F9970 +14,+45 near match (NCC .998 rock/.995 deck). Widened near/far atlases and separately preserved the prior cave's rightmost strip byte-exact. Source F10025 lower distant pinnacle/mist replaces part of the old flat cutoff; other occluded edges and distant base continuation remain fitted.
- Actual tan guard ready F9890, source white-hit style, airborne knockdown F9936 and prone F9960. Independent fitted two-hit encounter with real body and blade boxes, airborne attack and second grounded attack, source hit effect/cue. Deliberate body contact reduces HP; correctly timed blade attacks defeat the guard without damage. Both alive/defeated cold states verified. Source observed no additional ranged/whip attack, so none invented.
- Source lower path F9970–10030: true unsupported descent onto first plain island, actual third exterior green gem x1837/y465, spike rock with four fitted tip boxes, fourth exterior gem x1725/y494 and west plain island. Real 11→12→13 tally; bad step hits actual spikes and ordinary cold recovery retains last safe island, correctly timed jump clears all spikes. Reverse jumps from western island to first island and back onto arch verified. Normal cold save retains 13, guard defeat, HP and earlier files; actual loss/Continue 13→9 restores checkpoint and enemy. The v0.58 intentional-miss test now uses a true gap at x1659 because former WIP void x1713 has an authentic recovered island; the genuine previous earned save remains unchanged.
- Native ROM 30,396,344 unpadded / 3,158,088 bytes headroom, SHA-256 `5095f532d513d024dd8547bda3802aefc4fd56e6805d436a6650cb4caec28f67`. [Actual mGBA captures](proof/v0.59). Existing supplied mixed audio preserved. **Next:** lower spike island and next moving board, later descent and original upper alternate route, remaining animation/collision, audio triggers and results. Full game WIP, physical GBA untested; no claim of original engine source.

## v0.58 — Mountain Tops suspended moving board (work in progress)

- Actual supplied F9770–9900 moving suspended wooden deck, source pulley/rope colors and clean deck silhouette; continuous sloped cable and two independently scrolling source pinnacles. The next far cliff is visible using clean F9970 source arch/deck registration (+14,+45 from F9890, NCC .998 on the rock), with the next reachable floor and guard still pending. No new external music or recording playback. Some hidden pixels and reversal behavior are fitted, not claimed as original engine logic.
- Native moving-platform support uses a single board pose for rendering, downward swept collision and rider carry. Real controller jump from the fixed board, actual land, two no-input direction reversals with constant local offset, reverse jump back to the fixed board, and a deliberate mistimed jump that falls rather than jumps onto thin rope. Source heart x1694/y316 restores one HP; two exterior gems x1751/y389 and x1824/y414 are independently earned. Eleven implemented gems. Correct complete source-style glyphs for ten and eleven replace the previously untested zero-digit path; actual life-tally zero and Game Over 11 tested.
- Ordinary cold save while riding resumes at the last static safe board, preserving earned heart/gems; previous slots and levels unchanged. Actual loss/Continue (labeled reconstruction fallback) restores checkpoint snapshot from 11 to 9, makes the exterior heart and two gems available again and restores the later bird. Interrupted cold pending death matches live rollback byte-for-byte, single debit.
- Native ROM 29,885,736 unpadded / 3,668,696 bytes headroom, SHA-256 `2f315a48394bdd7f419f17ad75750acde8f0e951e34eb939e7ec79a6f363fdff`. [Actual mGBA captures](proof/v0.58). Existing supplied mixed audio preserved. **Next:** source destination board, right arch/guard, third exterior gem and downward island route, earlier alternate bridge, further animation, collision, sound triggers and Level 3 actual results. Full game remains WIP; physical GBA untested.

## v0.57 — Mountain Tops exterior checkpoint and red nest (work in progress)

- Expanded the actual upper cave into the original eighth dangling ladder and outdoor suspension bridge (F9500–F9770). Genuine jump+Up, no automatic ground snap, deliberate no-Up jump, free release and foothold contact, two-way source path, independent exterior parallax, cleaned source sky/pillars and source-based mast/cable. Source-registered artwork plus fitted occluded edges; original hidden structures and physics remain unverified. The next moving suspended board is not implemented yet.
- Source checkpoint is the sparkling bridge zone around F9554–9557, not the nearby small skull marker. Source F9560 deliberate white flash and white Sia statue are separately rendered; activating commits the actual earned item/enemy snapshot, distinct from the ordinary saved platform. Exact previously supplied source checkpoint cue triggers once, not again on cold reopen or backtracking. The later recorded retry at F10671 returns beside the figure; first gem after checkpoint shows 5 at F9845 and again 5 at F11095 after the same gem reappears. This proves checkpoint rollback rather than whole-level reset or preserving all post-checkpoint pickups. Native checkpoint rollbacks retain the player's own earned state, not the recording's fixed count.
- New original red nest creature uses existing recovered original wing, attack and falling-defeat cels, independent body/blade damage, three fitted hits, defeat persistence, and an actual source-style retry. After the checkpoint, a fall or lethal hit debits one life and restores the snapshot. Normal cold save on a different platform preserves that platform. Actual pending cold interruption matches live retry without double debit. Game Over/Continue is a labeled reconstruction fallback (not observed in footage), restores the checkpoint and respawns the later enemy. Nine implemented gems remain playable. Multi-digit play and Game Over share the same count helper; tenth gem not yet implemented.
- Native ROM 29,878,328 unpadded / 3,676,104 bytes headroom, SHA-256 `8c27379fb8fb88d9584949b2ceebb38f81290400f5fba4e5e86206a829d8ea2c`. [Actual mGBA proof](proof/v0.57). Existing supplied mixed audio preserved; not a claim of clean stems, exact source engine or physical hardware testing. **Next:** actual moving rope platform, source heart and first two exterior gems, then further Level 3 source routes, alternate upper bridge, animation/collision, audio and results. Whole game remains WIP.

## v0.56 — Mountain Tops upper cave, hanging ladders and ninth gem (work in progress)

- Actual supplied F9090–9500 upper cave rock, two ladders, eastern deck, source companion movement, and upper cliff arch from direct near-landmark registration. Sixth ladder is genuinely hanging: Up on ground, jump without Up and lateral miss do not snap to it; actual aligned jump catches its observed bottom at y720 and can climb to y658 or release into a free drop to the lower deck. Mid-ladder cold resume restores the prior earned platform. Further real ledge hang/pull-up and seventh ladder y582→476 both ways, authentic fitted source feet and source-based bounded camera. Recovered actual upper distant pillar via source F2010→F9260 match (+97,-62, NCC 0.961), preserving a single continuous far atlas; earlier plain slab/sky seam removed. Some occluded wall/edge pixels remain fitted.
- Four independent source enemies: green guard raised/ready/tumble/fallen F9110–9150, two upper archers with their own arrows and actual F9480/F9490 tumble/fallen, dark mace guard F9260/F9270 wind-up and F9400 fallen animation, clean repeated source poses where appropriate. Source platform-separated body/weapon hits avoid a false hit through the ledge, the mace patrols while Sia hangs, interrupted archer wind-up cannot fire, swing facing stays stable. Actual native two-hit green guard, two independent two-hit archers and three-hit mace defeat, real ranged and mace weapon lethal contacts and source-style collapse/life debit, all four defeated bits durable.
- Actual ninth source gem at x1230/y580, collected by a real airborne route, nine implemented gems and two skulls. Upper blue orb x1460/y537 is independent of the earlier lower orb and collected through a real return jump; native energy HUD and consumed flag persist. Source spell use remains WIP. Generic multi-digit HUD is prepared but not claimed tested at ten until legitimate source tenth pickup. Actual source earned upper deck cold-reopens with nine gems, both blue flags, four defeated upper actors, prior slots/cleared levels unchanged.
- Native ROM 28,910,860 unpadded / 4,643,572 bytes headroom. SHA256 `770717dd8f7d7a0e3d7604e31187cb1e280dead6b3db0465aa8498a9ce3defa8`. [Actual mGBA captures](proof/v0.56). Existing supplied mixed audio preserved; exact engine, occluded source art, full source spell and all sound triggers, physical hardware remain unverified.
- **Next:** upper bridge, dangling eighth ladder and further exterior path (source F9500 onward), original alternate bridge and remaining source locations/animation/collision/audio/results. Level 3 and the full game are still work in progress.

## v0.55 — Mountain Tops cave crossing, lower archer, nest and fifth ladder (work in progress)

- Real 74-pixel unsupported rope gap and opposite source board, native forward/backward jumping. Registered cave cliff and deck from supplied F8940–9090 (five-frame direct near landmarks), actual sloped surfaces, fifth ladder up/down with source-derived climb phases, independent companion flight. The observed lower archer rim is complemented by the matching-type repeated source rock artwork (occluded underside fitted); a real deliberate short jump lands on the lower perch. Source-style hang and pull-up onto the higher board, cold interruption restores the earned perch. Further unobserved wall portions are fitted from actual source rim/cavity colors.
- Lower archer enters real body and blade collision, separate two-hit source-style tumble/fallen poses and independent durable defeat. Cave bird uses actual raised/restless nest cels, source red flyer wing/defeat frames, three fitted hits, actual contact damage and durable falling defeat. Native alternate route leaves it alive while climbing. New grounded lethal cave contact uses previous source death/collapse/life/retry sequence rather than immediate refill; verified single debit and source-style stage restart.
- Two actual green gems in the western cave wall (F9060/F9070), both collected during a true airborne route; **eight implemented gems** and two skulls, both new defeated bits and prior saves persist. Actual normal-input mGBA route crosses the gap in both directions, takes damage, earns archer and bird defeat, climbs ladder both ways, grabs/pulls, collects both gems, retries, saves and reloads at the upper deck. Foreground before x1135 and prior far palette indices remain byte-identical.
- Native ROM 28,726,576 unpadded / 4,827,856 bytes headroom. SHA256 `64d7666979b9ca8a5038ed083b594b33643fb672b831ccadd3bbbeaf1585078f`. [Actual mGBA captures](proof/v0.55). Existing supplied mixed audio remains; original internal physics, hidden art, all sound triggers and physical hardware unverified.
- **Next:** uppermost ledge and dangling ladder visible in F9060–9100, enemies, remaining source route, alternative earlier bridge, collision/animation/scroll/audio review. Supplied Level 3 ending shows 02:12, 18 gems, 15 skull points, 10 HP points, 25 energy points, rating 68 (observed playthrough result, not a proven maximum). Full Level 3 and game remain WIP.

## v0.54 — Mountain Tops source death, diagonal projectile and continuous parallax (work in progress)

- Actual supplied F2020–2028 diagonal arrow cutout plus independently timed lower archer: leading pixel uses the same native render and collision anchor, with a swept tip test. Timed ordinary jump allows an actual opaque shaft/feather pixel near-miss without damage; separate tip contacts wound Sia from range. Two source archer bow poses and observed lower rock rim are visible as camera descends; its full lower route and defeat are still pending.
- Ten source-derived impact, recoil, kneel, collapse and prone poses (F2030–2062, including intentional blinking) replace instant teleport for the observed grounded lethal diagonal shot. Original-style empty HP, source life face and count, ~200 native frames before the actual loading screen, then repeated opening dialogue. One durable life debit, no double-debit on interrupted cold restart. Actual source six-to-zero stage gem reset; initial enemy/item state is fitted using shared fresh-stage initialization. Prior cleared levels, other slots and ordinary void-fall persistence are retained. The final-life Game Over and interactive retry UI are fitted, not directly shown in source.
- One continuous spatially registered far atlas replaces abrupt camera-driven atlas swaps. Preserves opening source colors, blends observed source sky/fog and eliminates the old x260 boundary pop; native forward and reverse comparison shows 98.53%/98.69% of 4,815/4,959 exposed background pixels identical after compensating expected parallax. No invented drift. Some obscured scenery remains fitted.
- Native ROM 28,237,608 unpadded / 5,316,824 bytes headroom. SHA256 `69263ae9409b1bce3f8623343982297311290056fb4341b737215f78e42e4ede`. [Actual mGBA captures](proof/v0.54). Full level/game, exact original physics, sound triggers, some source animations and physical hardware remain unverified. Supplied mixed audio retained.
- **Next:** cross the real wide rope gap to the cave and native lower archer/platform route, then nest, ladder, seven/eighth gems, alternate earlier upper bridge route and further collision/animation/scroll/audio review. Level 3 remains at six implemented gems.

## v0.53 — Mountain Tops right slope, mace, second archer and collision/scrolling polish (work in progress)

- Source right cliff peak and slope, continuous suspended board and second sign/short board now playable with measured terrain contact and two-way seam transitions. The next wide rope gap is a true unsupported fall, not a hidden solid bridge. Six gems and two skulls retained; no speculative pickups added.
- Source mace runner/ready/raised, hit stars, airborne knockdown and fallen cels (F1870/F1930, F8860/F8890). Independent second archer source aim/release/crouch/knockdown/fallen cels and its own arrow. Actual fitted source-shaped blade, active mace weapon, player body, enemy body and arrow-leading-tip collision rectangles. Proven nonlethal mace contact, actual ranged arrow wound, airborne dodge, archer overhead clearance versus body contact, three mace and two archer strikes, separate durable defeat bits and both arrow streams live simultaneously in alternate route.
- Smooth two-pixel native horizontal scrolling with separate far parallax and aligned DMA16 renderer; both phases tested without timing/OBJ failures. Actual source three-phase companion wing animation during long-board jump; static source cloud/rope kept static (no fabricated sway). Source art and occluded pixels remain fitted where not observed.
- Native ROM 28,492,028 unpadded / 5,062,404 bytes headroom. SHA256 `ed45e38f19fd615018869a193dd129700a04f8fe55d53e0a05aabccca5b8ed33`. [Actual mGBA captures](proof/v0.53). Source-only mixed audio retained; physical hardware, exact original physics and some original animations remain unverified.
- **Next:** lower archer and diagonal arrow, observed empty heart/fall/prone/life tally/loading/restart, jump to next cave. Further source animation, collision, scrolling and audio audits throughout prior routes and the remainder of Level 3. Full game WIP.

## v0.52 — Mountain Tops exterior heart, suspended bridge and archer (work in progress)

- Optional source heart above the arch now collectible during a real jump; heals +1 HP with the consumed bit and HP committed atomically. Immediate midair cold reset preserves the heal and returns Sia to the last safe arch; independent ordinary descent bypasses it.
- Re-registered source sign ledge and three distinct suspended wooden boards from actual near landmarks (F1680→1710 +97px, −5px, not the misleading far-layer vote). Actual unsupported rope gaps cost one life, and normal airborne overlap collects gems 5 and 6. Source far clouds, cliff and distant pillar independently drawn, with occluded regions fitted; source recording chrome excluded.
- Recovered source archer draw/loose/crouch and fallen cels; an independent moving arrow can be dodged or actually wound Sia from range, and two sword hits cause persistent defeat. Native test from earned v0.51 save proves six gems, two skulls, heart, cold journal and prior slots.
- Native ROM 27,807,196 unpadded / 5,747,236 bytes headroom. SHA256 `bfb2f9583200babe072295a135c60cde9a6623fc4242a8da1d262decdb1c391f`. [Actual mGBA captures](proof/v0.52). Source-only mixed audio retained; attack timing, exact source collision/occluded pixels and physical hardware unverified.
- **Next:** right cliff slope, dark mace guard, next bridge and later gems, spell use and source audio timing. Level 3 and the full game are still WIP.

## v0.51 — Mountain Tops rock arch, fourth gem and second skull (work in progress)

- Actual source third-lip descent and floating fourth gem: collected by ordinary airborne overlap, not on landing. A deliberate high jump bypasses the gem yet lands on the source arch. Expanded source near atlas and independently registered exterior mountain/sky, with source HUD/recording overlays excluded. Some permanently occluded rock and far pixels remain fitted.
- Actual lower rock slope, spikes and fourth ladder, ordinary climb in both directions, grounded foot positions and valid camera bounds during descent. Genuine native mGBA cold resume on arch with four gems and prior save bytes preserved; a separate real unsupported right-edge gap still costs exactly one life.
- Dark armed source guard: recovered running, ready, intentional flash and fallen cels, native movement, actual HP damage/recoil and two-hit defeat. Second skull creature, separate persistent flag and actual Skull 2 HUD; visible digit pixels survive cold reset and repeat strike does not duplicate it.
- Native ROM 27,129,436 unpadded / 6,424,996 bytes headroom. SHA256 `f90fbbb34892cbbb1374b3dce5c022257fc7ff9ae955dfb1131a6004a9e938d7`. [Actual mGBA captures](proof/v0.51). Existing source-only audio preserved; exact original sound triggers, original physics/frame internals and physical hardware unverified.
- **Next:** optional exterior heart, lower ledge and suspended plank bridge, next source gems and archer; continue later source route. Level 3 and the full game are still WIP.

## v0.50 — Mountain Tops third ladder and floating islands (work in progress)

- Recovered the actual third ladder, two detached floating rocks, the visible third rock lip and lower sloped spike floor from repeated, registered source frames. Native Down releases Sia into airborne motion at the last rung, with ordinary jump/up reverse catch and exact fitted terrain support on all four new platforms. No fake grounded snap or forced life loss while climbing.
- Recovered two observed green armored guard cels with native contact damage, sword hits, intentional damage flash and defeat persistence. The source blue energy orb is collectible, with the original-style energy HUD and durable pickup flag. The original fallen cel is occluded; defeat presentation and Mountain Tops spell-use mechanics remain to refine.
- Genuine earned v0.49 three-gem floor save: cold reset mid-rung and midair restores last safe floor, cold island reload, reverse climb, three floating rocks, guard HP damage and one-life retry, orb and saved defeat, reverse floor jump, genuine missed right gap with exactly one life debit. Previous slots and frozen Bayou bytes remain retained. Source exact internal physics and masked pixels are fitted, not original code.
- Native ROM 26,491,524 unpadded / 7,062,908 bytes headroom. SHA256 `0a325db9d0aa713f809317ad4105b9698c8507bdf4fc2080c1791f03c4a34a75`. [Actual mGBA captures](proof/v0.50); physical hardware untested.
- **Next:** fourth gem, rock arch and fourth ladder, lower dark guard and second skull. The source route beyond this point, spell use and audio trigger refinement are still work in progress.

## v0.49 — Mountain Tops lower cliff and third gem (work in progress)

- Four additional source-supported playable platforms: lower right shelf, guard island, left ledge and lower ladder/spike floor. Real ordinary-input descent, jumps and reverse guard/left ledge traversal; recovered source guard idle/windup/fallen cels, native combat, actual skull and source dissolution, second/third gem pickups and native HUD. Second nest visible with the same recovered source species art.
- Source-only clean near/far bank reconstructed from later repeated unobscured footage and precise overlapping rock landmarks. A recurrent source dark symbol restored as a separate graphic; original function unknown. Source recorder and moving actor remnants excluded; obscured cliff and sky portions fitted from adjacent source pixels.
- The previous opening-only void threshold is replaced by a genuine unsupported drop cap; ordinary input successfully lands below the old cap and cold-resumes there. Guard contact, two sword hits, skull collection, three gems, spike HP depletion with one life debit, true right gap life debit, independent previous saves and frozen result state tested. Existing GBA camera bounds, row pitches, sparse offsets and palette invariants audited. The lower ladder is visible but not playable yet.
- Native ROM 26,338,164 unpadded / 7,216,268 bytes cartridge headroom. SHA256 `382daff362bd9e5cd71a8b626379130a0f50fa8a7c47ef66da5981594dae3d87`. Real [mGBA proof](proof/v0.49). Physical hardware untested; exact internal combat/physics and isolated original soundtrack are unconfirmed.

## v0.48 — Mountain Tops airborne encounter and map zoom (work in progress)

- Real six-phase zoom from supplied footage F172–182, with native confirm/fade/loading. Recorder title bar and corner overlay removed from every phase using registered clean map pixels; original visible map retained. All six phases and native map audio verified.
- First large red flyer on the lower cliff: recovered original visible cels from later unobscured replays of the same creature, with native diving/return movement, two fitted hits, actual contact damage and hurt flash/recoil, two falling defeat phases and durable defeated flag. Actual normal-input mGBA proof, cold save/reopen, prior slots intact. Existing nest, first gem and both ladders retained.
- Source-separated near cliff and far cloud/pillar refinements remove static combat-star remnants. Next lower shelf, armed guard and second/third gems remain pending while their source camera registration is refined. No new gameplay area outside the recorded footage.
- Native ROM 25,965,352 unpadded bytes, 7,589,080 bytes cartridge headroom. SHA256 `cd53b7884e8c35df098d593be7d3c33e2f0ba1930c868496e6fe1882d7916489`. [Actual mGBA captures](proof/v0.48). Physical hardware untested. Exact original mechanics and isolated soundtrack remain unconfirmed.

## v0.47 — Mountain Tops opening, actual native campaign transition (work in progress)

- Complete user-provided Level 3 source indexed; reconstructed first approximately 24 seconds of the actual route, not a standalone video player. From the genuine earned Bayou result, A/Start now proceeds to the Island and Mountain Tops selectors; B returns to prior selection/files. Real source loading screen, four captured source dialogue pages and first playable ledge.
- Independent source-registered near cliff and far mountain, source player and companion cels, actual first ladder, second ladder, lower bank and **first gem**, normal jump/sword, source nest bird poses and two-hit fitted combat, hurt/recoil, source collapse pose, persistent corpse removal. Reverse both ladders, take damage, real cliff falls with one-life debit, native Game Over/Continue and cold restart with earned state. The remaining Mountain Tops route is not yet implemented.
- New independent v1 Level 3 two-bank CRC journal per slot linked to the frozen Bayou result and Level 1 sequence; existing bytes below 0xA00 and other slots untouched. Genuine 24-gem Bayou save, level selection, first gem, cold reopen, reverse and alternate route lifecycle tested with ordinary controller input, no gameplay RAM edits. Expanded old Level 1/2 tests retained, results B now returns to files while A proceeds.
- Source-only exact supplied map and mixed opening excerpts (0–1.5s, 1.5–6.2s, 9.8–13.8s), provisionally repeated 4s gameplay excerpt, earlier supplied event sounds; actual native map/game PCM callback active. Not isolated original soundtrack or exact unknown trigger timing. Recorder strip/corner excluded; permanently occluded texture/physics fitted from adjacent source pixels. The recorded map zoom sequence and later Level 3 content remain pending.
- ROM 25,444,536 unpadded / 8,109,896 bytes free, SHA-256 `320cbc03747c6006b355f624803c40b8e825c5adcdae12cc18986bc030e00538`. Actual native mGBA proof in [proof/v0.47](proof/v0.47), physical hardware untested.

## v0.46 — lossless cartridge headroom for Mountain Tops (work in progress)

- User supplied the complete 7:15 World 1 Level 3 walkthrough split into three parts. All per-part hashes and the reconstructed 41,732,263-byte video hash verified; all 13,053 source frames indexed. Reference remains private. [Level 3 roadmap](LEVEL-3-ROADMAP.md).
- Exact Level 1 sky: 156 original 240×224 pages all share horizontal 2-pixel shifts; repacked into two word-aligned 548×224 panoramas, preserving every pixel of every phase. 8,386,560 bytes reduced to 245,504 bytes. Native row DMA uses same source palette and coordinates.
- Independent asset sections and linker GC remove obsolete unreferenced data while preserving the explicit aligned SRAM_V113 save marker. Preserved original intro/audio with frozen decoded RGB555/active PCM digests and complete native frame/PCM regressions.
- Unpadded ROM **24,628,660 bytes**, cartridge headroom **8,925,772 bytes** (previous 366,868). SHA256 `66444d62ae9eeb50e9c601a4a6b1be5357155994f2218e878d3f894ee1babbde`. Full expanded native mGBA suite passed; selected Level 1 bridge/crawl/checkpoint and Level 2 map/results captures were byte-for-byte identical to v0.45. No physical hardware test.
- Level 3 is **not yet playable**; next implement the source map transition from genuine earned Bayou result, source dialogues, ledge/ladder route and first gem. Level 1 and Level 2 remain playable. Actual native GBA proof is in [proof/v0.46](proof/v0.46).

## v0.45: source-supported World 1 Level 2 complete — game WIP

The entire provided 2:16 Bayou clip is now represented by playable native GBA gameplay, from the Island/Bayou selection and loading/dialogue to victory and the actual results layout. This is a recreation from supplied footage; obscured pixels, exact original physics, damage and scoring rules, unseen stages and isolated audio stems are not recovered source code.

- Actual source scenes F65/F180 world and Bayou, F3630–3980 final ledges/forest, F4010 results; source-obscured map headers fitted from neighboring art, not recorder remnants. A/Start confirms the available destination and B returns; other stages are not fabricated.
- Five final native platforms, source hanging/pull-up cels, optional upper 25th gem, high/lower independent green enemies, separate final rock thrower, source victory fist, dynamic native results. The source recorded 24 gems / 20 skull points / 20 health / 25 energy / 89 rating; fitting the visible accounting, actual 23/24/25-gem routes score 88/89/90. Optional gem is visible but skipped in original recording.
- Fresh Level2 chain from a genuine earned Level1 clear, through 15 linked ordinary controller tests with cold earned saves (not RAM-edited gameplay), achieved 24 gems, 4 skulls, 20 HP points, 25 energy and rating 89, actual cumulative 6,731 active native frames / 01:52. 6,029 audited grounded contacts across reported linked tests; maximum draw 3,253 Timer1 counts, maximum gap 4,843; no reported OBJ/VBlank/late-plan failure. Alternate 23 and 25 clears also run, cold results frozen and all previous save bytes/other slots retained.
- Source matching map and results audio exact excerpts from the supplied video, 0–2.833333s and 2.833333–6.833333s / 132.833333–136.533333s; mono signed 8-bit 16,384 Hz. Actual native map and results audio output verified. Existing supplied source-level mix and sourced event samples are used; individual stems and exact original trigger/loop timing remain unconfirmed. No external soundtrack.
- v6 CRC two-bank journal: native timer and clear atomic, previous v2–v5 untouched, legacy clock marked partial. Actual cold result and fault-injected disposable save tests confirm recovery of previous valid bank and old v5 fallback; slots 2/3 preserved. Native source statue retry, late HP0 death, fall, Game Over/Continue, cold reload, Level1 21- and 22-gem clears and three simultaneous slots passed.
- Native ROM 33,187,564 unpadded / 366,868 bytes free in 32 MiB. SHA-256 `4a48a2670d63612a3aebd38e95fc82983e3f06e9f40c2bbd99c401f75dcd73c4`. mGBA tested; physical hardware not tested. See [actual native screenshots](proof/v0.45) and `qa/v45-chain`.
- **Next:** request World 1 Level 3 footage including map transition, dialogue and full ending. First optimize cartridge asset layout and source banks; no made-up stages or claim of 1:1 original engine. Full game remains work in progress.

## v0.44 historical milestone: all 24 recorded-route gems and last lily chain
- Level 1 source-supported route retained. Level 2 **24 recorded-route gems collected**, through the source fifth lily and next upper board. Genuine source lily and wooden raft collisions, actual gem21–24 pickup positions, second world heart restoring +1 HP, forward and reverse jumps, cold save. The footage's HUD reaches 24 yet retains a separate visible green gem on the high ledge; this is a preview until the upper route is playable, not proof of total possible gems or a required clear gate. The source final encounters and actual Level2 results are still unfinished.
- Native mGBA actual ordinary controller input from the genuine 20-gem HP1 hut fixture: all six source platforms, source heart HP1→2, actual 24 HUD, fifth lily, reverse traversal to the raft; cold save both at final lily and returned raft. Separate real off-edge water fall debits one life and cold retry retains 24 gems, both hearts, fourth skull, energy and prior defeats; all prior slots preserved. 224 grounded contacts, 162 X camera phases, maximum draw 3217 timer ticks and no reported OBJ/VBlank/plan-late failures. Earlier v43 fatal HP0, Game Over/Continue, v42 statue loading retry, other source route segments, both genuine Level1 clears and three files pass.
- Actual source F3420–3640 near/far forest, tree ledges and original hut registered; full source hut pixels from F3690/F3730 fill its previously occluded lower-camera preview. Native 23/24 HUD digits are recovered from actual source F3510/F3590, number position corrected to match footage. Some source-obscured scenery and camera/exact physics remain fitted. Existing audio uses only supplied source recordings, no external soundtrack.
- Consolidated three recent identical near/far native renderer routines to free IWRAM; linker explicitly reserves stack margin. Scoped standard fast ROM WS0 timing during Bayou with previous waitstate restored when returning, and exact palette-phase alignment bank. Test actual v42/v43 screenshots pixel-identical outside the deliberately corrected HUD position. The prototype ground cache was removed: no extra compressed frames in final ROM. [Actual native mGBA proof](proof/v0.44). Physical hardware untested.
- ROM 32,449,992 unpadded bytes, 1,104,440 bytes cartridge headroom. SHA-256 `3b4b06c68face789a8904cb3b2d403d092adf52cee3e538482adaf51880c005b`.
- Next: source ledge grab/pull-up and two upper/lower green enemies, final ground stone thrower and defeat/victory, actual source black results with real dynamic counts and persisted play timer, optional upper gem investigation, final collision, graphics/animation, lifecycle and audio audit. Level3 only after completed Level2.

## v0.43 historical milestone: source plank, fourth skull, second energy orb and hut bank
- Level 1 source-supported route retained. Level 2 **20/24 gems**: actual next wooden plank/rail, source fourth skull and skull-4 portrait, second blue energy orb and full gauge, independently active source ground stone thrower and whip guard, raised hut and two grassy banks, source-like forward and reverse gap traversal. The next lily/gem are visual preview only; not yet playable.
- The source shows a life portrait 3 at 20 gems after the earlier life-2 death. A one-time extra life below cap 3 is a fitted interpretation of that source evidence (not recovered original engine code). Real native test incurred fatal HP depletion from 3 lives to 2, then earned 20 gems and restored the third life. The second energy orb visibly refills the gauge; the refill is persisted, and existing charged-magic behavior remains fitted rather than original code.
- Actual ordinary-input mGBA tests hit from source-style independent stone projectiles, flash/recoil/empty heart, lethal HP0 and life debit, pending death cold retry, two missed jumps, real interactive Game Over, Quit/cold Game Over, Continue/cold restart with 19 earned gems and skull/orb preserved; genuine skull/blue/ogre/whip and all 20 gems cold save and reverse gap. 489 grounded contacts / 94 camera phases / max draw 2429 timer ticks; no reported OBJ/VBlank/plan-late failures. Older genuine 21-gem and alternate 22-gem Level1 finishes, three slots, prior Level2 route, damage, retries and migration passed. Source actual second-boat loading retry stays intact.
- Source F3180–3420 registered terrain, board rail, foreground hut and independently moving far forest. Removed visible actor/recording remnants where possible; source-obscured parts, parallax registration seams and exact combat timings remain fitted, not claimed exact. Existing user-supplied audio, no external soundtrack. [Actual native mGBA proof](proof/v0.43). Physical hardware untested.
- ROM 32,026,888 unpadded bytes, 1,527,544 bytes cartridge headroom. SHA-256 `b447948bd901b652af738f4242958d9d0f89fe4b745a18aafc10eb3476558826`.
- Next: actual lily crossings and gems 21–24, world heart, raised board/green guard encounters, final source stone thrower and actual results; polish visible terrain, contact, lifecycle, source audio cues and full route QA. Level 3 footage only once Level2 source-supported route is complete.

## v0.42 historical milestone: source moving raft, lily and statue retry
- Level 1 source-supported route retained. Level 2 **18/24 gems**: genuine 17th/18th pickups, independently drifting wooden raft, source world heart (one HP unit), second green lily, native forward and reverse traversal. The next gem and blue orb are visible only; the remainder is not yet playable.
- The supplied video shows the second-boat missed jump, original portrait ×2, a real “Please wait” screen and statue respawn (F2290–2460). Native GBA implements that source-shown sequence; the life debit and destination are journaled atomically. Live retry and an actual power reset during loading return just left of the statue with byte-identical SRAM and exactly one life debited. Original footage rolls back later pickups/encounters; this reconstruction intentionally retains earned progress and defeated enemies for replayability. Unrelated earlier falls keep their fitted safe retry; there is no invented loading screen for them.
- Original source F2350 portrait matte excludes recorder text and scenery; ×2 is recovered, other lives still use fitted labels. Two fully visible lily cels from F3130/F3135 replace the partly obscured old frames on this new route. Independent near/far source camera atlas with actual tree, fog and scenery. Some occluded forest/fog pixels and exact original engine mechanics remain fitted. No new or externally sourced music; existing user-supplied audio remains mixed, not individual clean stems.
- Native mGBA actual ordinary controller input: 818 grounded contacts, 66 horizontal camera phases, maximum draw 2951 timer ticks, no reported OBJ allocation/VBlank/plan-late failures. Cold saved 18-gem lily and moving raft routes both verified. [Native mGBA proof](proof/v0.42). Physical hardware untested.
- ROM 31,774,380 unpadded bytes, 1,780,052 bytes cartridge headroom. SHA-256 `a8c1b129034a1d985ddd7c65980385cdb5d28dbac6510d725b43b9ccb088cc83`.
- Next: source walkway/skull and blue energy pickup, gems 19–24 and Level 2 results; continue collision, animation, source scenery seams and audio-trigger refinement, then full end-to-end/three-file QA. Level 3 footage only after source-supported Level 2 is complete.

## v0.41 historical milestone: foggy ground walkway and boats
- Level 1 source-supported route retained. Level 2 **16/24 gems**: original foggy wooden walkway, animated ground stone thrower and pink tentacle, source overhead stone thrower, two original boat silhouettes and genuine gems 15–16. Source next gem and heart visible beyond the current route; these are not yet collectible.
- Actual source stone projectile and tentacle contact debit health with source recoil/invulnerability, sword/weak magic hits and persistent defeat state. Source overhead rock independently moves as the player crosses the boat gaps. Native walking, jumping, landing, backtracking and water fall consume a life and preserve earned progress.
- **v5 journal**: separate checksummed two-bank SRAM records per slot, retaining original v2/v3/v4 records. Migrate earlier valid records before active gameplay. New encounter flags and corpse position are independent of gem count; cached verified active bank avoids repeated SRAM reads during active gameplay. Previous valid record survives a damaged newest checksum; original v4 backup can recover if both new banks invalid.
- True source-registered far forest and foggy foreground use an independent compact vertical bank; actual source boat cels from F2172–2224, original source actor cels and native sparse DMA. Permanently obscured source texture and exact combat timings remain fitted, not asserted as original engine code. The actual heart at the next source scene is visible only, rather than inventing a pickup from the fixed health HUD. [Native mGBA proof](proof/v0.41). Physical GBA untested; source audio from the supplied recordings only.
- ROM 31,558,136 unpadded bytes, 1,996,296 bytes cartridge headroom. SHA-256 `794ee97091dbb79044b10e925d74a15c65e84e7b7557ac7a5880461fa58d62d8`.
- Next: further original boats/lilies and visible heart, gems 17–24, encounters and the actual Level 2 results; continue source graphics/battle/health/animation and sound fidelity. Prior 408 horizontal camera pages retained; optimize remaining cartridge space.

## Restore and build
```sh
python3 restore_assets.py
ARM_TOOLCHAIN=/usr/bin sh build.sh
sha256sum lady-sia-2-pilot.gba
```
Requires Python 3 and GNU ARM bare-metal GCC/binutils (verified GCC 14.2, binutils 2.44); adjust ARM_TOOLCHAIN to their executable directory. Base and incremental verified archives include generated runtime assets and QA. Original reference recordings remain private. QA scripts require NumPy, Pillow and an MGBA_LIBRETRO path.

[GitHub Actions validation](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml) rebuilds the current native ROM and runs real mGBA save/gameplay regressions. See [validation details](.github/VALIDATION.md). Historical prototype runs are preserved.

## v0.36 historical milestone: ground stone thrower and drifting raft below ladder
- Level 1 source-supported route complete; true 22- and 21-gem clears retained. Level 2 **8/24 gems**, through approximately 37.1 seconds of the supplied footage: ground stone thrower, more of the bridge, grass bank, fourth lily and moving raft under the first visible ladder.
- Actual source stone thrower and fallen sprite, fitted three-hit combat/feedback, preserved corpse coordinate, actual source damage. The raft carries the player as it drifts, with moving collision and safe respawn; source ladder, upper whip guard and heart visible, not yet climbable.
- Real mGBA native gameplay: genuine eight-gem previous saved checkpoint, three actual sword hits, one-hit damage and cold HP test, continuous grass collision, forward and reverse jumps, ride the drifting raft, fall/life debit and cold retry on same raft while preserving eight gems, energy, earlier enemies, new corpse and other save files. 662 grounded contact checks and 125 observed camera phases; no reported VBlank, plan-late or OBJ allocation errors. v0.35 eight-gem Game Over/Continue, v0.34 seven-gem route, alternate Level1 clear/legacy migration and three-slot tests passed.
- Separate camera dictionary region retains all earlier 305 pages and original palette byte-for-byte; 103 new registered source phases. Some source occluded pixels and exact internal mechanics remain inferred; source music is the user-supplied mixed excerpt, not clean soundtrack stems. No private original recordings in GitHub. [Actual mGBA screenshots](proof/v0.36).
- ROM 29,919,516 unpadded bytes, 3,634,916 bytes cartridge headroom. SHA-256 `ba56121e8ffe3622819dbb8e8cd93fac5a602d04236f748b11742b92ec223947`. Physical hardware untested.
- Next: actual ladder ascent with bounded source vertical camera, upper whip guard and heart pickup, then remaining source routes, map, magic/audio/results and Level1 lifecycle consistency.

## v0.35 historical milestone: eighth gem, bridge enemies and energy
- Level 1 source-supported route complete; true 22- and 21-gem clears retained. Level 2 **8/24 gems**, through the next wooden bridge (approximately 30.8 seconds of the supplied footage).
- New source-registered wood, foliage, rope, mist and independently animated flying enemy and two patrol guards. Source-grounded stone thrower projectile. Actual blue source pickup and bright energy gauge, stored after collection; exact spell behavior/amount and individual audio stems still pending.
- Real mGBA gameplay using ordinary controller input: deliberately missed the eighth gem, crossed the bridge, returned and collected it once; actual HUD and cold Game Over show eight. Two guards and winged enemy defeated, blue orb collected, HP1 fatal projectile plus two falls, Game Over/Continue and cold restart preserve all progress and the original Level 1/other slot bytes. 381 grounded contacts, no reported VBlank, plan-late or OBJ allocation errors. v0.34 route, damage, direction, lifecycle, alternate Level1 clear/legacy migration and 3-file tests again pass.
- 305 independent camera pages, first 235 byte-identical to v0.34, palette unchanged. New source lily-edge matte and source mist refinement. Some hidden pixels and source internal mechanics remain inferred; source music is the user-supplied mixed excerpt, not clean soundtrack stems. No private original recordings in GitHub. [Actual mGBA screenshots](proof/v0.35).
- ROM 29,035,884 unpadded bytes, 4,518,548 bytes cartridge headroom. SHA-256 `f1c5226ab8cce4746a885f642f7380ac994c7292e3ff7eb5cc9633a04272ca1b`. Physical hardware untested.
- Next: complete bridge/ground thrower, source ladder and upper platforms; map, audio/magic, results and Level1 lifecycle consistency remain work in progress.

## v0.34 historical milestone: grass island and seventh gem
- Level 1 source-supported route complete; true 22- and 21-gem clears retained. Level 2 is now **7/24 gems**, through the next lily (about 27.5 seconds of the supplied footage).
- Source-registered grass island, foreground trunks/roots, actual ground guard seven source cels plus mirrored orientations, two sword hits and visible collapse, second stone thrower and actual next-lily animation. Guard damage uses the previous source-correct heart and recoil logic. The corpse stays at its defeated coordinate after cold restart.
- Real mGBA gameplay using ordinary controller input: genuine previous 5-gem saved raft, two further pickups, guard wound (HP3→1), defeat, forward/reverse jumps, third-lily save, cold reopen, water fall and one-life retry preserving seven gems. 382 grounded contact checks on this route, 759 on prior route; no reported VBlank, plan-late or OBJ allocation errors. Previous Game Over/Continue and direction/near miss verified again, alternate Level1 clear/legacy save retained.
- Source is incomplete and some obscured background pixels and exact internal combat timing remain inferred. Source music remains the user-supplied mixed excerpt, not clean soundtrack stems. No private original recordings in GitHub. [Actual mGBA screenshots](proof/v0.34).
- ROM 28,432,632 unpadded bytes, 5,121,800 bytes cartridge headroom. SHA-256 `fe5fa767b85664976c24b4db7ddf2cd6100db8041e671bd866de0e4fcce5f85b`; 235 independent camera pages, first 156 byte-identical to v0.33. Physical hardware untested.
- Next: eighth gem, next wooden rafts, guards, ladder/upper platforms and source energy/companion behavior. Continued map, audio, results and Level 1 lifecycle consistency work in progress.

## v0.33 historical milestone: accurate damage and a complete Level 2 life cycle
- Level 1 source-supported route complete; true 22- and 21-gem clears retained. Level 2 remains **5/24 gems** with the verified lily, raft and stone thrower.
- Corrected the previous static heart indicator: five actual source fill heights and outlines (HP5 through HP1), bright original-color red OBJ palette, empty outline at zero. Damage now uses source Sia recoil cels, source-observed white silhouette flash, brief control lock, knockback away from hazard and invulnerability. The source visible meter appears temporarily, rather than a permanently full heart.
- User-requested completion design where footage does not establish exact behavior: three lives, fall or zero HP costs one life; visible recoil/sink and fade, saved safe-platform respawn with items and defeated enemies intact; zero lives opens an interactive Game Over screen using existing source-styled menus. Continue restores lives/health at saved safe platform; Quit preserves the Game Over state, including cold reopen. Added life label during entry/retry, not represented as a verified original feature.
- Backward-compatible 32-byte CRC two-bank Bayou journal migrates the genuine earlier 28-byte save records, keeps existing slot and parent Level 1 sequence. Persist lifecount, pending death, gameover and fall/death counts; no double debit after hard reset during death.
- mGBA 0.10.5: actual 5-hit test of every source heart depth and invulnerability; fatal stone hit, pending-death reset, two water falls, Game Over, Quit/cold reopen, Continue/cold restart with items/defeats and other slots untouched. Genuine 5-gem v0.32 raft migration and complete 5-gem route, 759 grounded contacts, all 156 phases. Both genuine Level1 clears and three-file reuse regression passed. Same source stone impact tested facing both directions: it pushes left in both, changes HP once and plays the source hit cue once; matched near miss causes no damage. Holding A across Game Over cannot skip the menu. Five-gem raft fall/retry and cold reopen keep five gems. No renderer errors reported in tested routes.
- Native ROM 27,843,188 bytes unpadded / free 5,711,244; SHA-256 `5f8c302af26679b1b185bb4a111280996bb0fd072c285f2b6186f03b3846593f`. [Actual mGBA screenshots](proof/v0.33). Physical cartridge hardware untested.
- Full Level 2 footage is available and being implemented. Next: island entrance, sixth gem, source green ground enemy and ladder, remaining source progression and results, map, audio and effects. Apply consistent lifecycle polish to older Level 1 gameplay before calling reconstruction final; the original footage does not establish its exact death menu.

## v0.32 — second lily and raft (historical)
Five source gems, actual source stone thrower/projectile, 156 camera phases, 726 contact observations, and cold saved raft verified. Pinned prior GitHub commit 5c5be79ee9e26c830c679f83169db5dc0f2d1b9e.

## v0.31 — source bridge milestone (historical)
Far bridge source route, animated whip guard and flying creature, second sword hit, corpse and persistent health. 3/24 gems then; 639 contact checks and 101 camera phases, 27,408,592 bytes unpadded. Pinned prior GitHub commit: a58a3b4afb7d13d1df58b9ad2536c730eacc4f9f.

## v0.30 — lossless scenery storage and native timing verification
- All 66 actual controller-camera phases reproduced byte-for-byte; raw 2,534,400 bytes replaced by exact 8-by-4 block dictionary and 16-bit phase indices (512,896 bytes).
- Cartridge unpadded 27,048,220 bytes, free 6,506,212 bytes; gain of 2,021,244 bytes against v0.29.
- Real mGBA captures: identical digest across 597 gameplay frames including all 66 camera positions, forward/reverse jumps, tentacle and creature, water retry and cold resume.
- Actual renderer worst measured 2,130 Timer1 counts (64 cycles each, 136,320 cycles, about 8.13 ms) including scenery and actor overlays; no reported VBlank/plan-late/allocation errors; native max frame-gap 4,699 counts. Exact original graphics unaltered.
- Level 2 remains 3/24 gems. The next bridge, flying enemy, guard, next lily and gem4 still require source-scenery cleanup and integration. Draft extension is not shipped in the playable build; no abstract/placeholder graphics.
- Both genuine Level 1 clears and three-file reuse regression passed, previous ROM/save compatibility maintained.
- Work in progress, not the original engine. Physical hardware untested.


Independent native reconstruction from the supplied source recording,
not a recovered original ROM. World 1 Level 1 is playable from the title
and complete supplied intro through the final guard, victory and saved
results. At v0.27, no Level 2 footage had yet been supplied; the Level 2 source has since arrived and is being reconstructed. Further footage will be needed for Level 3 onward. Earlier
releases, source checkpoints and saves remain preserved.

## v0.27 — source-supported Level 1 completion
The supplied first video ends with World 1 Level 1 results. The playable
native reconstruction now covers that entire sequence. See
LEVEL-1-FINAL-AUDIT.md for concrete scene/action coverage, final test
results, and the limitations of footage-based reconstruction. At the time of v0.27, Level 2 awaited new footage; the supplied Level 2 recording is now the active reconstruction source.

- The final source audit recovered the lower-altitude original mountain/
  volcano behind the opening bridge and ladder. Eight registered source
  exposures, 3,598 opaque source pixels (609 from alternate views instead
  of previously occluded foreground tree). Six source peak checks within
  0–4 horizontal and 1–2 vertical native pixels. Independent estimated
  parallax placement, no rectangular sky crop.
- Actual opening tree and first bridge tree now sway from 10/7 source
  cels. Original fixed ground/trunk retained; no fake foliage or duplicate
  baked crown. 90-frame fixed-camera emulator capture verifies up to
  749 changed foliage mask pixels.
- Actual source grounded sword draw-back cel from 158.2s, six native
  wind-up refreshes before green slash; gameplay hit window now follows
  wind-up, and airborne/ladder attack duration unchanged. Original repeated
  sword cue isolated from five distinct source exposures with sixth held
  out (0.700 held-out band correlation); actual paired native cue residual
  correlation 0.981810, one request/start. Sound extracted from supplied
  recording coefficients, no synthesized original music or effect.
- Ten native linked fresh-file routes passed: 22 gems, four skulls,
  20 defeats, computed result and cold save; 21-gem/19-defeat alternate
  route also passed. Full 3,226-frame intro, all 3 independent saves,
  options/mute, 20 dialogue pages, source checkpoint cue, source music wrap,
  busy Water and alternate upper guard passed. Final route 1,175 grounded
  contact checks, no reported renderer overrun/late plan/VBlank errors.
- Source-only limits: Air/Fire dialogue commands visible, but their effects
  and exact behavior and companion Carry are unshown. Mixed source audio
  cannot establish the complete clean soundtrack or individual unisolated
  effects. Exact original engine code and hidden pixels remain unavailable.
  Physical hardware untested; all actual validation native mGBA 0.10.5.

## v0.26 — source Water casting animation and actual source cue
- Recovered two missing early source Water cels at 257.0667 and 257.1333
  seconds (94 and 398 opaque original pixels). Fixed original effect anchor;
  retimed source phase ages to 21, 25, 29, 35, 47, 53, 59, 65, 71, 77, 81.
  Spell damage and targeting unchanged; actual offscreen impact remains
  an approximation, not inferred original sprite data.
- Isolated audible descending Water casting cue from the supplied mixed
  recording at 257.005–257.35 s using time-frequency mask along observed
  event peaks, retaining the actual source coefficients and phases. Source
  effect stem not recovered; no synthesized tones or external soundtrack.
  5,652 native 16,384 Hz signed 8-bit PCM samples with edge fade/padding.
- Channel B plays the Water cue once at spell age 18 (matching the visible
  dim-to-effect timing), over independently running supplied music A.
  Paired v25/v26 native captures had identical precue PCM; source-to-native
  cue residual correlation 0.981795. Cue active 22 ticks, one request/start.
  Checkpoint cue, background loop and all earlier audio bytes unchanged.
- Ten native linked fresh-file routes passed: all 22 gems, 4 skulls, 20
  defeats and cold result. Full intro 3,226 source frames, zero late frames;
  three slots, save/reopen, options/mute, 20 dialogue pages (121,752 opaque
  pixels, zero deviations >12), busy Water and alternate upper guard passed.
  Optional-gem variant used a safe Water command from beyond projectile
  reach, bypassed dark boar, 21 gems / 19 defeats and cold results. The
  old aggressive sword script legitimately died at one HP on both v25 and
  v26; no source collision or health cheat used. Native BGM wrap and
  checkpoint foley remained verified.
- Next: final footage-to-gameplay feature and visual QA, prioritizing
  identifiable source details not represented; review remaining actual SFX
  evidence. Unknown effects, unsupplied clean stems, exact original physics
  and physically obscured assets must be documented. Stop at Level 1
  release gate before requesting Level 2 footage.

## v0.25 — source-registered sky and measured animation
- Registered 85 clean source exposures from 355–366 seconds; aligned 86
  further clean source frames elsewhere in Level 1. Replaced the previous
  averaged sky's foreground ghosts with a 312×224 source-observed cloud
  panorama. 55,529 of 69,888 cells contain direct or blended source samples;
  14,359 obscured cells use source-based estimates. The periodic arrangement
  and hidden rows are approximate, not original background data.
- Fit source cloud displacement against camera X and recording time:
  0.506 pixels per camera pixel and 29.886 pixels/second independent drift
  (1.355 pixel RMSE); stationary source interval 29.790 pixels/second.
  Native renderer now uses half camera motion and 30 pixels/second drift,
  with original separate ridge silhouette retained. Measured stationary
  mGBA phase motion 49–50 pixels over 99 native ticks, player/camera fixed.
- Original terrain, sprite/HUD, palette, independent mountain silhouette,
  gameplay collision and sound assets unchanged. The smaller sky period
  saves 5,376,076 unpadded ROM bytes; headroom now 7,934,888 bytes.
- All ten linked native routes, starting from a fresh file with seven gems
  earned via regular controller input, passed to Level 1 results. 22 gems,
  four skull pickups and 20 defeats, cold slot reopening. No reported
  render overruns, late plans or VBlank overflows in these routes.
- Regenerate packed sky using pack_sky_v25.py after base pack and v0.24
  ridge pack; source re-registration scripts in qa/scenery-v25.
- Next: source-observed early Water animation and identifiable Water cue,
  remaining actor/terrain edge review, end-to-end release gate. Original
  music/SFX not recoverable individually from mixed footage must remain
  documented rather than invented. Level 2 footage is not yet requested.

## v0.24 — background and distant mountain polish
- Source-sampled sky now uses a stable, panorama-anchored 4×4 palette dither.
  The original 256-entry palette and all terrain/UI tables are unchanged.
  Local 4×4 average RGB error against the existing source-sampled panorama
  fell from 1.8184 to 0.8299 (54.36%); this measures the quantization pass,
  not overall game fidelity or a recovered original background.
- The 270.5s source mountain/cloud strip now contributes 3,668 opaque
  silhouette pixels of 5,760 total, instead of drawing an opaque rectangle.
  The separate slower ridge layer enters from below the viewport; its
  cropped underside stays outside the camera, with no rectangular bottom seam.
- Retained original character, environment, menu, collision and audio
  assets; no new music or invented scenery. Source camera parallax and
  obscured regions remain approximations.
- All nine linked native routes passed in pinned mGBA 0.10.5, ending with
  22 gems, four skulls, 20 defeated enemies and saved Level 1 results.
  No reported renderer overruns, late plans or VBlank overflows on these
  routes. 1,175 final-route grounded contact checks passed.
- Rebuild: packed data is included. To regenerate background after
  pack_bridge.py, run refine_sky_v24.py before build.sh.
- Next: verify further visible cloud/terrain seams and source-resolved
  character/environment frames, and isolate remaining event sounds only
  where the supplied recording supports them. Additional gameplay after
  the Level 1 results needs the next source video.

## v0.11 verified
- Source floating island chain, 16th/17th/18th gems, upper wooden bridge, companion
  ledge and ladder. Chronological registered source frames 264–310 seconds.
  Actual source terrain masks, accurate proportions and matching color
  references; occluded pixels and original collision code remain inferred.
- Source blue winged energy object: frame registration at 265.5 and 268.0
  proves same world x1997 despite camera movement. It is an animated pickup,
  not a verified projectile. Restored source enemy idle, weapon windup,
  extended weapon, stagger and fallen poses. Source weapon remains attached in
  observed frames; no invented detached projectile. First enemy falls after
  defeat (inferred from source hit and later empty island), upper corpse stays.
- Source air sword swing and ground follow-through, white skull dissolve
  particles, actual pink companion resting pose and three flight frames.
  Original companion tutorial portrait/ellipsis and R+L Attack/Carry text.
  Companion flies and responds to the shoulder command with an inferred
  approach/attack behavior; original carrying physics are not shown/implemented.
- Real near-miss from upper bridge falls naturally to original lower boar
  terrace, then climbs back. The explicit local landing exception preserves
  old checkpoint death behavior in other areas. Three held-out source contact
  samples matched within 0–3 native pixels; source collision remains inferred.
- Retained separate cloud scrolling, added actual source distant mountain/cloud
  strip with independently slower pan. Source conifer trunk matched source
  world coordinates within 2 px x / 1 px y; canopy sway, forward and reverse
  native camera pans verified. Source curling vines, exposed right cliff and
  prior tree animation retained; future environmental cycles remain pending.
- Busy-frame issue found and resolved: wide water/caster, tree, and weapon
  sprites now use independent pixel-exact hardware quadrants, transparent
  borders trimmed and source pivots preserved. Tests exercise full visible
  caster, actual live weapon animation, and blue energy pickup together, with
  real emulator pixel-region checks, actor masks and no allocation failures.
  Source projectile not fabricated as a workaround. Main route and three
  prior regressions plus independent cast stress passed; no tile overflow.
- Genuine v0.10 battery loaded, normal controller route to 18 gems, two skulls,
  source blue energy refill, both weapon enemies defeated, companion active;
  cold save independently reopened. Source intro/loading, previous saves and
  supplied-source gameplay audio remain intact. Missing standalone source
  effects (including companion, water/weapon sound) remain unisolated.
- Native 32 MiB ROM is now near physical capacity because prepacked sky phases
  and intro dominate space. Future stages require asset storage optimization
  without losing source fidelity.

## Controls
Title Start, A confirm, B back, D-pad menu. D-pad moves, A jumps, B sword; after
energy tutorial hold B and aim, release for energy ball. Up/Down climbs, B
attacks on ladder; Down+direction crawls; Up/Left/A pulls up from a ledge,
L+direction tiptoes. Up touching lever operates it. After magic tutorial,
Down, Right, Up, then A+B casts Water. After companion tutorial, R+L commands
the companion's currently implemented approach/attack response. Start pauses,
Save & Quit preserves progress. Air/fire effects and original carry behavior
are still pending.

## Build and verification
Run ./build.sh (ARM7TDMI GCC 14.2 toolchain, ../tooling/gbafix, or override
ARM_TOOLCHAIN). Source, packed art, supplied-audio extracts, native ROM, QA
scripts and genuine tested save included; no re-extraction needed to build.
For source re-extraction use supplied videoplayback.mp4 and prior version
directories, extract_skyway_frames.py, register_skyway.py, register_high.py,
make_skyway_route.py, extract_skyway_assets.py, extract_mountain_strip.py,
pack_obj.py and pack_bridge.py. Test with mGBA; physical GBA hardware not verified.
Next: from approximately 5:10, next tall ladder, source ledges, enemies and
collectibles, then remaining hanging obstacles and level finale. Continue
source-first collision, actor visibility, scenery animation and audio.

## v0.12 update (supersedes prior endpoint)
Native playable route now reaches the first narrow cliff-wall lip in the
supplied Level 1 recording (~5:27.5). Actual previous v0.11 SRAM advances
from 18 to 20 gems. The lower ladder is an optional two-way route:
descend, collect the third skull, leap to the small island (19th green gem,
independently fleeing bird), then return and take the tall upper ladder.
The wide plateau mace enemy is an independent actor with source-style
attack, flash, fallen pose and persistent defeat. The 20th gem is collected
in a genuine jump onto the first left cliff lip. Existing controls, title,
source intro/audio, checkpoint rules and three-slot SRAM preserved.
Alternative route can skip the optional branch and cast Water on the new
upper guard (reused gameplay behavior, inferred from earlier tutorial).

Terrain is registered from supplied footage; opaque actor imprints were
removed from ladders and island, with repeated unoccupied source rungs.
Four independent manual source contact estimates are 0–4 native pixels
after local static-anchor correction (sparse sky registration drift noted in
qa/source-contact-v12.json). Collision is reconstructed, not original code.
No external soundtrack or reconstructed missing music was added. Source
hanging obstacle movement, next wall enemy, other cliff ledges, gems 21–22,
fourth skull, final guard and results are not yet completed.

Build with sh build.sh using ARM GCC 14.2.1 / binutils 2.44; see PREP-v0.12.md
for toolchain and mGBA setup. Source data generated from local reference video
by extract_cliffhigh_frames.py, register_cliffhigh.py,
make_cliffhigh_route.py, extract_cliffhigh_assets.py, pack_bridge.py and
pack_obj.py. All previously generated assets are included so ordinary
rebuild does not need the reference video. The sparse terrain packing and
32 MiB guards remain. Run qa/test_cliffhigh.py and
qa/test_cliffhigh_water.py; genuine previous battery fixture is included.

The skull counter digit alpha masks were refined with manually traced source pixel spans; pale rectangular recording remnants removed while preserving cream digit interiors. Rebuild uses the included packed assets.

## v0.13 update (supersedes prior endpoint)
Playable native route reaches ~5:51 of the supplied Level 1 source, from
the genuine v0.12 checkpoint. The narrow wall ascent uses physical jumps
to the right guard's ledge, higher left ledge and upper plateau; sources
show a separate bright particle and actual guard poses, but shot trajectory
and damage rules are inferred. Gem 21 is collected on the upper jump.
The hanging weights retain four fixed source suspension locations and six
actual source silhouettes, changing relative to each anchor (23 native
pixels of observed bottom travel). Each weight moves independently;
body contact, not cord contact, costs a heart. Timing windows allow forward
and reverse travel without damage. The fourth skull, bridge, fleeing birds
and rising slope are independently interactive. Earlier route and save
slots retained. Five manually estimated source foot contacts are within
2–5 native pixels after local world registration alignment.

The crowded scene initially exposed OBJ allocation and VBlank overruns.
Wide source poses (sacks, guard, Sia action frames) are split pixel-exactly
and independently culled. Sprite culling and allocation now precede the
blanking interval in crowded sections; only dirty tiles and shadow OAM
are uploaded during VBlank. Retain the verified immediate path for dense
earlier scenery. Both actual timed route and deliberate contact/backtrack
test verify movement and save integrity. No copyrighted music was recreated;
the source excerpt and source audio events are unchanged.

Next: remaining boars, slope/tree, 22nd gem, final guard and computed
Level 1 results. The source results field with the skull-like icon and
value 20 is not yet a verified mapping to either skull pickups or defeats.
No full-game claim: this is a native GBA reconstruction from supplied
footage, not the original game's recovered engine.

## v0.14 — supplied World 1 Level 1 completed
The native reconstruction now reaches the reference's actual Level 1
results at approximately 6:06–6:08. Added the last two tan boars, distinct
dark boar (optional enemy), source conifer poses, intermediate ledge,
gem 22, lower exit corridor, skull sign, last floating island, source
helmeted guard and the original fist-raised victory pose. Source gameplay
art, animated objects, audio events and title/intro continue to use
the supplied footage, with inferred collision and attack mechanics.

Results uses the supplied source screen's original black background,
handwritten labels and icon art, with dynamic timing and digits. The
source only establishes the visible example 03:35 / 22 / skull-like 20 /
05 / 05 / rating 52. This reconstruction calculates time from actual
game ticks, gem count, skull points (provisionally 5 per skull pickup),
remaining health and energy, and additive rating. Enemy defeats are
tracked separately. The original game's exact rating formula and the
meaning of the skull-like result field are unconfirmed. Source digits
0,2,3,5 are captured; missing value glyphs are authored to match the
source lettering style. The 2.071-second results audio is the exact
supplied source excerpt converted into native signed PCM, not recreated
music or a new soundtrack.

Actual tests on this exact native build:
- Full original source intro: 3,226 frames, audio synchronized, zero late
  frames, no duplicate loading screen, normal opening gameplay verified.
- A linked New Game-to-results full campaign from clean File 1, using only
  normal native pad input and the actual previous save produced at each
  milestone (normal Save & Quit/cold reopening, no injected game progress).
  The intro was skipped with Start in this quick campaign test; the full
  intro was separately tested above. All nine route tests pass. It earned
  22 gems, 4 distinct skull pickups, 20 defeated enemies, and clear at
  03:14, health 1, energy 3, computed rating 46.
- A genuine v0.13 continuation earned all 22 gems, four skulls, 19 enemy
  defeats (dark boar bypassed like footage), 03:07, health 1, energy 5,
  computed rating 48. A varied path skipped gem 22, computed lower result,
  including cold cleared-slot reload. No fixed source totals.
- Three actual file slots: new Files 2/3 created via menu, File 1 clear
  unchanged, no duplicate clear reward or modifications to other slots
  when reopened. Earlier route and busy renderer tests passed.
- Final native source samples manually compared to reconstructed feet
  (1–6 pixels estimated); exact per-frame gameplay collision checks.
  Source tree anchor within 1px horizontal/2px vertical on 3 actual
  independently animated source frames. Reconstruction remains approximate
  where the video hides details; not claimed to be recovered engine code.

### Play the supplied level
Use the .gba file in a GBA emulator or compatible hardware. Emulator
testing is native mGBA, actual hardware remains untested. The accompanying
matching .srm is a genuine clean campaign cleared File 1. Continue
shows saved results; New Game lets you play again, or leave File 1 and
start File 2. Alternative tested saves are included under distinct names;
copy the one you want beside the ROM using the emulator's expected save
name (often .srm or .sav). A fresh ROM without battery save starts empty.
The source recording ends at Level 1 results. No Level 2 content is invented.

## v0.15 — Level 1 fidelity polish (no new level)
This release preserves the completed v0.14 route and save layout.
- Two final terrace boars now use the actual tan source character, two
  left-facing gait poses at 351.400/351.533 and the fallen pose from 354.400.
  Direction uses the patrol direction rather than flipping each frame.
- Grounded damage uses the two source stagger/recoil poses at 348.600 and
  349.800. The animation uses the existing invulnerability window, not
  new collision rules. Recoil tests exercise a real hanging-sack hit.
- Registered lower-terrace source boots overlap the visible top of the
  rock by about 5–6 native pixels. The render pivot is lowered only on
  surface 49 while grounded. Collision and save coordinates are unchanged.
  The two held-out estimates improve from 6/5 to 1/0 pixels; all five
  sampled anchor estimates now differ by at most two pixels. This is
  source-image alignment, not recovered original physics.
- Final island uses its own observed idle and white contact flash, and a
  grounded fallen-guard composite from the two identically registered
  source frames at 364.600 and 364.900; the player hides part of each
  original frame. The corpse no longer sinks through the island.
- Source victory preparation (open hand at 365.100) then raised fist,
  with a 112-refresh clear sequence measured from 364.4 to 366.27,
  including 42 refreshes recovery and 70 victory refreshes. The earned
  timer is frozen throughout; remaining projectiles cannot hurt Sia
  during victory. Rendered death and victory timing is approximate
  where the video only establishes sampled frames.
- Late enemy defeats now trigger the existing supplied-source contact
  residual, just like earlier enemies. No musical material was invented
  or fetched, and the original supplied intro audio bytes are unchanged.
- Replay tests: normal 22-gem clear, optional 21-gem clear, actual
  cold reopening, both recoil poses, backward sack traversal, crowded
  sprites, and independent save slots. Native mGBA, not physical hardware.
- Remaining refinement: exact enemy attack/landing/turn cycles and
  source-only clean isolated event audio where evidence exists, and other
  source scenes when additional footage is provided. Original rating
  mapping and physical engine remain unknown.

Final v0.15 verification re-ran all nine linked tests on the exact final
ROM. Every earned checkpoint SRAM is byte-identical to v0.14, including
the clear save. Full intro replay/PCM verification, source-like 22-gem
and alternate 21-gem finish, all three slot checks, controlled recoil
and reverse sack traversal, and busy rendering passed. See
`qa/v15-release-summary.txt` and `qa/chain-evidence-v15`. The deferred
source-only frame data remains unchanged; do not infer next level
content or original scoring from this checkpoint.

## v0.16 — source scenery and animation refinement
- Re-register actual upper sack ceiling and its irregular stone edge;
  recover the missing overhead stone near the tan boars (351.5–355.5),
  original hanging roots below slope/terrace, and remove pale horizontal
  joins in the purple/yellow cap. Only localized source atlas regions
  changed. Source-visible rock is based on registered actual pixels;
  permanently recorder-hidden upper rock has solid sampled stone only
  in top-connected columns, not a recovered original shape. Eight
  separate held-out source-mask estimates pass (98.15–99.95% coverage).
- Authentic airborne sword wind-up (352.200) and full slash arc
  (352.233), prior genuine follow-through, brief source landing cel
  (358.700) and independent tan boar strike stars (352.433). Animation
  uses existing attack and grounded state; combat collision and timing
  of the hit trigger, terrain collision and save layout remain unchanged.
- Complete linked exact-build route from fresh file to results rerun.
  All nine SRAM checkpoint SHA-256 values match v0.15/v0.14 byte for
  byte. Alternate clear, cold reopen, three independent slots, recoil
  and reverse sacks, busy Water overlap, source intro and PCM alignment
  pass. Actual mGBA captures, not a modern remake or static mockup;
  original hardware not tested. No new level or unsupported music.
- Remaining source fidelity tasks include more of the regular guards'
  attack recovery/turn animation and earlier environment seams, if the
  user wants additional polish. Continue new areas only from footage.


## v0.17 — source sprite and HUD edge refinement
- Audited 81 source artwork files; 78 changed. Removed 3,810 opaque
  fringe pixels (including regenerated HUD glyph masks and text overlays).
  Restored 230 opaque pixels in the counter/heart masks from supplied footage.
  Source palette, dimensions/pivots, terrain, mechanics, and save schema
  preserved. Exact source pixels retained on cleaned actor cels.
- Conservatively refined boar ground streaks; ordinary, mace, drummer, reach
  and wall guard edges; Sia casting, climbing, idle and victory silhouettes.
  Preserved actual white hit flashes, particles and sword effects.
- Rebuilt gem counter 1–22 using original source glyphs, rather than copying
  different backgrounds into each number; cleaned gem icon, five-stone meter
  outlines and genuine source heart shape. Removed selected colored
  recording/terrain residue from tutorial text. Some captured glyphs still
  need repair and dialogue layering remains imperfect (OBJ actors can
  overlap text); no claim of pixel-perfect recovery.
- Exact native GBA ROM: SHA256
  10c07443eb05460e2af80775a2e0d02b4a36d331e9f6a14f1e655028a7b6e2ab.
  Build reproducible; 30,744,796 bytes before padding, 2,809,636 headroom.
  Full Level 1 linked nine-stage QA passed, 22 gems, 4 skull pickups,
  20 enemy defeats, 03:14, health1 energy3, provisional rating46.
  Changed tile dimensions alter one elapsed tick in summit and dependent saves;
  all campaign fields and score remain as tested. Save compatibility unchanged.
- Complete intro and actual audio alignment re-tested, three independent
  save slots, optional missed gem, backtracking/contact, busy Water sprite
  stress and both source victory poses all passed. Physical GBA untested.

Next: clean remaining player/effect edge pixels and dialogue letter masks,
correct dialogue foreground priority, then source ordinary guard strike/
recovery animations. Keep Level 1 separate from unprovided Level 2 footage.


## v0.18 — dialogue foreground and guard animation
- Native hardware OBJ-window masks, packed as 4bpp tile alpha from the exact
  original 20 stored dialogue overlays. Only intersecting actor rectangles
  activate masks; the dialogue is now in front of world sprites while its
  transparent areas are unchanged. No rectangular occlusion workaround.
- Comparison audit on all 20 pages: 121,134 opaque pixels; v0.17 had 1,988
  differences over tolerance 12/255, v0.18 has zero. Actual mGBA captures.
  This establishes native rendering fidelity to the currently extracted UI,
  not recovery of every original letter pixel hidden by source compression.
- Skull HUD mask tightened, source font reused for four numbers. Prior
  right-half mirror is still inferred from the recorder-hidden source.
- Ordinary guards now show ready, windup, strike and recovery cycles from
  existing timers. New original anticipation cel from 160.967s, actual
  later same-helmet extension reused, pivots retained. No change to damage,
  collision, or save schema. Independent native test verified all three
  poses using normal controller input and read-only OBJ residency telemetry.
- Exact ROM SHA256 a6c8ddc75f20b65eeb911c5bb19028512d3afccd34ff4a4c8bad7b1a7cac99aa.
  Byte-identical rebuild; 30,897,316 unpadded / 2,657,116 bytes headroom.
  Linked nine-stage run cleared 22 gems, 4 skulls, 20 defeats, 03:14,
  health1 energy3, provisional rating46. All 20 dialogue pages, alternate
  21-gem finish, three slots, intro/audio, busy Water and reverse contact
  passed. The new rendering costs change elapsed tick checksums (no gameplay
  regression observed). Physical GBA not tested.
- Source audio material unchanged; actual native preview captures guard and
  dialogue with user-supplied audio, no newly recreated music.

Next: remaining source glyph shape repairs (especially tiptoe/companion),
clipped/dirty silhouettes and source terrain/background details. Keep later
stages pending until the next reference is provided.

## v0.19 — source dialogue lettering restoration
- All 20 source dialogue pages examined; 19 alpha masks refined. Restore 2,970
  observed source pixels and remove 2,352 incorrectly included scene pixels,
  using clear same-camera neighboring dialogue pages and verified source
  black/white lettering. No text replacement or invented font. The actual
  “Water.” period is restored from its four source rows.
- Original portraits, buttons, dialogue offsets, actor motion and collisions
  retained. Pixel audit in actual mGBA: 121,752 opaque UI pixels, zero deviations
  above 12/255. Comparison sheet shows actual rendered before/after screenshots.
- Linked nine-stage seven-gem to clear regression passed; earned save identical
  to v0.18. Full intro and first gem, 3 independent SRAM files verified again.
- Source audio, cinematic and gameplay C files unchanged; only UI masks,
  packed UI bytes and generated OBJ-window masks changed. Native capture includes
  actual audio playback from the previously supplied recording.
- Remaining: residual actor/scenery edges, source-specific effect/audio trigger
  fidelity and unseen later content. Physical hardware not tested.

## v0.20 — original Water animation / actor edges
- Nine isolated source effect cels from 257.2–258.0667 replace the previously
  rough four-stage summoning; use actual darkened-camera source differences
  and native caster anchors. New preparation and hand gesture cels from
  256.8 and 257.0; original rising effect, exit trails, no premature or static
  effect during the observed gaps. HUD hidden during the spell as in footage
  then restored; no counter or damage rule changes.
- Sia idle, wall guard and white guard hit effect: 167 captured background
  pixels removed, 42 source pixels restored (the missing upper-right star).
  Genuine white hit effect, original pivots and contact physics retained.
- Source recording crops the distant target impact at its right edge. Its full
  original sprite is not recoverable from this clip; existing source-spirit
  target approximation retained and disclosed, not claimed exact.
- Linked nine-stage seven-gem to clear regression passed with identical
  gameplay totals (22 gems, 4 skulls, 20 defeats, 03:14, health 1, energy 3).
  Actual native HUD, 20 dialogue pages, alternate Water target, simultaneous
  weapon enemy + pickup + cast, intro and three battery saves verified.
- Existing source-provided audio unchanged; target effect sound isolation and
  remaining scenery and character nuances still need work. Physical GBA untested.

## v0.21 — source exit-cliff and foliage refinement
- Native Level 1 route unchanged; three actual foliage poses re-registered
  at the common trunk world anchor (1780,-1315). Stationary pale rock
  removed from the animated tree sprite; canopy and trunk source RGB retained.
- Exit cliff roots and sky gaps at 362.5s, plus ceiling contour from 362s,
  recovered from the user recording. No extra visible geometry invented.
  4,219 terrain pixels changed; 991 exposed original pixels added;
  320 incorrect opaque pixels removed. Alpha and original visible source
  pixels checked against the neighboring 362s and 363s views.
- Collision shapes, enemy logic, progression and supplied-source audio
  unchanged. Nine linked mGBA tests passed through saved Level 1 results.
  22 gems, four skulls, 20 defeated enemies; 1175 final grounded checks;
  zero sprite overflow, VBlank errors or dialogue deviations.
- Next: environmental/actor edge review across remaining Level 1 scenery;
  refine source event audio and triggers. Later levels need next footage.

## v0.22 — source audio event playback and independent loop
- Fixed the native audio engine resetting both FIFO channels at the end of
  the provisional background excerpt. Timer2's continuous clock now tracks
  independent music and event deadlines. Source cue continues across BGM wrap.
- Same-frame gem/impact/landing requests are prioritized; incidental contact
  cannot immediately cancel collectible or attack residuals. Significant
  sounds may preempt an incidental landing; one pending important cue is
  retained while another finishes. Respawn is no longer treated as landing.
- Actual mGBA 0.10.5 paired pickup/idle controls at two different loop phases.
  Exactly one pickup and one landing cue on each route, zero on idle.
  Playback residual matches across phases (correlation 0.9643);
  previous build truncated the strong audible pickup tail at the wrap.
  Source PCM samples are unchanged; their event separation is provisional.
- Source audio audit matches the existing extraction exactly, including all
  five residual files. The sword residual is entirely silent and is not
  presented as a recovered standalone sword sound. Magic, checkpoint,
  companion and additional effects still require clean source evidence.
  No external or generated music added. Original mixed source music may
  still contain embedded effects; this is not a verified clean soundtrack.
- All nine linked gameplay tests completed. 22 gems, four skulls, 20
  enemies, saved results, unchanged result totals. Exact save bytes may
  differ by frame counter/checksum; same old saves remain compatible.

### Archival credits
The historical cancelled GBA sequel was developed by RFX Interactive
(https://www.unseen64.net/2010/05/13/sword-of-sia-lady-sia-2-gba-cancelled/).
The original ESRB listing for Sword of Sia: Lady Sia 2 lists TDK Mediactive,
Inc. and Game Boy Advance (https://www.esrb.org/ratings/8712/sword-of-sia-lady-sia-2/).
That is a historical record, not a rating for this reconstruction or proof
of retail release. The native implementation uses the user's supplied 1.1
recording; interactive menus, options, save files and code are reconstruction additions.

## v0.23 — original checkpoint cue and flash
- Source 206.033–206.066s displays the statue's activation; the distinctive
  source sound starts about 206.18s. Repeat matching of the supplied audio
  confirms music correlation near 1.0 immediately before activation and
  below 0.15 across the distinctive source event against the best aligned
  repeated music passages. The normal pulse pattern returns after the cue.
- Direct source-only checkpoint event excerpt 206.18–206.94s, 12,452
  16,384 Hz signed samples, anti-click edge fade. This is a captured event
  excerpt, not a purported completely isolated original sound stem.
- Native checkpoint sound starts seven frames after actual activation; it
  temporarily silences the background channel without stopping its DMA
  or clock, to avoid layering the source excerpt over unrelated music.
  The original exact post-cue music phase is not established.
- The flash now rises from low brightness, holds white and fades over 40
  native ticks, using source luminance percentiles from the 30 fps recording.
  Respawn retains its earlier distinct flash and never repeats activation.
- Actual mGBA 0.10.5 capture: cue active 47 frames, source-to-output waveform
  correlation 0.9641, single trigger, no repeat on fall/respawn, backtracking
  or cold load. All nine linked gameplay routes and independent saves passed.
- Sword and Water donor matches were insufficient for a verified standalone
  effect; kept them pending. No new or external music. Remaining Level 1
  source-only visual and audio fidelity pass before next footage.

### v0.28: The Bayou opening (work in progress)
From an earned Level 1 clear, press A/Start on its results to start Level 2. Press A/B through four source dialogue pages, D-pad to move, A to jump, B to swing, Start to save and return to Files. On Continue, select the cleared slot and press A on results again to resume the Level 2 opening. The first screen is temporarily fixed-camera; the next release must reconstruct the clean scrolling layers and complete the first three diamonds. The source is not an original game binary; geometry/hidden areas are inferred where necessary. See LEVEL-2-ROADMAP.md for exact current limits, chronology, and subsequent milestones.

### v0.29: The Bayou first plank and encounters
Use the existing Level 1 results -> A/Start. A jumps, D-pad moves, B swings; Start saves and exits. Three gems, both boats, lily, first plank, source animated tentacle and small creature are playable. Reverse travel and prior save compatibility verified. Camera follows up to the current source-supported cap; R previews the source energy HUD (full magic remains to implement). Source-derived scenery cache follows controller coordinates, not reference video timeline. Source source audio only, mixed track remains provisional. See LEVEL-2-ROADMAP.md for precise scope and limits.

## v0.37 historical WIP milestone: climb, vertical camera and upper platforms
- Level 1 source-supported route complete; true 22- and 21-gem clears retained. Level 2 **8/24 gems**, playable through the second suspended wooden board (approximately 42.8 seconds of the supplied footage); next source green gem visible on rope but not yet reachable.
- Actual ladder catch, climb with existing source-character cels, stop, descend and land on the moving raft. Genuine vertical source-registered near/far camera adjusts independently; HUD remains anchored and feet stay within view on lower landing. Actual upper guard can damage Sia, be defeated and leave source corpse; persistent source heart pickup heals +1 as measured from original HP fill.
- Ordinary native mGBA gameplay: real prior eight-gem raft save, catch/pause/descent and ascent, upper guard damage/two sword hits, +1 heart, jump to next suspended board, cold saves at both upper platforms, land below without losing life, true water death/one life debit and cold retry both upper/raft. 305 grounded contacts, 97 native vertical positions, worst draw 2883 timer ticks. No reported VBlank, plan-late or OBJ allocation errors; prior v36/v35/v34, health, Level1 alternate/legacy and three files regressed successfully.
- 408 existing horizontal camera pages preserved. Local tall source raw atlases and sparse near foreground avoid full X×Y page cache; source upper background, branches, rope and tree dwelling reconstructed from actual supplied footage, hidden source details and exact mechanics remain inferred. Source audio mixed excerpt is not clean stems, no private original recordings in GitHub. [Actual mGBA screenshots](proof/v0.37).
- ROM 30,255,020 unpadded bytes, 3,299,412 bytes cartridge headroom. SHA-256 `fd94423a0f9663fd0a026039fe7c06c2d6ab5733307c0cbbc8796fe9cd41aaa2`. Physical hardware untested.
- Next: actual rope traversal and ninth gem, additional source paths, map, magic/audio/results and Level1 lifecycle consistency.


## v0.38 historical WIP milestone: overhead rope and the next branch
- Level 1 source-supported route retained. Level 2 **10/24 gems**: two-way overhead rope, actual ninth and tenth gems, source skull creature and next wooden branch. Next source gem is visible but not yet reachable.
- Jump+Up catches the rope, D-pad traverses and reverses, Down or A releases. Two source hanging poses are hardware OBJ sprites, not video playback. Actual skull contact causes damage; sword defeat shows source-colored two-phase hit feedback and source skull count 2; no respawning after a saved defeat. Source audio remains the previously supplied mixed gameplay material; no new soundtrack introduced.
- Actual mGBA input-only route checks grab/pause/reverse, collection, release/branch landing, defeat, cold reopen, full reverse path and true fall/retry with health/lives and both gems preserved. See [actual emulator proof](proof/v0.38).
- Previous 408 horizontal camera pages and old vertical atlas remain unchanged. The added near/far region uses registered source footage, with some source-obscured sections inferred from nearby source pixels. The two recovered hanging cels and upper scenery still need refinement against additional exposures. Physical hardware untested.
- ROM 30,659,620 unpadded bytes, 2,894,812 bytes cartridge headroom. SHA-256 `e95ab3eb1beee4450f14a237d364b5d27a77bcfeff70cbf770eb18934e394ce9`.
- Next: source flying creature, charged magic sequence, second rope, gems 11–12 and next long board; later source route and 24-gem results; ongoing visual/animation, HUD, collision, audio and lifecycle QA.


## v0.39 historical WIP milestone: magic encounter and second overhead rope
- Level 1 source-supported route retained. Level 2 **12/24 gems**: source flying humanoid after the skull creature, actual source growing charge cels and spent central bead, then second overhead rope and the next long wooden board. The source flight creature's exact identity, damage AI, spell thresholds and resource rules are inferred, not asserted as recovered code.
- Hold B to charge on the upper branch and long board once energy is collected and the source skull creature defeated; aim with D-pad and release to shoot. Small/medium/large source orb cels are native OBJ sprites. Strong shot uses the central bead; weaker shots remain available. Native sword/charge impact can drive the flying creature away, and contacting it causes real damage and recoil. The source shows it flying out of the viewport, so this is a retreat, not an asserted death.
- Jump+Up toward the second rope catches on descent; D-pad traverses and reverses, Down drops to the next board, A allows upward release to the higher first branch. Gems 11 and 12 use native pickup/counter and persist with both encounters, the magic state, HP/lives and earlier content. The v4 slot journal retains the same byte layout and migrates older v2/v3 saves, using reserved high bits (not gem count bits) for new source state.
- Actual mGBA tests verify charge stages, normal release, independent weak/strong shots, flyer retreat/contact, central bead spend and cold reload, second rope catch/pause/reverse, collection, real landing, return, fall and one-life debit, safe retry. Source-registered extended near and distant scenery are independent; source-obscured top forest and hidden pixels remain inferred from neighboring supplied source pixels. [Native mGBA proof](proof/v0.39).
- Previous 408 horizontal camera pages and earlier source atlases preserved. Source audio uses the exact user-provided mixed material; charge uses previously recovered source-level event sounds, not a newly invented score or fetched music. Physical GBA untested.
- ROM 31,180,772 unpadded bytes, 2,373,660 bytes cartridge headroom. SHA-256 `1c5e34d475f5e8d56688e19781967fd34d62791c1a807d789b72d28dc21bbda4`.
- Next: source checkpoint/white flash, long sloping bridge and next guard, gems 13–24 and results; further animation, layer, collision, health and sound refinement. Cartridge space optimization is increasingly important.


## v0.40 historical WIP milestone: source stone statue, sloping bridge and descent
- Level 1 source-supported route retained. Level 2 **14/24 gems**: source sparkle turns into a stone Sia-like statue (F1835), one-shot near-white flash (F1837–1857), persistent statue, sloping upper board, second whip guard, lower skull creature, gems 13–14 and ground landing. Ground green guard combat also available. The stone statue and flash are directly observed; its safe retry point is a fitted reconstruction consistent with the earlier source checkpoint, not a claim that original internal save logic is recovered.
- Native walking and airborne landing share the sloped floor height. Backtrack along the slope and jump from the lower ground up to the small perch. Source-matching whip/green guard and skull cels, actual corpse and source skull HUD 3, independent contact, sword/weak-magic hits, recoil/invulnerability and persistent defeat flags. Old v4 journal retained; new flags use reserved bits, previously earned gem slots remain intact.
- Normal input in mGBA verifies statue once, source-timed brightness curve, cold reload at the statue, true fall/one-life debit and safe retry, slope contact reverse, guard hits, lower skull and both gems, ground cold save and return. [Native mGBA proof](proof/v0.40).
- Lossless v39 atlas prefix trim: 10,150 reachable camera combinations exact indexed hashes; eleven old native screenshots and earned SRAM matched byte-for-byte before extension. Trim linked ROM recovered 207,892 bytes, then source-registered new scene added, with previous horizontal camera pages retained. User-supplied source sprite/texture pixels used; unobserved far/near details and exact mechanics remain fitted. Source mixed game audio remains from supplied material; existing source checkpoint cue reused instead of asserting an isolated Level 2 cue. Physical hardware untested.
- ROM 31,277,592 unpadded bytes, 2,276,840 bytes cartridge headroom. SHA-256 `431cb46139ccb0b18982d3e89839ecc8f4ca616a56613b29b152dd4c5e5ae958`.
- Next: advance along the original ground walkway, green enemy aftermath and following obstacles/foley, gems 15–24 and actual results; continue source art/collision/audio fidelity and cartridge-space optimization. Expanded save journal needed for further persistent actors beyond packed high flags.



## v0.80 — Marine Village opening scroll and hut (work in progress)

- Extends the genuine native v0.79 handoff into a playable world x8–319. Native camera x0–88 in two-pixel phases, separately measured far x0–44 in one-pixel phases, including odd far crops; no source actor baked into the new stage on purpose. The packed 45 source-registered viewport pages preserve the exact v0.79 opening page. Four independently animated open-water strips retain actual prior supplied source variation.
- Actual source references F448–502 for the camera anchors (near x0,9,18,26,29,32,38,42,52,58,64,76,82,88), and F502/F534/F586 for the second guard ready/raised/prone. The projection preserves visible source exposures and separately removes game actors and the recording title/stamp; hidden material is fitted from registered source samples. The 5,883 unmeasured far-atlas samples are explicitly fitted, not claimed recovered original assets. Background seams/occlusions and unseen engine behavior remain subject to refinement.
- Source archer and mace guard have separate world-space blade, projectile, body and weapon contact; second guard's source poses and attack cadence are fitted to observed interactions. Native controller route tests actual projectile damage, separate mace weapon damage, clearance above weapon, body contact, two sword hits per enemy, reverse traversal, terrain-foot checks, both defeats persisted in the existing authenticated journal, and unchanged earlier SRAM.
- Native mGBA verification measures actual far tree and dock-post motion through adjacent phases, both directions, including source-plate seams. The first boat, first gem and remaining Marine Village are **not implemented**. Continue with registered hut exit F534–610 and original moving boat F620–682, subject to cartridge space optimization. Never fabricate the source ending.

## v0.83 — Bayou observed moving mist and forest patch (WIP)

- Source F3920–3974, stationary c4622: eight native palette motion cels, world-registered before actors, held 16 native ticks per cel; forward/reverse cadence is a fitted loop because the full period is not visible. Four-pixel boundary taper; original board, collision, saves and audio intact.
- Additional actual far-bank observations from 172 registered source frames, with separated camera and consensus checks, repair 1,249 previously unobserved far-bank pixels. No broad speculative periodic donor fill accepted.
- Native mGBA checks all eight distinct fog phases with idle controller, fixed camera/position and real foot contact; earlier 24-gem ending still passes.

## v0.84 — Mountain Tops distant flock and bounded source pillar repair (WIP)

- Source fixed-camera F5476–5524: six actual distinct flock cels, source-observed dwell counts, fitted forward repeat, world-positioned far parallax, native stable palette and near-span occlusion.
- Source pillar repair changes 584 far bank palette pixels only; five held-out source views improved, surrounding sky gradient and existing actor palettes unchanged.
- Native mGBA idle, reverse and cable-riding tests compare actual palette pixels with 17 horizontal and 71 vertical camera phases; contact checks remain exact.
- A busy checkpoint timing regression was caught in the full native suite; source-view scope, clipped X-sorted point stream and exact conservative near-camera lookup preserve the original checkpoint timing while retaining all observed flock phases.

## v0.85 — Marine source sky refinement; lossless cartridge optimization (WIP)

- Source sky registration 0.2× near camera against independently measured footage (mid tree/wreck 0.5×; dock 1×). Bounded source-only repair of permanently hidden top and source badge region; five held-out source exposures improved.
- Actual 2×8 ARM IWRAM viewport renderer: 45 pages exactly decoded, 297,360-byte packed viewport saving relative to v84. Reuse identical generic Bayou v41 renderer; source assets and gameplay behavior retained.
- Fifteen actual native captures unchanged outside explicit repair; 44 native phase sky comparisons, guard/near/far/water/collision checks and cold saves. First boat sprite and path investigated but gameplay route not yet extended.

## v0.86 — Marine Village hut and dock exit (WIP)

Added the source-supported hut/net and dock lip through x369; 71 total camera phases and a separate exact 16-bit tile bank. Source F504–534, alternate source exposures and masked hidden sky, preserve ten actual source camera views outside explicit concealment masks. The new water bank retains the previous four exact water phases and additional source pixels. The player can walk to the new dock safe point, backtrack, fall, lose one life, and resume native play. Two source guard defeats persist across cold restart, older campaign remains intact. Lossless 31-layer Level 1 UI packing recovers 1,023,069 bytes; all earlier indexed content and music unchanged. Native ROM SHA-256 `2df0c66ba83a5e1e6ab011064286328f0071118ff02af800ccdcd744a40b5c54`; unpadded 32,190,948 bytes (1,363,484 free). [Actual emulator proof](proof/v0.86/). First moving boat and gem still pending.

## v0.87 — First Marine boat and green gem (WIP)

Native first moving source boat and gem, true swept deck landing and source-speed carrier, measured hardware refresh timing; 90 new source camera views (31 exact source phases preserve 781,132 exposed indexed samples), independent four water phases. Cold Save & Quit from boat resumes fixed dock x348 with single gem and both guard defeats; actual backtracking and fall/retry, no fabricated source statue. Fitted boarding delay/return behavior. Bounded LZ77 source intro packing recovers 920,608 bytes, all 3,226 source deltas and native VBlank indices exact, no source audio changes. ROM SHA-256 `8502acddc42c864d98b6eaeb3e73d48b3ed4b6b1b1e793c80d3930ea3a37bf5e`, unpadded 32,869,708 (684,724 free). [Actual emulator proof](proof/v0.87/). Next shore, ladder, flying source creature and next gem pending.

## v0.88 — Marine opposite dock and ladder (WIP)

Actual full source 157px first ferry crossing in 210 hardware refreshes, autonomous travel after jump, two real docks, separate source guard encounters and collision, two-way ladder, second gem, cold lower/upper anchors and real return. New bounded signed three-layer renderer (353,612 linked bytes, 6,204 camera combinations checked) preserves exact earlier pages; source-only alternate mast/net/sky exposures, fitted where hidden. Four actual water phases and three owl cels independently animated; folded second slot hidden, no tile overflow. Native vertical phases 19 each direction, actual native crop median RGB MAE 0.96. No change to source audio. ROM SHA-256 `33b8725a2a21c6e91b77f01013ef044f4f68052e3303591ac0ffb1dd24b2c7e6`, 33,230,524 unpadded (323,908 bytes remaining). [Actual emulator proof](proof/v0.88/). Next hanging tray release, later source platforms and items.

## v0.89 — Source rope-cut tray and next dock (WIP)

Actual F834 sword-cut, F836–856 independently falling tray, 39 native refresh fitted drop and source F984 right reversal at x862 (F1004 returning x838). Separate exact source hanging, cut stub and detached cels, contemporaneous relative moving-deck swept collision, source-controlled fourth pickup and source heart. Authentic scene is still fitted where occluded; four independent new water phases from F942–948 and source-informed companion flight. Real controller route reaches new lower dock, four gems, heart, cold save, full reverse path and deliberately missed cut with safe retry. 14,208 signed camera combinations bounds-checked. No music or audio data changed. ROM SHA-256 `e939576fdefa734dc101d81edc8971244cea838031f1f0a26a4baed61585b411`, 33,343,676 unpadded / 210,756 bytes remaining. [Actual native mGBA evidence](proof/v0.89/). Upper ladder and next encounters remain unfinished.

## v0.90 — Upper ladder, source crate, fifth gem and ranged archer (WIP)

Actual source F1020–1116 upper dock: two-way second ladder, original crate and fitted roof contact, standing below the fifth gem negative control then button-driven airborne pickup, source archer five distinct source-derived poses (aim/release/kneel/airborne/prone), actual projectile tip damage and jumping near-miss, sword-only defeat and authenticated cold upper save with five gems. Independently rendered source-visible lever mount and partial creature frontage; later creature interaction and switch progression remain unimplemented. Source layer extension through signed crop −96..0, x322..1062 (18,179 bounds). Lossless source span and menu-index packing byte-compared against original indexed source banks, preserve original raw zoom and 8 raw map cursor phases for exact native timing. ROM SHA-256 `70812803302c3b22199286a750b0744fab20121fa594795c0f3d1200fb680c3e`; 33,018,888 unpadded / 535,544 bytes headroom (net 324,788 free bytes recovered after extension). [Actual native proof](proof/v0.90/). Source audio unchanged.


## v0.91 — First Marine Village switch tower (WIP)

Actual source high ledge F1146–F1152, native jump/hang/release/pull, measured source foot plane and reversible bridge. Native first lever, five source Sia switch poses, three source lever handle states, original two pink conduit orientations F1218/F1220 at 100% matching native pixels within palette conversion tolerance, timed source-fitted camera and animated owl. First switch and all five gems survive backtracking and cold reload. Higher ladder, remaining switches, dry creature outcome and full route remain unfinished. Native signed layered source renderer and new palette entries limited to 32 old unused duplicate slots. No source audio changes. ROM SHA-256 `9e7db1a8e03fa1eb1d7f73640ef6fd22a5fe6b3d54c2fc1a9be69e8a146e39f4` (33,304,076 unpadded / 250,356 free). [Actual emulator proof](proof/v0.91/).


## v0.92 — Marine Village second tower ladder, guard and switch (WIP)

Actual source F1240–1362: four source ladder cels, native higher-foot contact, independent actual source mace guard/rope net, ordinary body and weapon damage, life loss/retry, fitted three sword hits and source prone; second lever and actual two pink conduit orientations F1350/F1351, source-fitted camera movement and independent companion. Native sixth gem jump with standing negative control, real backtracking and persistent source second switch, guard defeat and six gems. Both pipe states match all native linked source pixels within palette conversion tolerance. Original Mountain renderer retained; exact BIOS LZ77 source tower decompression (143,147 bytes of linked raw banks saved), original source audio unchanged. ROM SHA-256 `576e1f6f3f6e05649bc670cdfa2cc759b17c6e1659f634e6eba75dabe0939e00`, 33,254,384 unpadded / 300,048 remaining. [Actual native emulator proof](proof/v0.92/). Third ladder/switch and source creature outcome remain unfinished.


## v0.93 — Marine Village third ledge, third conduit and seventh gem (WIP)

Actual F1378–1480: four source pull cels and four source lever poses, real jump/grab/drop/pull and reversible board contact, source conduit off/on F1438/F1462, independently rendered upper tank and three source small-actor cels. Seventh green gem x1166/y−237 uses an airborne contact; all three source switch flags, seven gems and guard defeat are persistent. Native source near/middle/far EWRAM ranges remain unchanged and verified after pan/reverse/cold reopen. Exact shared dictionaries and unused far-row removal recovered 278,784 bytes without modifying prior renderers. ROM SHA-256 `2c451de0b7e1cc62e6848754877bedd5b8dcd7dc5ad6621978b773e9a73f63df`, 33,030,504 unpadded / 523,928 free. [Actual native proof](proof/v0.93/). Source audio unchanged; the water/creature sequence and later route are pending.


## v0.94 — Source water puzzle and creature departure (WIP)

Actual F1480–1604 fitted native pan and tower return (248 real display refreshes measured). Nine actual source shower cels and eight separately source-extracted creature face/leap/sink/tail cels, all matched 100% in actual native source-mask comparisons. Independent moving red flag, exposed bridge/hut, actual middle tree/boat and pale rock, observed far sky correction; eight cutaway palette slots staged with visible page and restored on first native return. Real cold interruption replay and independently journaled completion bit1024; no duplicate after cold/reverse, all old source planes byte exact. Exact sparse cel payload packing saved 176,529 bytes; source audio unchanged. ROM SHA-256 `5acb03d4cf5e6355a064f317b317295fcf0b49272c6237b6751b64bc8b476d15`, 33,233,880 unpadded / 320,552 bytes headroom. [Actual native proof](proof/v0.94/). The fourth tier and later route remain unfinished.


## v0.95 — Fourth source ladder and upper skull (WIP)

Actual F1658–1674 source nine registered climbing/crest poses with source-grid edge cleanup and exact 32×64 native OBJ crop. Real rung hold, bidirectional climb, source-style upper jump/drop with momentum and return to third board, upper gem on climb if missed, source skin/weapon/body position fits. Actual upper source skull actor responds to source-style sword contact (fitted observed F1682 response→F1710 tally contact), pickup independent bit2048, persistent native source skull HUD, actual source residue/sparkle and no duplicate cold. All nine native linked source poses and HUD match 100% within RGB555 conversion tolerance, old v0.94 native source event 25 proof images and presented trace identical. Existing source cues/audio unchanged. ROM SHA-256 `ca7ee31fa08c23381d41f9e545461fcb168defcf0009f506bd616f476e6944b1`, 33,274,156 unpadded / 280,276 bytes headroom. [Actual native proof](proof/v0.95/). Next actual exposed bridge traversal and hut.

## v0.96 — Revealed bridge and lower hut route (WIP)

Actual supplied F1740–2108 source scenery and movement: newly exposed bridge, first fitted source jump measured exactly 52 native display refreshes/apex −3, lower hut, source guard with independent source ready/extension/recovery and prone poses, separate damage/knockback, source heart and shaped net dip/hump. New source ledge remains reversible and actual fall/retry debits life; cold save retains guard/heart and all prior source flags. Distinct distant wreck source matches measure horizontal 0.18 and vertical 0.5; tree 0.5 and 0.7, sky 0.2 and 0.5, near 1.0. Four source independent lower-water cels selected from stationary camera, actual source flag remains separate. Native static map matches 99.59–99.85% within RGB555 tolerance at test views, three guard source poses match 100%. Explicit source-only repair masks remove previous source occlusion artifacts; truly hidden pixels fitted. Exact direct-ROM sparse planes and near span staging do not overwrite existing EWRAM through 0x0203763c. Actual next source creature tail/body slice appears in the source vista; encounter not yet playable. Existing source music and cues unchanged. ROM SHA-256 `e4d90516654317d7ba5c328db9edc3253a26d24366e0347effad5dbdc3e2ae00`, 33,503,920 bytes unpadded / 50,512 bytes free. [Actual native proof](proof/v0.96/). Next: recover cartridge headroom losslessly, then next rope/bridge/creature sequence.

## v0.97 — Next source gap and hanging ladder (WIP)

Actual F2100–2164 supplied gameplay: source lower gap, landing on raised board (y60), resting creature, actual airborne grip x1676 with eight registered source rung/crest poses, hold, down-release and real upper board (y−13). Standing and off-center Up do not snap to ladder; all eight source sprite-mask comparisons match 100% in actual mGBA RGB555 conversion tolerance. Cold upper board and reverse gap preserve prior SRAM and item flags. New far columns include 1,005 observed cells; prior 480 columns unchanged. Three exact Marine row banks reclaim 155,008 raw bytes; two static near composites retain exact constituent pixels and avoid late native VBlank on reverse descent. Existing moving companion and far/middle layers stay separate. Original supplied audio unchanged. ROM SHA-256 `b67c10f0352f0d3b5b42c7a5c97b737d3f640e28c19c9d63218e762c3d1cce77`, 33,412,236 bytes unpadded / 142,196 bytes free. [Actual native proof](proof/v0.97/). Next source skull/lever, eighth/ninth green gems, blue energy, cargo release and creature sequence are not yet playable.


## v0.98 — Source upper-left board, second skull, eighth/ninth gems and lever (WIP)

Actual F2186–2258 supplied source: genuine upper-left board contact y−76, eighth/ninth source green gem contact in air, second skull fitted strike/contact, independent 14 actual source sparkle cels, four source player lever poses plus three source switch orientations, observed F2256–2258 right beam withdrawal, original source HUD tally 2, journaled state with genuine cold upper board and reverse jump/ladder return. All seven skull poses, fourteen sparkle cels, four switch player poses, three lever states, closed/open board source states and HUD2 source masks match 100% in actual native RGB555 comparison. Source foliage 4,851 repeated observations, 74 clear-source crumbs removed; explicit native 2,197 changed-visible source pixels and 7,357 unchanged visible pixels outside repair verified. Actual high beam source F2278, fitted upper rows only from same source, six verified high sky pixels and two near crumbs removed. No original audio changes. ROM SHA-256 `1ea0d9444091d8d8fa9f02e1926eff33da50c5526ff48f65694a5f26b2a241c9`, 33,452,396 unpadded /102,036 free. [Actual native proof](proof/v0.98/). Next source blue energy, right board and projectile/cargo sequence pending; no invented mandatory prerequisite or energy cost.


## v0.99 — Actual upper-right source dock and blue energy (WIP)

Actual F2276–2306 source: rightward jump from upper-left deck to right deck y−76; original independent blue pickup disappears at contact around F2288–2290, source full and sustained-glow energy HUD, native reverse crossing, persisted energy and platform 19, old save ABI preserved. Native 162 source orb pixels and both HUD cels (748/1,116 pixels) match 100% within native RGB555; actual visible independent boat platform, net and rope match separately. Source F2362 barrel platform and F2306 rope/net are visible, later projectile consequence not implemented here.

Lossless common contiguous 16-byte dictionaries save exactly 52,704 bytes with the original decoder and all original decoded opening, hut and boat pages identical. Seven independently held-out source high cloud exposures improve mean absolute RGB error; actual same-camera old/current native screenshot has 6,273 changed pixels only within explicit source repair/blue orb mask, all 19,164 outside pixels byte-exact. Fitted hidden sky uses actual same-layer source material. New independently tracked source tree registration NCC >0.99, source near/medium/far layers remain independently rendered. Existing source orb cue used; no audio data added or changed. ROM SHA-256 `9f0f88a3af2bcf79ae75f85a4260ed82b3560fc6d42832784e839480837f75ee`, 33,486,220 unpadded / 68,212 free. [Actual native proof](proof/v0.99/). Physical GBA verification pending.


## v0.100 — Cargo consequence and newly opened lower dock (work in progress)

- Actual supplied F2326–2434: held directional charge, projectile/rope contact, distinct falling net, camera down to the actual anchored creature, separately animated dive, water, and skull creature. B tap and wrong-direction cast do not release cargo. Source energy is fitted; no artificial cost prevents retry.
- Source F2448–2528: actual reverse jump and hanging ladder descent, measured lower dock contact plane (y60 to y70), strike/contact for the third skull, genuine tally, reverse walk and cold save. The creature remains gone, rope remains cut, and prior campaign save bytes remain unchanged.
- Source exact native bank staging and transparent OBJ crops were audited; ROM 33,551,808 bytes unpadded / 2,624 bytes free. [Actual native proof](proof/v0.100/). Physical GBA verification pending. Next: source barrel walkway, next gem and remaining footage. The game is not finished.


## v0.101 — Lossless Marine opening packing (work in progress)

- Four source-derived 240×160 opening pages now share one exact base plus 797 aligned halfword modifications. The original 153,600 bytes are reconstructed byte-for-byte from 41,598 bytes; the linked ROM is 111,616 bytes smaller overall (33,440,192 bytes unpadded / 114,240 bytes available).
- Actual controller-driven entry from the earned Mountain Tops save compares all 60 complete native framebuffer hashes and four water phases against v0.100. No alteration to sprites, audio, collision, saves, level progression or water cadence.
- Next-source registration F2552–2580: 15 measured foreground camera samples (two/three independently agreeing anchors, mean NCC 0.938–0.989). The source tenth gem is at world x1960/y49; the original footage shows contact before landing on the lower board. The lower board, ramp, net and cargo remain future runtime work; no unverified content is passed off as complete.
- ROM SHA-256 `7cb7ace3fe6c03dc5aa7447d55592fac34776443c6c048174d90866ab452f236`. [Actual native proof](proof/v0.101/). Physical GBA verification pending.


## v0.102 — Barrel walkway, tenth gem and lower source ramp (work in progress)

- Actual supplied F2528–2580: upper barrel board, airborne tenth green gem at world x1960/y49, true lower board/slope contact and next crate approach. Distinct surfaces overlap without a phantom bridge; actual input can reverse jump to the raised lip. Deliberate walk-off lands with nine gems, proving no automatic grant. Camera shifts no more than six pixels per native step across both bank boundaries; source third skull tally persists through the crossing and cold reopening. Two independent ambient birds use seven actual source cels and measured departure motion. Native sprite/terrain contacts, 1,886 visible bird pixels and both x parities verified; no generated art or static baked birds.
- Source registered near, medium (measured 0.5x horizontal and ~0.7x vertical) and far are independently staged when the camera travels beyond the prior dock. Previously reachable near overlap and upper support are exact; same original source palette and earlier bank restored on reversal. Repeated actual exposures repair missing foliage, wreck, mast rigging, near net, ramp, crate and post; direct clear blue sea is distinguished from source wood. All six held-out source views improve (masked RGB MAE from 11.77–19.58 to 7.86–10.80). Hidden source areas are fitted, not claimed exact.
- Cold save anchors 22/23 store the actual ten-gem mask and retain all three skulls/cargo state; earlier stage/other slot SRAM remains untouched. Next crate wall is visible; source hang/pull and following elevated cargo remain WIP.
- ROM SHA-256 `ded66f46005fc477ca6d4b8219857319f09e5d6fec7b3ce275092ae7f27cb5c0`, 33,489,940 bytes unpadded / 64,492 bytes headroom. [Actual native proof](proof/v0.102/). Physical GBA verification pending.


## v0.103 — Exact Bayou camera index banks (work in progress)

- Two original native camera page-index banks (305 + 103 pages) are reconstructed independently from a literal key every 12 pages and per-row shifts/literal runs. All 979,200 original index bytes decode exactly from 567,826 packed bytes. Native net cartridge savings: 411,084 bytes, ROM unpadded 33,078,856, headroom 475,576. The shared source block dictionary stays identical.
- Actual 15-stage linked Bayou native input chain reproduces 202 freshly captured 240×160 framebuffers and the earned full-clear SRAM byte-for-byte against v0.102; CI checks the frozen native RGB hashes. No changes to player state, collision, source graphics, music/sound or earlier progression. [Real mGBA proof](proof/v0.103/).
- Marine crate hang/pull and following cargo are still WIP; source-derived cels, geometry and measured camera registration are being prepared, not yet playable. ROM SHA-256 `9c327efe605cff86d9aa328600c5d692f90e7c3b9f17cca7b7a833fde80f8bb7`. Physical GBA verification pending.


## v0.104 — Source crate hang, upper archer and eleventh gem (work in progress)

- Actual supplied F2596–2720: source hand contact at crate x2056, stable hanging root x2055/y110, independently controlled release and four source pull cels rising to y61. Jump onto source upper guard deck at y10. Real source collision keeps walking from snapping through the crate; distinct lower/crest/guard surfaces and saved anchors 24/25 support reverse traversal and cold re-entry.
- Source separately rendered archer upright/draw/airborne hit/prone, native swept projectile and body collision, heart decrement, actual hurt/recoil, source fourth skull strike plus contact, and elevated eleventh green gem awarded only airborne. Companion flight returns over the crate-to-guard jump using earlier supplied source cels. Subsequent upper barrel ledge/blue orb remain WIP.
- New independently staged source far, medium and near layers, actual deck/pillar/barrel/net and separately rendered triangular rope and cargo. 30,555 directly sampled far cells and three explicit dark-sky occlusion leaks removed; held-out source comparisons remain fitted where hidden. No audio changes. All 12 previous Marine v0.102 proof captures exact; new native test recorded 283 camera samples, bounded ≤ 6 pixels per update, verified arrow dodge/body/HP, voluntary release/regrab, source cels, save isolation and reverse traversal. [Actual mGBA proof](proof/v0.104/).
- ROM SHA-256 `9cfa22de3eb97de76c62c0cb59df1eef4ddfdeb452cd78332122f8ddf2bf608c`, 33,146,168 bytes unpadded / 408,264 bytes available. Physical GBA verification pending.

## v0.105 — High ledge, blue orb and barrel
- Actual source F2728–2764: high ledge hold/drop/regrab, four source pull cels, crest anchor 26, blue orb via contact (energy 5), walk onto barrel, cold reopen and reverse guard deck. Inherited charge/cast fitted mechanics; no claim that the source footage depicts the cast.
- 150 native camera samples ≤6 px/update, all 35 prior Marine captures unchanged; prior Bayou and Mountain chain retained. 75 native local tests. ROM SHA-256 `373545b2db85d420402fd382802fc56ff6722e16c8010ffcb95c22bbf040232e`, 33,208,264 unpadded / 346,168 bytes cartridge headroom. 
- Next: source departure, gem 12, barrel/hut/checkpoint and fleeing actor. No later source ending invented.


## v0.160 — Native Marine Village original wreck repair
- Two registered original source exposures show the missing right wall, broken railing, stairway and thin support pole. Repair 825 previously transparent atlas cells shared by three pursuit banks, below the foreground at existing source-calibrated parallax. No old pixels, audio, collisions or save format changed. Actual 25 old/new captures exhibit 11,441 exact overlay pixels and nothing outside the mask; 11 earned saves are byte-identical. Runner and companion refinement remain in progress. [Native proof](proof/v0.160/).


## v0.161 — Authentic Marine Village pursuit motion
- 203 registered source runner observations and 53 explicitly fitted gaps build a compact native 1,512-position motion lookup. Source-paced two-pixel ordinary movement, initial quick departure, grounded waiting instead of mid-air freeze, source y/pose motion and natural exit during the final dialogue. The first idle stance is registered at x2578/y99 across both banks. All six authentic source runner cels are reused without redrawing.
- Independent exact v0.160/v0.161 native route comparisons: 102 changed screenshots, 98,385 source-palette-projected runner-only pixels, zero unrelated differences, 47 other compared images unchanged. 11 earned and recorded-route SRAM handoffs are byte-identical. Real mGBA opening and ending controls exercise 275 and 115 logic ticks respectively; the recorded 23/93 and optional 25/95 campaign results and cold persistence remain intact.
- Native ROM SHA-256 `b05a9013c854d74c28389d60edd382f27e093c0e34322138beee5117dd1201e4`; 33,166,088 unpadded / 388,344 bytes cartridge headroom. The independently rebuilt source v0.160 remains byte-identical. [Real native proof](proof/v0.161/). Companion bird refinement remains in progress; physical GBA verification pending.


## v0.162 — Native Marine companion source flight
- Eight original rooted wing phases recovered from the supplied Marine Village footage and independently registered Level 1 exposure, with source-correct facing, measured native cadence and checkpoint flight. Twenty confirmed background fringe pixels removed; six genuine alternative source edge colors restored. Original first pursuit still has no visible large companion; retries use the source launch, later cold checkpoints already airborne. Final dialogue retires the retry companion, preventing clipped edge fragments; hidden cinematic telemetry initializes before screen transitions.
- 508 actual native prior/current comparisons (491 historical Marine frames plus direct contact, initial/late chase and two warm Marine captures): 186 companion-only images, 130,859 changed pixels, zero outside independently decoded old/new source masks; all 29 battery files and exact 275/115-tick runner control traces unchanged. 68 independent opening pairs contain 86,466 intended pixels only; actual source-match verification covers all eight original wing phases and four water phases. Native v0.161 runner and v0.160 wreck proofs remain intact. [Real native proof](proof/v0.162/).
- Native ROM SHA-256 `9707c3205a5f00e9b5ed1c2ab71df787a7c6b6d70dbf242c25c108b8e8495910`; 33,189,632 unpadded / 364,800 bytes cartridge headroom. No audio, gameplay physics, collision or save schema changes. Earlier-level companion refinement remains separate WIP; physical GBA verification pending.


## v0.163 — Independent source Marine Village distant ridge
- Recover the original primary island (4,765 source-indexed pixels from 254 distinct registered exposures, including 27 directly observed enclosed details) and move it at source horizontal 9/50 parallax plus its mapped +55 source offset. Correct 20,577 registered wrong-layer pixels across four overlapping old middle banks; the genuine wreck/trees, foreground and nearby props remain unchanged. Preserve genuine source colors, all original non-mid linked data and identical bank overlaps. Dual parity and DMA-aligned payloads keep native rendering deadlines clean.
- 117 actual native v0.162/v0.163 screenshot pairs contain 169,922 exact background-composition pixels, no unrelated differences across 513 Marine captures, all 4,765 native source ridge texels moving across different camera captures, 29 exact earned saves. Source route 23/93 and optional 25/95, original companion and runner motion unchanged. [Native proof](proof/v0.163/).
- Native ROM SHA-256 eed72d8335ced0d1cf392ddfd9a30f43b5308a6b1980fa17662e76342662064a; 33,186,008 unpadded / 368,424 bytes free. No audio, gameplay physics, collision or save schema changes. Additional distant scenery/earlier-level companion refinement WIP; physical GBA verification pending.


## v0.164 — Original source companion across World 1
- Level 1 original eight rooted source cels and 82-refresh cadence, preserving genuine L+R command targeting, attack/contact, travel and resting pose. Bayou source F353–406 measured launch and reversal, fitted only across four source top-clipped positions, recurring overhead source sweep. Mountain F423–441 right-facing measured launch and fitted top exit, original later source wing poses and direction; source absence and red-bird pursuit intact. No repeated artificial cold spawn.
- 893 actual prior/current native comparisons (691 main, 202 linked chain), 471 companion-only images and 492,408 exact silhouette-union pixels; zero unrelated differences. 75 main and 24 actually generated isolated-chain battery files byte-identical (19 additional copied main outputs audited in main only), 22 Mountain handoffs exact, actual warm Bayou/Marine/Bayou state and prior Marine proof retained. Actual source-palette matching all eight visible Bayou/Level1 and six visible Mountain launch cels; only exact source HUD17/Sia foreground alpha occlusions excluded. [Native proof](proof/v0.164/).
- ROM SHA-256 `54d6cf379eb8d976bac3b0cb0bdbce5a59f9b5f5d278fc5bb3368fbea47a7c0a`; 33,179,460 bytes raw / 374,972 free (6,548 net bytes saved through shared source art). Original v0.163 source hash independently rebuilt; collision, combat, save format and audio unchanged. Overall WIP; physical GBA and World 2 source remain pending.


## v0.165 — Source-confirmed Marine Village ship and tower-adjacent scenery
- Recover the original distant blue sailing wreck (1,010 actual indexed source pixels from 48 independent exposures) at its measured 9/50 parallax. Correct 2,358 wrong-layer mid ship cells, 83 confirmed disconnected sky remnants and 1,088 unique upper right earlier-tower duplicate cells (3,264 repeated bank cells), every earlier texel directly verified in independent source frames. Keep actual tower, uncertain lower cyan and separate left shape, genuine foreground, wreck and prior independently scrolling ridge intact.
- 108 actual native v0.164/v0.165 screenshot comparisons show 70,739 exact layer-composition changes; all 513 historical Marine captures otherwise unchanged and all 29 earned saves preserved. Original chase movement, World 1 companion flight, 23/93 and optional 25/95 routes, collision, save schema and audio untouched. [Real native proof](proof/v0.165/).
- Native ROM SHA-256 3cb05436a91c10ca5934344d81cb74b732bd3bd85e432c703ec966c14a8ec18c; 33,175,580 unpadded / 378,852 bytes free. No speculative retouching of ambiguous scenery. World 2 awaits footage; physical GBA verification pending; whole game WIP.
