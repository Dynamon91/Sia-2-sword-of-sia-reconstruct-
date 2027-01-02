# Lady Sia 2: Sword of Sia — reconstruction roadmap

## Current scope — World 2, The Pirate Ships fifth hull (v0.171 WIP)

- World 1 through v0.165 is verified, including all four supplied stages, Village Chief, the original pursuit, cross-level companion and Marine scenery. [v0.164 proof](proof/v0.164/) · [v0.165 proof](proof/v0.165/) · [Actions #321](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/53208956918).
- All World 2 levels 1–4 and its boss have been supplied and validated as recordings. The first source shows the Whirlpool selector and Pirate Ships map, loading, entry dialogue and gameplay. It does not show the previous Chief-to-map transition; access is through the existing earned clear.
- v0.166 supports two native vessels, the first pirate, independent source-fitted sky parallax, real movement/attack/damage, first gem, cold checkpoint and genuine Continue with earlier saves unchanged. [Opening native proof](proof/v0.166/). A source-only three-second audio excerpt is provisional, not the full soundtrack.
- v0.167 extends real controller gameplay across two vessels and the raft, four pirate fights, two collected gems, source galleon and wreck, climbable ladder and upper deck, native cold checkpoint and reverse descent. Exact prior source palette slots remain unchanged, and 49,560 bytes were recovered via parity-safe existing near span addresses. [Galleon native proof](proof/v0.167/).
- Next: recover further cartridge space losslessly, then extend across the bowsprit/jump, future rowboats and rafts, barrels, beach, source rigging and later enemies/results; follow the supplied World 2 footage in order. Physical hardware and complete-game testing remain pending.

## Historical World 1 milestones (v0.136–v0.165)

- **Verified baseline (v0.136):** all four supplied World 1 stages, the playable Village Chief encounter, its 18 reward pages and the earned, cold-save Super Sia unlock. [Native proof](proof/v0.136/) and 101 native mGBA tests (Actions #292). Original executable and exact opponent AI are unavailable; behavior is fitted to the supplied footage.
- **v0.137:** sustained source recoil, input lock, planted recovery, real lethal hit and Continue/retry. [Native damage proof](proof/v0.137/).
- **v0.138:** corrected full-health neutral in both facings using F1290, which differs from the actual hurt stance; source HP evidence reclassifies F606 as a damaged pose. [Native proof](proof/v0.138/). Continue source-specific Sia animation and Chief combat polish; no new World 2 areas without the next source clip.
- **v0.139:** source-backed shared Continue countdown and full acceptance in Bayou, Marine and the Chief; no wrong stage map on return. Genuine native defeats and persistent saves tested. [Native proof](proof/v0.139/).
- **v0.140:** backwards-compatible persistent Level 1 lives and genuine Continue with warm/cold native retry; earned progress remains intact. [Native proof](proof/v0.140/).
- **Historical next step at v0.140:** source-specific Sia animation and HUD/damage refinements; World 2 footage awaited at that time.
- **v0.141:** retained source damage-cell fragments on both bars; five-health red warning; exact native 4/6/2 final Chief-cell drain; actual ten-hit loss and mixed ground/air victory verified. [Native proof](proof/v0.141/).
- **v0.142:** native one-jump double kick with a source tucked transition, same-facing fresh B press, actual head contact twice at separated intervals; both facings, no phantom repeat. [Native proof](proof/v0.142/).
- **v0.143:** 428,920 bytes of lossless cartridge storage recovered; exact Bayou gameplay and warm stage-swap verification, with 437,592 bytes remaining. [Native proof](proof/v0.143/).
- **v0.144:** source-observed aerial camera (near 0–15 px, far 0–9 px), literal RGB555 recovery with per-pixel source provenance, controller transitions preserved through redraw, exact final Chief drain. 170 independently projected native proof screenshots, 55 consecutive full camera projections; 427,584 bytes headroom. [Native proof](proof/v0.144/).
- **v0.145:** Sia locomotion is the user priority; source-registered stride anchor, measured source deck-relative feet, fitted stride speed, real launch, non-skipped compact pass and planted jump/landing/resume. Continuous actual both-facing native movement plus original combat/retry controls verified. [Native proof](proof/v0.145/). **Next:** evaluate remaining Sia movement/attack transitions before optional source-confirmed left arena. No World 2 until user satisfied and footage received.
- **v0.146:** original visible directional tuck F753, six registered source exposures, 1,317 exact RGB555 pixels, camera-gated hidden upper portion, 212 real source-projected screenshot captures. Genuine native controls and combat preserved. [Real native proof](proof/v0.146/). **Next:** investigate source jump height/cadence and other movement transitions. No new world or wider arena before Sia movement is satisfactory.
- **v0.147:** measured source trajectories, fitted native jump: both actual facing directions 53 refreshes vs 45–47 observed, source fit RMS 14.03 → 3.46 px; genuine dodge/contact/win/loss/Continue. [Real native proof](proof/v0.147/). **Next:** review further Sia movement/attack poses and hand contact; wider arena and World 2 remain postponed until source evidence and user satisfaction.
- **v0.148:** six original source grounded attack roots y117–119 and matching visible strike-box positions; actual both-facing planted contacts, 164 exact boot-row pixels and real 62px short-kick miss/long spin hit. [Real native proof](proof/v0.148/). **Next:** review further Sia movement/attack poses and source contact transitions, no new World 2 areas until footage and satisfaction.
- **v0.149:** two original kick cycles establish fitted 6/2/6px horizontal source root shifts while preserving logical player x and active contact. Actual both-facing native source-projected captures. [Real native proof](proof/v0.149/). **Next:** two further original sword windup/initial slash cels recovered as research; refine source masks and actual attack chronology.
- **Prior milestone (v0.156):** 19 source-confirmed Sia edge pixels, stable exposed-world registration, 64 actual both-facing direct captures and 26 historical frames plus six Bayou chain frames; complete cartridge otherwise byte-identical. Genuine scenery retained. [Native proof](proof/v0.156/). Next: further source-checked edge/visual cleanup and ordinary airborne transitions.
- **Previous milestone (v0.155):** Level 1 original ordinary eight-pose cadence, exact source palette and ground roots, blocked-motion idle/reversal, independent prior-save and opening-frame proof. All four World 1 levels have source-measured ordinary running. [Native proof](proof/v0.155/). Next: focused audit of remaining ordinary movement transitions against supplied footage, then World 2 source intake.
- **Previous milestone (v0.154):** Mountain Tops ordinary Sia eight-phase native stride, 54 fitted refreshes, passive cable sole test, 16 exact source palette projections and 38 old/new captures; all 22 campaign saves unchanged. [Native proof](proof/v0.154/). Next: Level 1 source-specific ordinary stride and movement transitions.
- **Previous milestone (v0.153):** Bayou ordinary Sia source-measured eight-phase native stride, 56 fitted refreshes, passive raft test, exact 16 source palette projections, 17 old/new proof pairs and full-clear save unchanged. [Native proof](proof/v0.153/). Next: Mountain Tops and Level 1 source-specific ordinary stride and transitions.
- **Previous milestone (v0.152):** Marine Village ordinary Sia’s source-measured eight-phase native stride. Four recovered cels, movement-local 54-refresh timer, both orientations, exact actual source palette and ground roots, 62 old/new native frame projections. [Real native proof](proof/v0.152/). Next: validate ordinary running source evidence across earlier worlds and remaining transitions.
- **Previous milestone (v0.151):** independently source-registered ground sword horizontal offsets and actual active contact alignment. Both facings, exact boot placement, no physical drift. [Real native proof](proof/v0.151/). Next: evaluate remaining source-specific Sia movement/attack transitions before requesting World 2 evidence.
- **Previous milestone (v0.150):** original visible ground sword windup and first slash, two repeated source sword cycles, 34 native refreshes in both directions. Original source color and exact callback proof, actual source-visible contact, no phantom hits. [Real native proof](proof/v0.150/). **Next:** review further source motion and attack transitions before widening arena/World 2.
- **Audio:** the existing native Chief encounter repeats a 21.564697-second passage of the supplied mixed recording with separately triggered hit cues. This is not an isolated or complete soundtrack. Later source-supported audio, environmental effects and event triggers remain to be verified; missing protected music is not reconstructed or sourced independently.
- **Remaining:** later stages and final ending, source-specific animation/collision refinements, soundtrack coverage and physical GBA testing. This is an unofficial AI-assisted reconstruction, not the recovered original ROM.

## v0.79 — Marine Village interactive opening pilot (work in progress)

**Historical verified coverage (v0.114):** title, introduction and supplied World 1 Levels 1–4 are reconstructed through their source-supported results in native GBA gameplay. The entire game remains WIP; the following level requires its footage and further lossless cartridge-space recovery. [Current native proof](proof/v0.114/). Earlier milestones below retain historical scope.

- The genuine Mountain Tops result now advances with normal controller input into the original-style Marine Village map: previous result values come from the earned native save, followed by 17 recovered source cursor/zoom pages, actual loading timing and the original source entry dialogue. The earlier stage frame is unwound before the new stage begins.
- The observed first fixed-camera shore/dock is now playable with the original source-derived Sia poses, companion movement, source archer and bow cels, actual independent arrow flight, sloping board collision, jump/sword, health damage, defeat/prone animation and life/retry. Four water frames use the actual stationary-camera source exposures; no actors are baked into the background. Hidden actor/recording-overlay pixels are fitted from nearby source exposures.
- A continuous 77,184-sample / 4.71-second mixed excerpt was converted from the supplied entry footage, with earlier same-game source sword/hit/landing cues reused. No missing music was reconstructed. Original independent audio stems remain unavailable.
- Authenticated Marine journal uses six disjoint 80-byte banks at 0xE00–0xFDF. Real native controller progression, aerial landing, two actual sword hits, persisted defeat, fatal contact/single life debit and cold reopening are verified. Slot 3 isolation is exercised using a relocated genuine prior-result fixture (not a full third-file campaign replay); both Marine banks and all older and other-slot SRAM are checked, plus the same journal's host sentinel/CRC fallback test.
- ROM SHA-256 `54aaf0864462dc73a192253f311986774d0a9c2f571aab94112b823f311838a1`; unpadded 31,746,000 bytes, 1,808,432 bytes free. [Actual native mGBA proof](proof/v0.79/).
- Next: extend the real horizontal scrolling, actual adjacent hut/mace guard and moving rowboat, first source gem and plant/rope/environmental animation. Only the initial visible fixed-camera dock is currently playable; no later Marine route or unseen boss/results are claimed. Physical GBA verification pending.



## v0.82 — Source water registration and guard animation (work in progress)

- The lower 12 native water rows now use a 328-pixel near-world atlas, so source dock shadows follow full-speed near scenery rather than the old half-speed repeated strip. Four independent actual source phases retain the exact original first 240 indexed pixels and recover the newly visible hut region from stationary-camera source F542/F546/F550/F552. All seven held-out source poses improve (mean RGB MAE about 6.03 → 3.14). No fake motion is added to static source props.
- Added source-cropped guard anticipation F526, extended weapon pose F542, and actual white hit form F550. Native animation uses the existing combat timing and independent damage/defeat states, and a previously unused duplicate palette slot supplies true white without changing prior scenery or sprite pixels. All three native cels match their expected visible pixels; water reaches native median RGB MAE 0.97, with 43/43 near and far scroll steps and 857 grounded contacts. Existing collision/save/audio unchanged.
- The user requested animation accuracy across all stages, including living backgrounds rather than static scenes. [Cross-level animation checklist](ANIMATION-QUALITY.md), [continuing visual QA](VISUAL-QUALITY.md) and [actual native motion proof](proof/v0.82/) record the current scope and remaining work. ROM SHA-256 `9774ede6fff5eaef764f56b3e49ff9fe0edb11fb8858c16d54de140646e06e22`, 32,943,540 bytes unpadded / 610,892 bytes headroom. The real moving boat and remaining route are not implemented yet; continue visible artifact and missing animation refinement. Physical GBA verification pending.


## v0.81 — Cross-level capture-overlay and seam cleanup (work in progress)

- The user requested cleanup before further gameplay reconstruction, including previous stages and all future footage. Reviewed native level/menu/intro captures against all four private supplied recordings. Title/menu dark fringe and a stray glyph, a visibly smeared night-sky sequence (56 intro frames), the one-pixel transparent Level 1 terrace seam (38 pixels), five reflected Bayou far scenery banks, the Mountain Tops opening dialogue header, and the complete 45-page Marine opening header/stamp area were refined. Visible unmasked source pixels and genuine in-game white effects are retained; permanently obscured pixels remain fitted rather than exact originals.
- Visual-only indexed patch, independent mask/outside-region SHA audit and exact linked runtime asset checks. Intro changes confined to the specified scene, full 3,226-frame native timing and original PCM retained; 23 audio files are byte-identical. Game code, collision, saves and progression unchanged.
- [Real native before/after proof](proof/v0.81/) and [continuing visual QA checklist](VISUAL-QUALITY.md). ROM SHA-256 `af514d98497ac69355c1873730320c63655ebc2e297694a52e7b338097dcbfee`, 32,919,276 bytes unpadded / 635,156 bytes cartridge headroom. Native mGBA, not physical hardware. Some permanently occluded textures still require further source-led polish. No additional Marine route or boat implemented in this cleanup release.


## v0.78 — Marine Village source received and lossless cartridge preparation (WIP)

- New World 1 Level 4 source is verified: 4,564 frames, 152.137143 seconds. Initial sparse review found the final confrontation and fade; dense v0.114 review later confirmed the two dialogue pages, original victory and actual Level 4 results. No actual boss fight or next level is shown.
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

## v0.75 checkpoint — source-matched Level 3 sound (WIP)

- One continuous 65,948-sample source excerpt from actual quiet lower cave lift F7035–7156; source boundary waveform correlation 0.902. Original mixed source only, not a reconstructed soundtrack.
- Actual non-contact sword sample from F4806–4811, repeated waveform matched 37 of 41 other candidate slash-event windows; several correlations above 0.94. Native 2,624-sample cue on real button edge, no repeated triggers while held or phantom damage/save changes. Prior source gem/checkpoint cues independently corroborated; other effects not all isolated.
- ROM SHA-256 `72efd97089f599a5dcd0d4514107111eb253651b67a18bbca3aaf180fea207bd`; unpadded 31,769,420 bytes, 1,785,012 bytes free. [Actual mGBA proof](proof/v0.75/).
- Remaining final visual transitions and chronological source audit pending.

## v0.74 checkpoint — source-observed far cloud and cliff layer (WIP)

- 109 registered exterior video poses; 55 training observations, 53 usable held-out poses. 92,215 confidently measured pixels; correction of 23,363 native indexed pixels, weighted RGB MAE 9.874 → 7.514 after original palette quantization. No change outside selected positions.
- Actual 16 native cable route captures show corrected camera-relative far layer; final landing, results, reverse traversal, fall, retry and cold save remain intact. The original source frames and mixed recording remain private.
- ROM SHA-256 `9753066c514d70b79a3f8e39c68c8185e1cd186b3fc85403b37a4cff3c9c39bc`; unpadded 31,832,620 bytes, 1,721,812 bytes free. [Actual mGBA proof](proof/v0.74/).
- Final chronological animation and audio trigger audit remains pending; no claim of completion or original internal code.

## v0.73 checkpoint — native source spatial fog (WIP)

- [x] Independent lower cloud scroll with source alpha fit, smooth local 15-bit background palette and preserved terrain.
- [x] Real mGBA lower ladder, moving boards, enemies, backtracking and cold save; original routes remain available.
- [ ] Final source audiovisual and chronological coverage audit before inviting Level 4 footage.

## v0.72 checkpoint — Mountain Tops final source-detail audit (WIP)

- [x] Lower cave, two moving boards, independent sword guard and archer, heart, reverse ledge, source Continue and checkpoint recovery from v0.71.
- [x] Same source nest bird follows the tenth ladder and dives at the lower lift; real contact, hit flash, retreat and separate controller evasion.
- [x] Actual distinct lower sword guard gait, ready/white hit, settling/prone and source-timed disappearance; persistent enemy defeat.
- [x] Longer exact supplied source audio passage, native wrap and event timing; source mixed stems limitations documented.
- [ ] Complete remaining spatial fog and environmental presentation audit, full source audio/event review, native QA and final Level 3 source-supported sign-off before requesting Level 4.

## v0.70 checkpoint — Mountain Tops alternate branch and original Continue (WIP)

- [x] Early source upper board/whip/archer route, two independent gems, native reverse ledge catch and first ladder return, real combat and cold retry.
- [x] Original illustrated Continue? source countdown, four actual acceptance cels, supplied source audio and map/zoom. Previous clears and native Mountain Tops main route results retained.
- [ ] Full-footage review found additional visible lower cave branch F6620–7360. Reconstruct before declaring Level3 source-supported complete. [Level 3 roadmap](LEVEL-3-ROADMAP.md).

## v0.69 checkpoint — Mountain Tops main source route reaches results (WIP)

- [x] All three ending moving cables, all three remaining observed source gems, source final landing/victory and native variable results with frozen cold save.
- [x] Actual reverse traversal, life loss and own checkpoint rollback, verified source result cue and native gameplay proof. 23 collected gems/four skulls in the tested route; exact original internals and occluded source areas remain fitted.
- [ ] Earlier alternate Mountain Tops branch and final visual/animation/audio QA before declaring Level 3 complete. [Level 3 roadmap](LEVEL-3-ROADMAP.md).

## v0.47 checkpoint — Mountain Tops opening WIP

- [x] Actual earned Bayou result → Island/Mountain Tops interactive map, loading and four source dialogues → native controllable opening.
- [x] Independently registered source cliff/far mountain, source first two ladders, lower bank and first gem, reverse route, source bird fight/hurt/collapse, real fall/life loss/Game Over/Continue and cold persistent Level 3 state; previous levels/slots preserved.
- [ ] Next source route after the first nest: lower cliff, additional enemies and narrow platforms, map zoom and source animation/foot-contact/foley polish; preserve native real game and verified prior progress. No claim of unseen original rules.
- [ ] Full Mountain Tops route, actual results and alternate route QA before next footage.

## v0.46 checkpoint — WIP

- [x] Verified and indexed the entire user-supplied Level 3 source. [Mountain Tops roadmap](LEVEL-3-ROADMAP.md).
- [x] Lossless Level 1 sky panorama packing, independent GC and aligned retained SRAM marker; 8,925,772 bytes free. Prior native scenes and full gameplay/audio/save regressions pass.
- [ ] Actual playable transition and first Level 3 route from earned Bayou results; no invented unseen content.

## v0.45 checkpoint — Level 2 source-supported route complete; full game WIP

- [x] Actual source Island and Bayou map selection, source loading and four dialogues; only supported destination selectable.
- [x] Source final ledge catch/pull-up, optional high green gem (25th), high/lower green guards, final stone thrower and independently timed rock, final plank/grass bank, source victory and native dynamic results.
- [x] True 24-gem recorded route from earned Level 1 save through 15 linked native controller tests, 6,731 active recorded frames / 01:52, rating 89; genuine miss-one rating 88 and optional 25 score 90; cold result exact.
- [x] v6 two-bank timer/clear CRC, older journal fallback, separate three slots; HP0, real falls, Game Over/Continue, both Level1 variants, actual native source audio maps/results. Native mGBA screenshots, no video-only playback.
- [ ] Full game's later levels: await **World 1 Level 3 footage**, preferably map selection through result transition. Cartridge has only 366,868 bytes free; optimize packed source assets before extended stage development. Original-obscured pixels/audio stems and exact internal rules remain uncertain, no claim of perfect original code or physical hardware testing.

## v0.44 checkpoint — WIP

- [x] Actual 21st–24th source-route gems, five lilies and one raft, true world heart, native forward/backtracking and cold saves. Source still shows one green gem above the ledge; 24 is observed finishing count, not confirmed total.
- [x] Real last-lily water fall, exactly one life debit, fitted local retry and cold preservation of all 24 gems and earned state.
- [x] Original HUD 23/24 and source position, actual later upper-camera hut art; shared native source renderer, scoped fast ROM waitstate, reserved stack margin; prior source frames unchanged outside HUD correction.
- [x] Earlier native fatal HP0, Game Over/Continue, exact source statue reload, source route segments, both genuine Level1 clears and three independent slots tested.
- [ ] Source upper ledge grab/pull-up, actual green guards high and low, optional high gem, lower final plank and stone thrower, source victory and native dynamic results.
- [ ] Persist active gameplay time in versioned journal, label legacy partial time, actual 24- and miss-one finishes/score verification and cold results; full route, remaining audio/visual and lifecycle QA. Level3 only once Level2 source-supported route is complete.

## v0.43 checkpoint — WIP

- [x] Actual next plank, lower skull 4, second blue world orb and full gauge, independently active ground thrower and whip guard, source hut bank, gems 19–20, native backtracking and cold saves.
- [x] Source observed life portrait at 20 gems; fitted one-time extra life, proven ordinary gameplay 2→3. Preserve earned progress and refill.
- [x] New encounter fatal HP0, instant white hit flash and empty heart, fade, pending-death reset, two water falls, real interactive Game Over/Continue and cold saves, correct slot and all earned state.
- [x] Genuine previous Level2 routes and both 21- and 22-gem Level1 clears plus three file slots tested; alternate all22 route uses learned Water to safely avoid legitimate fatal dark-boar contact.
- [ ] Source lily/raft route, world heart, gems 21–24, raised platform green guards, final source stone thrower and original results screen with real score/timer.
- [ ] Polish source scenery seams, source audio triggers, end-to-end/alternate route and lifecycle QA; Level3 only after completed Level2.

## v0.42 checkpoint — WIP

- [x] Actual drifting raft, source heart, source lily, gems 17–18; native forward and reverse platform traversal and cold saves.
- [x] Source-confirmed second-boat fall: portrait ×2, actual loading screen, one-life loss, statue retry; live and power-reset paths preserve earned state exactly.
- [x] Retain prior source stages, previous v5/v4 journal and other save files. Source original rollback differs deliberately from retained progress.
- [ ] Next source walkway, skull, blue orb and gems 19–24; continue source scenery seams and exact combat/audio fidelity.
- [ ] Actual Level 2 results, full route and all slot/lifecycle QA. Level 3 footage only after source-supported Level 2 completion.

## v0.41 checkpoint — WIP

- [x] Actual source ground walkway, stone thrower projectiles and independently animated tentacle; damage and defeat.
- [x] Expanded v5 two-bank checksummed slot journal; legacy v4 retained and earlier v2/v3 migration verified; torn/corrupted bank fallback.
- [x] Two source boats, overhead stone thrower, gem 15/16, native landing, backtrack, fall/one-life retry and cold save.
- [ ] Next source lily/platform route, real heart visible ahead, gems 17–24.
- [ ] Actual Level 2 results, remaining source actor/audio/graphics fidelity and final lifecycle/three-slot QA.
- [ ] Level 3 footage only after source-supported Level 2 completion.

## v0.40 checkpoint — WIP

- [x] Actual source sparkle, stone statue and flash, fitted consistent safe retry with persistence/no repeat.
- [x] Source descending and reverse slope grounded contact, new source whip guard and lower skull, real damage, defeat, cold reload.
- [x] Gems 13–14, original lower perch and ground board; actual green guard contact/combat, backtrack from ground to perch.
- [x] Lossless v39 bank trim, exact indexed camera hash and native before/after screenshots; additional source scenery with foreground/far independent.
- [ ] Next source ground walkway, enemy aftermath, obstacles, source pickups and 15–24 gems.
- [ ] Complete source Level2 results, additional animation and sound cue refinement, final lifecycle and save QA; expanded save journal for new persistent actors.
- [ ] Level 3 footage only after source-supported Level 2 completion.

## v0.39 checkpoint — WIP

- [x] Source flying creature own flight, retreat and contact damage; preserve retreat state.
- [x] Actual supplied charge orb small/medium/full phases and central bead visual; real charged release, weak alternative and spent bead persist.
- [x] Second overhead rope traversable in both directions, genuine source descend-catch and upward release back to first branch.
- [x] Gems 11 and 12 (12/24), new long board landing and cold reload.
- [x] Native damage, life debit, retry, Level1 21-gem/three-slot and previous ladder/rope regressions; v4 journal with earlier save migration.
- [ ] Source checkpoint flash, sloping long bridge and next guard, additional gem positions.
- [ ] Final 24-gem results and complete source Level2 route, more animation, audio cues, source-obscured background refinement. Preserve source evidence and cartridge headroom.
- [ ] Level 3 footage only after source-supported Level 2 completion.

## v0.38 checkpoint — WIP

- [x] First overhead rope traversable both ways; normal jump + Up catch, stationary grip, release to next board.
- [x] Gems 9 and 10; native gem counter displays 10 without overflow.
- [x] Source skull creature contact damage, sword defeat, two-phase source-colored flash and skull count 2; save/reopen preserves defeat and pickups.
- [x] Mid-rope fall and life debit, retry; prior route and slots retained.
- [ ] Refine extra hanging animation cels, source-obscured upper foliage, exact timing and new sound cues.
- [ ] Next source flying creature, spell/charge, second overhead rope, gems 11–12 and next board.
- [ ] Remaining Level 2 route and 24-gem results; then request Level 3 footage.

# Lady Sia 2: Sword of Sia — reconstruction roadmap

**Checkpoint: v0.27 — Level 1 source-supported complete | native Game Boy Advance | 27 December 2026**

Goal: a faithful, independently playable native GBA recreation, from title to ending, with source-derived graphics and animations, original supplied sound, responsive controls, complete progression and no recording overlays or arbitrary artwork. This roadmap is a living checklist: update it after each tested milestone and include the next objective in every progress report.

Historical unchecked items below are superseded where v0.27 final audit documents completion or unavailable reference.

Status: **Verified** = implemented and exercised; **Partial** = demonstrable but incomplete or approximate; **Pending** = not yet implemented; **Reference needed** = not shown or identifiable from present footage.

## v0.27 final Level 1 release gate — passed
- [x] Actual source lower-altitude volcano restored, with measured camera placement.
- [x] Opening and bridge trees animate with 10 and 7 actual source cels, fixed original trunk/ground anchors.
- [x] Actual grounded sword wind-up restored; repeated recorded cue extracted, independently held-out validation and native playback verified.
- [x] Scene-by-scene footage coverage and release audit completed; see LEVEL-1-FINAL-AUDIT.md. Ten fresh-file native routes and optional 21-gem path, intro, three slots, dialogue, audio, contact and renderer QA pass.
- [x] Remaining source limitations documented: unseen Air/Fire spell effects and companion Carry behavior, occluded pixels, exact original physics/scoring, clean soundtrack/SFX stems and hardware validation.
- [ ] **Next source:** request Level 2 video, ideally including transition from Level 1 results. Do not invent further content.

## v0.26 verified milestone
- [x] Actual original early Water swirls at 257.0667/257.1333 seconds; phase alignment from source dim and cast.
- [x] Original recorded identifiable Water chirp extracted (not verified isolated original stem); actual paired mGBA PCM matched 0.981795 and one cue start, while background music is uninterrupted.
- [x] Full native fresh-file linked route, all 22 gems and saved results; alternate 21-gem/19-defeat route with learned Water command and cold save; three files, full intro, 20 dialogue pages, mute, audio wrap and checkpoint cue confirmed.
- [ ] Final release audit: map every identifiable source scene/action against current native behavior; fix remaining source-supported material gaps in visual art, actions or foley. Keep evidence for guesses/occluded regions and distinguish unavailable original stems & exact original code from implemented footage-derived content. User requested automatic continuation until Level 1 is ready, then and only then ask for Level 2.

## v0.25 verified milestone and Level 1 release gate
- [x] Re-registered source cloud texture across 85 final-area exposures and 86 additional source frames. Replaced previous panorama's foreground ghost artifacts; cropped/occluded regions documented as source-based estimates.
- [x] Source-measured cloud drift: 0.506 camera displacement fraction, 29.886 pixels per second independent motion, native half-camera/30 pixels per second. Fixed-camera motion verified.
- [x] Ten linked native routes from fresh file through 22 gems, all four skull pickups, 20 defeated enemies, Level 1 results and cold save.
- [x] Shorter repeating source panorama reduced unpadded ROM use by 5,376,076 bytes; 7,934,888 bytes available for later content.
- [ ] Remaining release gate: inspect all visible action transitions, in particular early Water cast at 256.733–257.2s and source-identifiable chirp around 257.02–257.28s. Map actual sound where separable; do not generate missing original sound or music. Recheck actor/terrain edges, menu/intro, alternate completion, three-slot save, checkpoint and audio tests using latest exact build.
- [ ] Document irrecoverable source uncertainties explicitly. Only when all source-supported implementation and quality gates pass, ask user for Level 2 video. Continue in the meantime without requiring another proceed.

## v0.24 verified milestone
- [x] Improved source-sampled sky quantization: stable 4×4 dither, 54.36% lower local average RGB error against the existing source panorama; original palette unchanged.
- [x] Removed rectangular distant ridge overlay; source stone/cloud silhouette uses independent slower scroll, enters from below and keeps crop bottom outside frame.
- [x] All nine native linked routes passed; 22 gems, four skulls, final guard, results and cold reopening. Actual mGBA gameplay preview captured.
- [ ] Next: further visible terrain/cloud seam and animation fidelity against source footage, then remaining source-supported audio event isolation. Later levels require the next recording.

## 1. Current verified checkpoint

- [x] Native GBA ROM boots in mGBA, with raw ARM7TDMI source and reproducible build.
- [x] Title and Play menu accessible; intro plays 3,226 source frames with synchronized supplied audio; Start skips correctly.
- [x] Actual controller-driven opening area, ladder, bridge, first cliff crossing, spike crawl, five green gems, first humanoid guard, sword defeat and upper ladder ascent.
- [x] Source-derived player, gem, bird, crawl and guard poses; independently moving actors.
- [x] Recorder branding and black mask remnants removed from delivered images and video.
- [x] Prior build preserved; tested ROM, gameplay capture and source archive delivered.
- [ ] Whole game: **not complete**. Current playable World 1 Level 1 reaches the actual supplied 6:08 results (22 gems and four distinct skull pickups, last enemies and victory). The next video is needed to continue the next area; whole game not complete. The clip ends at the World 1 Level 1 results, not the game's ending. Video position is not a percentage of the total game.

## v0.5 verified additions

- [x] Source title animation and actual source main menu, with moving green cursor.
- [x] Interactive Play, three independent SRAM file slots, Continue, New Game with overwrite confirmation, Pause, Save and Quit, Options (audio and intro toggles, controls), Credits (original production attribution).
- [x] Real battery save round-trip for three independent slots, plus seven gems and three defeated enemies retained on cold reopening. Save data is checksummed and journaled; prior saves are preserved during a write.
- [x] Entire clip inspected for the exact loading screen: only one verified match at 107.200–110.067 seconds (86 source frames). The natural black screen with source "Please wait" glyphs appears before Level 1, not between its continuous platforms. Full intro preserves it; skip/Continue uses the native 171-refresh version. Future area boundaries use this same transition where the footage establishes it.
- [x] Continue the upper shelf, second guard, original bridge, rocky rise and mace guard to approximately 2:31 of the source. Seven green gems; deliberate missed sixth gem recovered by moving backward across the same bridge, with no reset of the seventh gem or first/second guard.
- [x] Supplied title/menu audio excerpt plays using native Direct Sound; audio toggle verified against actual emulator output. This is a mixed source excerpt, not a confirmed isolated original loop.
- [x] Full original intro test still displays 3,226 source frames, with zero late frames; no duplicate loading screen.

**User-directed rule:** finish World 1 Level 1 through its actual results before asking for the next video. Preserve reversible traversal for missed items. Future distinct areas must support safe return and retain pickups, checkpoint/defeated-enemy state and independent save slots. The original source only confirms the Level 1 arrival loading screen; any reverse/Continue functionality is an intentional replayability enhancement.

## v0.6 verified additions

- [x] Refined alpha masks to remove stray blue/white sky and pale terrain halos from Sia and enemies; preserved real white source dialogue, hit effects, cloud detail and the white/pink energy ball. Removed adjacent white cloud from heart HUD. Replaced artificial banded sky with actual unoccupied source cloud imagery, and repaired cut-off wall using later exposed original rock pixels.
- [x] Player source animation now uses four walk/run poses, two airborne poses, two source sword swing poses, a source charge stance, two crawl poses and an existing climb/idle pose. Remaining cycle frames and transitions are **partial** (see detailed animation checklist below).
- [x] All five readable source energy-ball dialogue pages at 2:31.7–2:34; interactively advance with A or B. Hold B, aim with D-pad, release to launch; verified source-style small charge glow, full ball, impact, energy usage. Timings and resource rules inferred from footage.
- [x] Added source heart and blue pickups in previous clearing, heart and energy HUD, internal health and energy values, 8th gem, next two platform gaps, landing guard, wood bridge guard and right ledge (source ~2:43).
- [x] First native gameplay audio pass: source-only 20.1143s provisional BGM excerpt loop from recorded repeated passages; separate Direct Sound B event residuals based on observed energy-ball release and gem pickup. Background leakage remains possible; original complete soundtrack and isolated effects are not verified. Actual emulator gameplay audio RMS 2008, peak 20544, 0 clipped fraction during last 10s.
- [x] Normal route test, bidirectional earlier bridge, eight gems, five defeated guards, actual Save & Quit and cold reopen with health 4, energy 4, tutorial complete, state retained. Real v0.5 save also loaded with seven gems and compatible energy defaults. Previous slots and menu preserved.

## Animation checklist — maintain for every milestone

### Sia/player
- [x] Idle baseline source pose.
- [x] Four distinct original walk/run source poses, cycled during movement.
- [x] Rising and descending airborne source poses.
- [x] Two captured sword-swing frames, including the original green crescent.
- [x] Two crawl poses, one conventional ladder pose, real right-lip hang and two pull-up stages, one hold/charge posture, and source upward ladder sword pose.
- [x] Small and full source energy glow, release movement, pink impact/spark, source HUD change.
- [ ] Full idle breathing/blink cycle and transitions between idle and locomotion.
- [ ] Remaining source walk/run frames, acceleration/deceleration, turn and stop timing.
- [ ] Full jump takeoff, rise, apex, fall, landing, ledge catch and climb cycles, including facing and pivot consistency.
- [ ] Full sword windup/contact/recovery and direction variants, charge growth, overhead/angled shots where visible.
- [x] Six captured original climb/climb-over frames now cycle by height and top contact; tiptoe and source spell cast pose.
- [ ] Crawl entry/exit, additional damage recoil, invulnerability/hit flash, death and recovery, as shown.
- [ ] All later player powers/actions only if present in footage.

### Enemies, NPCs and objects
- [x] Identified early bird rest and two wing poses, eleven humanoid encounters using captured idle/raised/fallen poses; one additional captured patrol run pose.
- [x] Real lever off/on source sprite states and source spike removal, source dialogue and bird flight on upper island.
- [ ] Full guard and mace patrol gait/turn/attack/windup/contact/damage/recovery/death animations, correct facing (not static poses alone).
- [x] Independent actor renderer keeps visible enemy states, corpses, birds and statue together; observed boar gait/corpse.
- [ ] All remaining enemy and NPC idle/movement/reaction/interaction animation cycles.
- [x] Two captured winged skull poses, source white contact flash, checkpoint sparkles and statue; heart and blue pickup visuals.
- [ ] Remaining pickup/projectile/obstacle animations, environmental animation and future bosses, with source frame timing.
- [ ] Audit every source animation at native 240×160 for edge halos, white remnants, malformed outlines, palette accuracy, sprite anchor and missing frame. Preserve authentic white highlights/glows and do not invent missing frames.

## v0.7 verified additions

- [x] Actual source ledge-grab, hanging and two pull-up stages from the footage at 2:45.3–2:45.5; interactive leap, catch, hold Up/Left/A to pull up. Both the hanging island and upper lever shelf work. Original ladder/grab and all prior movement retained.
- [x] Recovered diagonal wooden bridge, small upper island, original purple crawl corridor, lever plateau, and two additional source guards. Source-derived landscape and captured lever off/on states; the original spikes remain a separate removable world element.
- [x] Source lever tutorial at 2:56.3–2:56.8 (two dialogue pages). Verified thorns block and hit before switch, the working Up-trigger lever removes them, and the player can drop back, crawl through and reverse across the cleared passage.
- [x] Ninth and tenth gems, additional bird reaction and patrol pose, seven defeated guards in the combined route; continued to the next ladder near 3:08. Genuine v0.6 SRAM used, then saved and cold-reopened with ten gems, new guards, activated lever and resources retained. Previous route regression passed from New Game.
- [x] Added provisional contact and landing source residual sound triggers using captured audio. The standalone sword swing could not be isolated (tested windows had zero difference residual), so it remains pending rather than invented. Existing recorded excerpt loop and orb/gem audio unchanged in purpose; audio remains provisional.
- [x] Cleaned isolated sky specks and removed a source guard baked into the lower ladder medoid, using real unoccupied ladder pixels from 3:09.5.

## v0.8 verified additions

- [x] Upper ladder, downward/upward movement, source upward sword slash, two additional guards and their captured reaction/flash.
- [x] Original-source floating skull islands, blue and heart pickups, gems 11–14 and first winged skull. Source collision is reconstructed, not recovered.
- [x] Source checkpoint tutorial at 3:24–3:26, actual white sparkles, flash and statue. Checkpoint activation persists; original death is unshown, so falling/restart and health behavior are inferred.
- [x] Reversible route to the previous lever shelf and crawl corridor. Ordinary fall restart at the checkpoint kept 14 gems, one skull, resource and defeated state; cold battery reopen independently passed.
- [x] Real previous v0.7 SRAM upgraded without RAM injection; earlier lever-route regression passed. Actual 32 MiB ROM, native mGBA frame-budget checks with zero overruns.
- [x] Source checkpoint audio isolation attempted; zero usable residual. No fabricated or silent checkpoint effect is played. Prior source excerpt and source event sounds retained.

## v0.9 verified additions

- [x] Source summit, connected ladder and lower drum chamber, two drums, source gate and both actual lever states, wooden bridge and far terrace.
- [x] Three source tiptoe tutorial pages at 3:28–3:30, L + direction movement, two captured original tiptoe poses.
- [x] Source drummer encounter, close/open gate, defeat drummer, switch, return to upper ladder, cross and defeat next mace opponent. Independent quiet crossing also tested (quiet detection and damage thresholds inferred).
- [x] Source contact calibration: five manually sampled original feet positions at 3:30, 3:39.2, 3:44, 3:45, 3:50; estimated deviations 0–2 native pixels from new floor values. Seven stance/motion source poses have anchors within two pixels of opaque foot extent.
- [x] Native movement tests: per-frame feet-to-ground equality on new surfaces, physical gate blocking, both room walls, bridge underside, ladder ascent/descent and reversible seams. Retained real v0.8 SRAM and validated independent cold reload and prior checkpoint regression.
- [x] Existing supplied-source audio retained; additional event isolation and music mapping remain pending.

## v0.10 verified additions — animation and environment

- [x] Replaced nearest-enemy renderer with independent world-coordinate actor slots; original enemy corpses and live actors remain together when visible. Native compact OBJ allocation and per-frame audits across new and earlier routes passed (no allocation failure).
- [x] Six additional original ladder/climb-over frames, including hand/foot movement and three top transitions; no static sliding ladder pose in ordinary climbing. Source idle alternate, boar gait/corpse, winged skull, bird takeoff, source water-cast pose and spirit/swirl/column sequence.
- [x] Source background parallax: 213 actual sampled frames, horizontal/vertical scroll and cloud movement while standing still; offsets estimated, not recovered. Source conifer three actual sway poses, anchored at trunk on new ladder shelf and matching checkpoint tree. More source environmental motion remains to audit (all future videos).
- [x] Source pedestal, 15th gem, actual five magic tutorial pages, water combo and visible source magic effect, two independently moving boars, tall ladder, heart and second skull. Air/fire effects pending source observation. Source magic hit/resource behavior is inferred.
- [x] Collision source contact samples and 739 new grounded gameplay frames checked. Tall ladder now climbs and descends without false checkpoint death. Genuine prior v0.9 save, route, cold save with 15 gems/two skulls; prior v0.9/v0.8 regressions passed.
- [x] Original-source audio already supplied retained. Standalone spell sound and other unisolated audio pending; no invented missing original tracks.
- [x] Source rock/HUD residue cleanup; no recording overlays in actual playable output.

## v0.11 verified additions

- [x] Source floating island route and two weapon-reaching guards, actual animated blue energy pickup (world x1997 is stationary despite camera pan; not a verified projectile). Source weapon windup, extended arm, stagger and upper fallen pose; first defeated guard falls away, source subsequent island empty.
- [x] 16th, 17th, 18th green gems, source lower and upper companion shelf, ladder and high bridge to next tall ladder (~5:10). Source deliberate ladder-area miss lands on lower boar terrace, reversible via prior ladder; previous ordinary-fall checkpoint regression still passes.
- [x] Original pink companion rest, three wing poses, source tutorial pages/portrait and R+L Attack/Carry instruction. Inferred approach/attack and independent flight implemented; original carry mechanics pending evidence, not claimed.
- [x] New original airborne sword slash, ground follow-through and skull dissolve. Dynamic sprite quadrants retain all opaque source pixels and compensate anchors. Independent live weapon + blue pickup + cast stress tested in actual mGBA pixels, no allocation failure. Earlier three actor-visibility route regressions passed.
- [x] Three held-out source foot contact samples 0–3 native pixels, per-frame new ground-contact checks and near-miss/cold save. Source conifer trunk offset measured within 2px/1px; canopy source motion and two-way camera pan. Actual distant source mountain/cloud strip moves separately from terrain, with prior cloud drift and tree motion retained.
- [x] Source recorder/HUD residue cleanup and exact reproducible native ROM. Previous supplied audio preserved; remaining unisolated source sound effects and music mapping pending.
- [x] Genuine v0.10 campaign save advanced normally to 18 gems/two skulls, both enemies defeated and companion active; cold-reopened.

## v0.12 verified additions

- [x] Optional descending ladder, source skull shelf, third skull, small bird island and gem19; climb/jump both ways without resetting collection.
- [x] Actual tall ladder and source broad upper plateau, independent mace guard, two-hit sword defeat and alternative Water path. Gem20 and genuine narrow wall ledge jump. Save & Quit and cold reopen with 20 gems, three pickups, defeated guard and companion.
- [x] Source lower shelf and wall registration including local correction; four held-out foot contact estimates 0–4 pixels. Manually traced skull counter glyphs remove pale rectangular source remnants. Exact unoccupied source rung art reused, rock and shelf from the supplied video. Sparse terrain retains prior palette and audio. No new soundtrack invented.
- [x] New high Water busy test initially exceeded VBlank; fixed by independently culling guard pose quadrants and allocating changing owl/guard sprites last. Actual native route and alternate Water path tested.
- [x] Lossless 32 MiB ROM budget preparation completed; source asset packing retained.

## v0.13 verified additions

- [x] Actual right wall guard poses from supplied source, independent bright projectile (trajectory inferred), first left lip to right lip to upper left lip and high plateau, source gem21.
- [x] Four fixed suspension anchors, six actual captured source sack shapes with 23 native pixels of vertical bottom variation. Independent phase cycles; body overlap costs a heart, source cord does not. Timed crossing and reverse timed crossing both verified with no loss of collectibles.
- [x] Fourth source skull, actual wood bridge and slope, three independent fleeing birds. Manually aligned source contact samples 2–5 pixels estimated. A genuine v0.12 save advanced to 21 gems and four skulls; cold reopened.
- [x] Crowded frames: exact quadrant culling, deferred tile/OAM DMA during VBlank, prior dense-scene path retained. Tested actual gameplay with independent actors; no new soundtrack or fabricated source sound.

## v0.14 verified additions — World 1 Level 1 completed

- [x] Actual final terrace with two tan boars, source conifer three independent poses, intermediate ledge and last green gem22, distinct dark boar, source skull sign, final floating island and helmeted guard. Actual source victory pose, original-style black results with dynamic numerals.
- [x] Native timer, actual gem count, four separate pickups, remaining resources, enemy defeat count and provisional additive Level Rating. Original skull-like results field mapping and formula unconfirmed; shown values use 5 points per skull pickup, without hard-coding the reference totals. Source labels, icons, source 0/2/3/5 digits retained; other glyphs authored to match.
- [x] Exact supplied results audio excerpt converted to native PCM. No externally fetched or recreated music.
- [x] Full New Game → results linked route (nine normal controller-driven stages, each next stage uses previous earned SRAM); 22 gems, four skulls, 20 defeats, 03:14, health1/energy3, rating46. Full intro separately verified all 3,226 frames, zero late frames; quick linked run used Start to skip intro.
- [x] Independent genuine v13 continuation cleared with all 22 gems and 4 pickups; alternative skipped last gem and produced dynamic result. Cold cleared-slot reopens identical saved results without duplicate reward. Actually created Files 2 and 3, preserved cleared File 1 and other slot bytes; earlier routes pass.
- [x] Final source contact estimates 1–6 native pixels; source conifer anchor within 1px/2px. Source result recorder UI removed. Native mGBA tested; hardware unverified.

## v0.15 verified additions — user-requested Level 1 polish

- [x] Actual tan boar art and falling pose extracted from supplied footage; keep dark boar distinct, facing follows patrol direction.
- [x] Two captured source Sia recoil poses with grounded hit and timed reverse sack crossing.
- [x] Source lower-corridor boot alignment: local +5 px render adjustment only, collision unchanged. Two held-out estimates 6/5 to 1/0 native pixels.
- [x] Final guard source idle, source-style white hit and grounded corpse composite from 364.600/364.900; no sinking through floor.
- [x] Open-hand source victory preparation, raised fist, source-measured 112-refresh ending, frozen earned time and no damage during victory.
- [x] Supplied-source contact sound now triggers on late defeats. Intro PCM unchanged. No recreated missing soundtrack.
- [x] 22-gem and alternate 21-gem results, cold reopen, three independent save slots; previously earned campaign stays compatible.

## v0.16 verified additions — scenery and animation fidelity

- [x] Re-registered upper sack chamber stone from source 342–349; restore visible serrated contours without baked cords or recorder elements.
- [x] Recover missing source overhead stone above tan boars (351.5–355.5), dangling slope/terrace roots, and remove pale horizontal patch joins. Eight held-out source-mask checks; previously absent ceiling now about 99% source-mask coverage. Hidden upper surface still inferred solid source stone.
- [x] Actual source airborne wind-up, full green slash arc and follow-through. Source landing pose and both independent tan boar impact star overlays verified in native gameplay.
- [x] Exact-build whole Level 1 linked ordinary route all nine stages passed; every earned SRAM byte-identical to earlier releases. Collision/save format unchanged. Cold reopens, alternative score, recoil/return, renderer and source intro/audio tested.

## 2. Next objectives — additional Level 1 polish or next source video

- [ ] **Next video (when the user is satisfied with Level 1):** continue from the World 1 Level 1 results only when the user supplies footage. Use established save/slot progression and measured source assets.
- [ ] **Environmental animation:** inspect each source section for tree and leaf motion, cloud/mountain scrolling, moving platforms, suspended hazards, animated props, effects and weather. Use observed source frames/pivots and measured relative motion rather than invented art. Source mountain layer now separately pans.
- [ ] **Player/enemy/companion:** preserve independent world actors; expand source combat, enemy attack timing, damage, climb/hang/crawl, magic and all visible companion actions. Source carry and air/fire effects require further evidence.
- [ ] **Collision monitoring for every clip:** held-out source feet/body/rung contacts, near misses, local geometry, full native per-frame contact and reversible traversal. Preserve checkpoint fall logic.
- [x] **Cartridge storage preparation:** lossless sparse terrain freed 2,630,220 ROM bytes, with 3,455,260 bytes unpadded headroom. All 30 compared native screenshots pixel-identical; busy Water and route/older regressions passed, no observed overrun. Same gameplay endpoint. New scenes still need per-frame stress checks.
- [ ] **Audio:** retain original supplied intro and source-only gameplay material, improve verified event triggers; standalone sword, companion, water and checkpoint sounds remain unisolated. No external or reconstructed missing music.
- [x] Finish Level 1 through actual results at 6:06–6:08 before requesting the next clip. Compute gameplay totals and time rather than hard-coding the example (03:35, 22 gems, skull-like field 20, rating 52). Keep pickup and defeat counters separate, and do not claim the skull-like results field mapping until verified.

## 3. Complete the supplied World 1 Level 1

- [x] 3:08–3:28: reconstructed first checkpoint route, upper ladder, skull islands, pickups, two guards, tutorial and next ascending bridge. Visual refinement remains.
- [x] 3:28–3:52: tiptoe tutorial, drummer and gate, ladder and next bridge, mace guard; native contact audit.
- [x] 3:52–4:25: pedestal/gem15, combo tutorial, water, boar terrace, tall ladder and second skull.
- [x] 3:56–4:13: source combo tutorial pages; water cast at 4:17–4:20. Air/fire effects pending.
- [x] 4:25–5:10: floating islands/energy pickup, weapon guards, pink companion and tutorial, 16th–18th gems, upper bridge and next ladder.
- [x] 5:10–5:27.5: optional skull branch, bird island, gems19–20, high ladder and mace guard, first cliff lip.
- [x] 5:27.5–5:51: wall jumps, right guard, gem21, four animated sacks, fourth skull and bridge/slope.
- [x] 5:51–6:06: last boars, tree, gem22, final guard and destination.
- [x] 6:06–6:08: actual victory transition and results, cleared state persisted.
- [x] 6:06–6:08: source results screen with computed real time, gems, provisional skull points, health/energy and rating. Original mapping still unverified; separate actual defeated-enemy count.
- [x] Linked ordinary New Game-to-results playthrough using only native inputs and real battery saves/reopens; source intro separately full tested. No debug jump or injected progression.
- [ ] Checkpoint death/retry, alternate movement, backtracking and collection tests.

## v0.17 — Level 1 sprite / HUD cleanup
- [x] Correct most identified terrain/white fringe on guard, boar and Sia cels; retain true white particles.
- [x] Native source glyphs reused for all 22 counter states, clean gem/meter/heart silhouettes; selected tutorial backdrop residue removed.
- [x] Re-test all nine linked gameplay routes, optional gem, three slots, intro/audio, source animations and reverse contact; native before/after screenshots.
- [ ] Remaining small edge artifacts (including skull HUD and sprite/effect contours), partly occluded lettering and dialog priority over actors.
- [ ] Next source ordinary guard strike and recovery cycles, then more Level 1 polish.
- [ ] Further level coverage only after additional footage is supplied.

## v0.18 — foreground UI and ordinary guard cycles
- [x] Actual pixel-precise dialogue priority over world actors; 20 pages and 121,134 opaque pixels audited in mGBA (1,988 prior differences, zero after).
- [x] Tightened skull outline and 1–4 source glyphs; recorder-hidden right half remains inferred.
- [x] Source guard anticipation/raise/strike/recovery visual phases, original timing engine and damage logic retained; native regular-input test observed all three distinct poses.
- [x] All nine linked gameplay tests, intro/audio, three slots, alternate collectible outcome, busy OBJ stress and reverse contact passed.
- [ ] Continue source glyph repair for partly obscured text, small remaining sprite edges and environmental source differences.
- [ ] Later areas require new footage, after Level 1 polish.

## v0.19 — original dialogue lettering
- [x] Improved 19 of 20 source dialogue overlays, restoring 2,970 observed glyph/outline pixels and removing 2,352 residual background pixels. Original masks refined from same-camera footage, no replacement font.
- [x] Verified actual native render of all 20 pages (121,752 opaque pixels, zero deviations above 12/255), including original button icons and restored Water punctuation. Native before/after sheet and gameplay video captured.
- [x] Nine linked tests from seven-gem save to 22-gem clear, save byte-identical to v0.18; full 3,226-frame intro and three battery save slots reverified.
- [ ] Next: review remaining character/FX fringe and scenery seams; improve animation edge contact and source audio event mapping. Do not invent missing sounds or mechanics.
- [ ] Next level only after the user supplies additional footage.

## v0.20 — source spell and actor refinement
- [x] Nine observed Water summoning effect cels (257.2–258.0667), preparation gesture from 256.8/257.0, rise/exit and the actual quiet gaps. Original HUD suppression during cast restored; counters return afterwards. Combat timing and controls unchanged.
- [x] Source silhouettes cleaned on Sia idle and wall guard, missing small star restored to the original white hit flash; 167 background pixels removed, 42 source star pixels restored.
- [x] Actual native nine-stage regression through results, 20 dialogue pages with zero renderer deviations above tolerance, simultaneous live opponent and pickup stress, upper guard Water alternative, full intro, independent save slots and cold reloads.
- [ ] Water target impact lies mostly beyond recording right edge. Current source-spirit approximation needs fully visible reference; no claim of pixel-exact original impact.
- [ ] Next: remaining terrain seams and animated scenery; review actual source foley and collision/animation contact. Later areas require new video.

## v0.21 — source terrain and scenery polish
- [x] Recovered exit-cliff root silhouette and overhead stone contour from original 362–363s views, removing false diagonal rock edge and restoring the original sky gaps. 4,219 changed pixels, 991 opacity additions, 320 removals; held-out source match improved from 2,672/3,315 to 3,287/3,315 at 362s and 1,896/2,692 to 2,559/2,692 at 363s (RGB tolerance 24).
- [x] Three source foliage poses at 355–355.33s, correctly registered to a fixed trunk; pale rock detached from the swaying sprite. Native three-pose test passed.
- [x] Nine linked actual mGBA routes to saved clear; objective totals and save bytes unchanged. 20 native dialogue pages tested, zero deviations. Collision and audio preserved.
- [ ] Next: investigate remaining cropped terrain/parallax seams and source event foley (timing, usable isolation, volume), and validate all animation contacts. Do not invent missing scenery or unshown music.
- [ ] Later areas still need user-provided video after Level 1 is approved.

## v0.22 — audio event playback
- [x] Actual original cue files independently audited; all five matched historical source-only extraction byte-for-byte, sword residual silent. Other residuals retain possible mixed music; no claim of recovered isolated stems.
- [x] Independent FIFO A music loop and FIFO B event deadlines. Original native bug cut a gem cue at the loop wrap. Normal gameplay/idle controls confirm one-shot gem and landing playback at two phases, full gem tail after wrap, no phantom *trigger* in the idle control. Embedded source effects may remain in the mixed background.
- [x] Priority/collision arbitration prevents incidental landing from replacing a collectible/impact. Actual first eight-gem controller route verified eight gem requests/starts, one orb, five impacts; two incidental landings suppressed and three preempted by impact.
- [x] Nine linked native regressions, cold clear and three slots; result totals unchanged. Existing source music and PCM bytes unchanged. Historical credits citation added to README.
- [ ] Next: improve source foley isolation and map actual additional events wherever recoverable (sword, checkpoint, Water, companion, etc.); review source animation/contact and remaining scenery. Do not invent missing original music or sounds.
- [ ] Later areas still need user-provided footage.

## v0.23 — checkpoint sound and flashing animation
- [x] Actual source checkpoint audio recovered as direct captured source event excerpt (206.18–206.94s). Repeated music correlation comparison: near 1.0 before activation, very low during distinctive event. This supports a source cue, not claim of separated stems.
- [x] Native activation flash re-timed from measured source luminance: rise, white hold, smooth fade across 40 ticks. Original visual trigger at 206.033–206.066s; audio about seven native ticks later.
- [x] Source cue audio triggers once, background output muted during cue without resetting clock. Actual normal-input mGBA capture verified 47 active frames, source waveform correlation 0.9641, no duplicate cue on checkpoint revisit, fall/respawn or cold reopening.
- [x] Nine linked actual native routes pass through saved Level 1 results. Earlier audio loop independence and three save slots remain verified.
- [ ] Source sword and Water repeat-flank matches inconclusive; companion, other effects and musical stems remain unverified. Next refine scenery seams, source animation/UI contacts and search further actual source cue windows. Later areas require new footage.

## 4. Visual assets and presentation

- [x] Animated title and interactive Options, Credits and three slots (new screens are source-inspired additions).
- [ ] Complete remaining source UI, dialogue, localization and original-style transitions.
- [ ] Finish original-style Sia animation coverage (idle, walks/runs, jumps/falls, landings, grabs, climbs, crawl, sword swings, damage and other visible actions); check pivots and facing.
- [ ] Extract every visible enemy/NPC/prop/pickup animation and interaction; frame-by-frame reference comparisons.
- [ ] Recover source tiles, scenery, trees, ropes, caves, slopes, and parallax layers at correct scale; improve palette, edges and scrolling, avoid distorted/abstract graphics.
- [x] Implement heart and blue pickups and corresponding HUD behavior from visible source; initial rules are inferred.
- [ ] Verify resource usage and HUD changes throughout the remaining source stage.
- [ ] Restore cutscene transitions and any visible interactive story logic; intro is currently faithful video-derived playback, not the recovered original scripting engine.
- [ ] Remove recorder elements from every new reference and verify both still frames and gameplay video. Document any permanently obscured pixels as inferred rather than verified.

## 5. Gameplay systems and accuracy

- [x] First interactive energy-ball charge/aim/release and resource use.
- [ ] Complete the movement, physics, ground/air/ladder/grab/crawl and slope behavior, using measured source timing rather than guesswork wherever observable.
- [ ] Enemy patrol/attacks, contact damage, sword hitboxes, defeated states, drops, health, deaths and retry rules.
- [ ] Item collection, counters, score/rating, hazards, checkpoints, tutorial prompts and level end.
- [x] Three independent native save slots, New Game/Continue, Options, and Save & Quit.
- [ ] Remaining progression/unlocks, genuine checkpoint behavior and level completion saving.
- [ ] Test normal and edge-case inputs, enemy interactions, alternate routes and restart persistence as applicable.

## 6. Music and sound — separate workstream, not postponed to final release

- [x] Original supplied mixed AAC audio demuxed without reencoding; intro portion converted to GBA PCM and timed against actual emulator output.
- [x] Native menu playback of an actual supplied excerpt with master mute.
- [ ] Catalogue the title/menu, intro, level, tutorial, checkpoint, result and eventual later tracks using actual supplied audio; mark time ranges and whether effects overlap.
- [ ] Identify and extract usable event sounds from the supplied audio: interface confirmation/navigation, movement/landing, pickups, sword, enemy hit/defeat, damage, hazard, checkpoint, dialogue effects and other sounds actually audible.
- [ ] Confirm each identifiable trigger against source video timestamps. Keep original mixed excerpts if clean individual sounds cannot be reliably isolated; request clean tracks or clips when necessary.
- [x] Native gameplay Direct Sound A/B, provisional captured excerpt loop, source event playback for orb and gem.
- [ ] Refine native GBA playback, loop boundaries where verified, separate audio channels/mixing, priority/volume and correct scene transitions. Avoid clipped samples, overlapping misleading effects, drift and unwanted recording noise.
- [ ] Verify menu, gameplay, events, silence/pauses, checkpoint and results audio against actual mGBA recordings. Preserve the supplied audio and use only user-provided original musical material; never invent missing original tracks.
- [ ] Later areas: additional footage or supplied original audio needed for unshown music and sound effects.

## 7. Beyond this footage — reference needed

- [ ] Obtain subsequent level footage and any clean alternate camera recordings only after Level 1 is complete, as requested.
- [ ] Reconstruct every additional stage, enemies, mechanics, boss encounters, progression, cutscenes, menus, music, sound effects and end sequence that the references establish.
- [ ] Complete a New Game-to-real-ending run. If a sequence is not in the supplied references, mark it unknown; do not present invented content as original.

## 8. Final quality and delivery

- [ ] Actual native GBA visual, controls, timing, audio and progression QA; compare screenshots and video at native scale and source timestamps.
- [ ] Complete regression run at each release, verify frame budget, memory, audio buffer/loop stability and reproducible build.
- [ ] Test on GBA hardware if available; clearly distinguish mGBA verification from physical hardware testing.
- [ ] Keep versions, source code, artwork provenance, audio sources, tests, changelog, ROM and real gameplay captures backed up.
- [ ] Final release only after all referenced content is playable and the remaining uncertainties are documented.

## Milestone report template (for every future update)

1. **Completed:** what was actually implemented and verified.
2. **Evidence:** screenshots/gameplay/audio from the running native ROM; test result.
3. **Still missing:** visuals, gameplay, audio, progression and QA gaps.
4. **Next to do:** specific prioritized milestone, source timestamp/range, success criteria.
5. **Current coverage:** exact verified endpoint in the supplied footage; do not invent a full-game completion percentage.
6. **Build:** ROM/source archive, version and preservation of previous checkpoint.

## v0.28 — World 1 Level 2 opening
See LEVEL-2-ROADMAP.md. New source received, all 4096 frames indexed. Native first opening screen pilot and separate persistent Level 2 journal tested. Existing Level 1 preserved.

## v0.29 — Bayou scrolling and first encounters
See LEVEL-2-ROADMAP.md. Real source-derived near/far parallax, four jumps, first 3/24 gems, animated source water, tentacle and small creature, combat/damage and persistent reverse travel. v28 save migration, 22- and 21-gem Level 1 clears and three-file regression verified. Next: scalable camera storage, next bridge and flying/armed/green enemies, map, actual magic and source audio refinement.


## v0.80 — Marine Village opening scroll and hut (work in progress)

- Extends the genuine native v0.79 handoff into a playable world x8–319. Native camera x0–88 in two-pixel phases, separately measured far x0–44 in one-pixel phases, including odd far crops; no source actor baked into the new stage on purpose. The packed 45 source-registered viewport pages preserve the exact v0.79 opening page. Four independently animated open-water strips retain actual prior supplied source variation.
- Actual source references F448–502 for the camera anchors (near x0,9,18,26,29,32,38,42,52,58,64,76,82,88), and F502/F534/F586 for the second guard ready/raised/prone. The projection preserves visible source exposures and separately removes game actors and the recording title/stamp; hidden material is fitted from registered source samples. The 5,883 unmeasured far-atlas samples are explicitly fitted, not claimed recovered original assets. Background seams/occlusions and unseen engine behavior remain subject to refinement.
- Source archer and mace guard have separate world-space blade, projectile, body and weapon contact; second guard's source poses and attack cadence are fitted to observed interactions. Native controller route tests actual projectile damage, separate mace weapon damage, clearance above weapon, body contact, two sword hits per enemy, reverse traversal, terrain-foot checks, both defeats persisted in the existing authenticated journal, and unchanged earlier SRAM.
- Native mGBA verification measures actual far tree and dock-post motion through adjacent phases, both directions, including source-plate seams. The first boat, first gem and remaining Marine Village are **not implemented**. Continue with registered hut exit F534–610 and original moving boat F620–682, subject to cartridge space optimization. Never fabricate the source ending.

- **Prior milestone (v0.157):** 11 additional source-confirmed edge pixels, 30 total across both passes. 134 native tests; original code, audio and scenery unchanged. [Native proof](proof/v0.157/). Next: source-checked airborne pose order and landing transitions.

- **Prior milestone (v0.158):** source-correct takeoff/descent order in Bayou, Mountain Tops and Marine Village. Twelve real native controller captures, 53 main and four isolated chain recaptures, exact six-byte ROM change. [Native proof](proof/v0.158/). Next: source-verified terrain landing timing and remaining movement polish.

- **Current milestone (v0.159):** original four-refresh grounded pose at actual collision, source footing on stationary, moving, board and boat landings. Native hardware rectangle repacked losslessly to retain renderer deadline. [Native proof](proof/v0.159/). Next: World 2, Level 1 source footage after verification.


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


### v0.163 — Native Marine Village distant ridge
- Source-registered original independent blue island recovered (4,765 actual indexed pixels; horizontal 9/50 source parallax). Removed 20,577 demonstrably wrong middle-bank pixels while preserving genuine source art. Existing v0.160 wreck and v0.162 companion remain intact. See [actual old/new native proof](proof/v0.163/). Remaining earlier tower fragment and later distant ship are under review, not claimed complete; overall reconstruction remains work in progress.


## v0.164 — Original source companion across World 1
- Level 1 original eight rooted source cels and 82-refresh cadence, preserving genuine L+R command targeting, attack/contact, travel and resting pose. Bayou source F353–406 measured launch and reversal, fitted only across four source top-clipped positions, recurring overhead source sweep. Mountain F423–441 right-facing measured launch and fitted top exit, original later source wing poses and direction; source absence and red-bird pursuit intact. No repeated artificial cold spawn.
- 893 actual prior/current native comparisons (691 main, 202 linked chain), 471 companion-only images and 492,408 exact silhouette-union pixels; zero unrelated differences. 75 main and 24 actually generated isolated-chain battery files byte-identical (19 additional copied main outputs audited in main only), 22 Mountain handoffs exact, actual warm Bayou/Marine/Bayou state and prior Marine proof retained. Actual source-palette matching all eight visible Bayou/Level1 and six visible Mountain launch cels; only exact source HUD17/Sia foreground alpha occlusions excluded. [Native proof](proof/v0.164/).
- ROM SHA-256 `54d6cf379eb8d976bac3b0cb0bdbce5a59f9b5f5d278fc5bb3368fbea47a7c0a`; 33,179,460 bytes raw / 374,972 free (6,548 net bytes saved through shared source art). Original v0.163 source hash independently rebuilt; collision, combat, save format and audio unchanged. Overall WIP; physical GBA and World 2 source remain pending.


### v0.165 — Source-confirmed Marine Village sailing wreck and tower scenery
- Independently moving original blue ship and verified duplicated middle-layer scenery/sky remnants corrected. Actual source tower, lower cyan and separate ambiguous left silhouette preserved. Exact native captures and source witness evidence: [v0.165 proof](proof/v0.165/). No speculative redraw or unrelated gameplay/audio/companion changes. World 2 footage still required.

### v0.168 lossless capacity milestone
- Recover 619,964 bytes without changing source frame presentation or original audio. Unpadded 32,931,612 bytes; 622,820 bytes remain. Continue the Pirate Ships bowsprit, source sword-hook crossing and following platforms in one continuous map with fixed saves.

### v0.169 continuous crossing milestone
- Source third sailboat, one-handed sword hook and pull sequence, next gem and drifting raft in the same scrolling map. Both deliberate fall tests return to the last fixed checkpoint, cold saves retain prior gems, health, defeats and progression. The hidden left edge of the first raft uses matching source raft art; no invented room. Next: long barrel raft and subsequent original route. Unpadded 33,030,308 bytes; 524,124 bytes remain.

### v0.170 long rope raft milestone
- Native continuous fourth hull reached from source drifting raft, static long raft, actual lid contact and black pirate four-hit encounter, fourth green gem, separate source blue pickup, cold fixed checkpoint plus optional reverse jump. Next: subsequent source boats, moving source platforms and original route, with actual source pickup behavior. Unpadded 33,077,744 bytes; 476,688 bytes remain.

### v0.171 — Fifth source hull and blue energy gauge
- Source-blue pickup activates the observed transient five-phase screen-fixed HUD with unobscured transparency; state remains separate from green gems, source cue mapped, later magic use not invented.
- Fifth hull original repeated art and additional green gem with actual controller movement, fixed cold checkpoint, reverse and forward return. Source footage shows four green gems; the optional earlier gem is earned on the QA route, for five. Exact previous states and source-masked native proofs pass. [Actual native proof](proof/v0.171/).
- Next: fifth hull to source beach and true checkpoint flash, continuous beach combat and skull pickup, then later rafts and galleon rigging. Overall WIP.
