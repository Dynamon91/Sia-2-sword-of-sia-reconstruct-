# World 1 Level 3 — Mountain Tops (WIP)
Source received as three lossless parts with manifest, all verified:
41,732,263 bytes; SHA256 d219613580e0fd194c40a66420ec2bffc235cad0facbc1dfdb2ab660024998ef.
435.188390 seconds, 13,053 frames at 30 fps. The original source remains private.


## Visual QA follow-up (v0.81)

The Mountain Tops entry dialogue header received a targeted cleanup without altering gameplay, progression, saves or audio. Continued source-led visual refinement is required wherever fitted occlusions remain. See [visual QA checklist](VISUAL-QUALITY.md) and [actual native proof](proof/v0.81/).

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

## v0.75 — source-matched Level 3 sound (WIP)

- One continuous 65,948-sample source excerpt from actual quiet lower cave lift F7035–7156; source boundary waveform correlation 0.902. Original mixed source only, not a reconstructed soundtrack.
- Actual non-contact sword sample from F4806–4811, repeated waveform matched 37 of 41 other candidate slash-event windows; several correlations above 0.94. Native 2,624-sample cue on real button edge, no repeated triggers while held or phantom damage/save changes. Prior source gem/checkpoint cues independently corroborated; other effects not all isolated.
- ROM SHA-256 `72efd97089f599a5dcd0d4514107111eb253651b67a18bbca3aaf180fea207bd`; unpadded 31,769,420 bytes, 1,785,012 bytes free. [Actual mGBA proof](proof/v0.75/).
- Remaining final visual transitions and chronological source audit pending.

## v0.74 — source-observed far cloud and cliff layer (WIP)

- 109 registered exterior video poses; 55 training observations, 53 usable held-out poses. 92,215 confidently measured pixels; correction of 23,363 native indexed pixels, weighted RGB MAE 9.874 → 7.514 after original palette quantization. No change outside selected positions.
- Actual 16 native cable route captures show corrected camera-relative far layer; final landing, results, reverse traversal, fall, retry and cold save remain intact. The original source frames and mixed recording remain private.
- ROM SHA-256 `9753066c514d70b79a3f8e39c68c8185e1cd186b3fc85403b37a4cff3c9c39bc`; unpadded 31,832,620 bytes, 1,721,812 bytes free. [Actual mGBA proof](proof/v0.74/).
- Final chronological animation and audio trigger audit remains pending; no claim of completion or original internal code.

## v0.73 — source-measured foreground fog (WIP)

- [x] Lower cave spatial cloud measured from actual F6860–7160 footage with independent 1.45× X / 1.20× Y camera parallax. Six held-out frames alpha MAE 0.020–0.027. 63,633 measured source samples; fitted unsampled cloud field.
- [x] Native disjoint row renderer preserves 61,868 wall material pixels, terrain occupancy and edge textures. 28 unused duplicate BG palette slots provide near-neutral gradient; verified all 40 linked indexed actor cels and all reachable lower terrain/far pixels cannot use those slots. VBlank palette change/restoration leaves the other scenes intact.
- [x] Real controller mGBA lower route, actual five camera positions (93.8–100% RGB match to positioned field), guard/archer contact, moving boards, heart, cold save and fall/Continue. Existing fog wash remains for deeper boards; translucent cloud over characters/textured details remains fitted rather than isolated.
- [ ] Final chronological and animation/audio event presentation audit before Level 3 source-supported completion; later levels remain pending.

## v0.72 — lower source pursuit, sword-guard animation and longer supplied audio (WIP)

- [x] Actual same nest bird F6580–6740 launches near tenth ladder, follows from above, dives at the first lower platform, wounds only on real contact, then exits. Independent controller evasion and source-specific absence of the companion on this lower route. No additional invented enemy.
- [x] Lower sword guard now uses its actual olive costume and weapon, walking, ready, hit-flash, settling and prone cels (F6860/65/75, F6891/93). Source-observed corpse removal at F6905; native two-hit defeat and cold persistent state retained.
- [x] Source-only signed 8-bit PCM: continuous 131,896-sample passage at 16,384 Hz (8.0503 seconds), measured return-boundary correlation 0.9664. Native timer and mixer output verified, no external or generated music. Source is a mixed recording and the full independent music stems are unverified.
- [ ] Final source presentation audit: lower spatial translucent cloud/fog profile and exact visible environment, complete audio/event timing limitations and full chronological coverage before requesting the next video.

## v0.71 — lower cave source branch (WIP)

- [x] Losslessly packed legacy near bank, recover cartridge space without changing its original indexed pixels.
- [x] Recovered lower ladder, source fixed decking, two actual vertical boards, lower wall and source fog wash; fitted hidden source regions documented.
- [x] Native guard/archer, swept arrow injury, genuinely collectable world heart, backtracking and source reverse hang/pull; persistent independent bits, real fall and original Continue? checkpoint recovery.
- [ ] Final full-footage audit for subtle presentation, environmental motion and source audio timing before Level 3 completion; never invent unseen levels.

## v0.70 — early alternate branch and original animated Continue? scene

- [x] Actual F2300–2670 upper bridge route, two extra source gems, source whip guard and lower archer, actual arrow wound/evade, independent defeat flags, source hang/pull-up and native return to first ladder. Cold save, true fall/one-life debit and warm/cold retry equivalence; 799 contacts / 3,459 frames, source audio capture.
- [x] Original F7420–7520 illustrated Continue? scene, observed countdown10/9/8 and source acceptance cels, exact supplied idle/accept audio, actual source map/zoom before retry, native quit/timeout and identical cold restoration. 153 contacts / 2,261 frames. Old source fallback retained only for Bayou and established legacy safe-resume behavior.
- [x] Cleaned actual early far pillar shapes and false rectangular/baked foreground fragments, source indexed projection audit.
- [ ] Full-footage audit found lower cave option F6620–7360: source lower ladder continues to visible deck, lower moving board(s), archer/guard/heart, actual lift return and source zero-life fall. Reconstruct that observed path before claiming Level3 source-supported complete. Optimize native packed banks losslessly; 538,084 bytes currently free. No later level invented.

## v0.69 — three final cable boards, source victory and native results

- [x] Actual F12570–12930 three independently timed decks, source near cable anchors and background pillars, proper swept landings, horizontal/vertical rider carry and reverse traversal, source gems 21–23 and final rock contact.
- [x] Native source victory pose and results, dynamic elapsed timer/health/gems/skulls/energy/rating; actual 23 gems/four skulls, score73. Cold results frozen with MTN2 clear bit, prior slots intact. Legacy historical timing remains unavailable so the inherited test fixture shows only its actual saved timer, not a copied recording score.
- [x] Actual reverse first cable, cold gem retention, true unsupported fall/Game Over/Continue and own checkpoint rollback. Source result cue confirmed from user supplied audio, native result audio captured. 1,167 grounded contacts / 3,199 emulator frames. 225,120 exact projected rows.
- [ ] Earlier alternate bridge F2320–2620 and final source animation, art, camera, audio QA; do not claim Level 3 complete until those pass. Do not invent later levels.

## v0.68 — source upper ladder, flyer and final cable launch

- [x] Actual lower sign deck and source-visible lower rungs, real main ladder catch/pause/reverse and both way landings. Source F12300–12570 upper shelf, right pole, independent far cloud silhouettes and native source spin cel. Unseen lower branch not invented.
- [x] Actual independent source upper flyer contact wounds, spin and three real blade strikes, falling source defeat; persistent extended flag and cold top safe anchor, reverse ladder and return.
- [x] Actual unsupported lower deck fall, one life debit and player-owned checkpoint20→9 with restored flyer; warm/cold equivalent. 686 grounded contacts / 3,273 native frames. 100,240 exact projection rows.
- [ ] Next source F12570–12930 three final moving cables, actual three further gems and landing. Actual F12950 timing, HP/skulls/energy and rating. Earlier alternate bridge F2320–2620 still pending; audio/presentation QA before full source-supported completion.

## v0.67 — actual cave ledge and durable extended state

- [x] Actual source F12240–12400 cave entry/slope, higher wall, new ladder/deck preview; source lip hang and pull-up, true alternate clean jump, actual gem19/20, slash-only fourth skull. Source idle nest, optional same-species fitted contact/flight/three-hit defeat and durable independent state.
- [x] Authenticated backward-compatible MTN2 60-byte journal at 0xC00. Old 48-byte journals unchanged; genuine v2 migration with latest/previous/legacy corruption fallback. Active timer persisted from migration onward; earlier legacy historical time unavailable. Reverse back onto cable, real death and native checkpoint20→9 warm/cold identical, other slots untouched.
- [x] Dense cave lossless disjoint compositor and Bayou→Mountain stage handoff with previous stack unwound, 36,960 projection rows verified. 1,403 grounded contacts / 6,099 emulator frames.
- [ ] Next source F12300–12550 actual main ladder, upper ledge, airborne creature encounter with source attack/hurt/defeat, right cable pole. Then F12570–12930 three final moving boards / three remaining source gems and landing. Actual F12950 result fields and timing/rating; earlier alternate bridge F2320–2620 remains. Full game WIP, physical hardware untested.

## v0.66 — moving cable board and cave approach

- [x] Actual F12060–12240 board and pulley/slings, source cable, source far pillar and clouds; right cliff registered with separately animated source nest preview (next cave not yet reachable). No recording overlay or actors baked; occluded interior fitted.
- [x] Genuine controller braked jump from upper island; board feet x2193/y750→x2346/y707, both directions, no-input carry; independent 18th gem and orb collected on actual ride. Reverse jump and cold static anchor, no duplicate pickup.
- [x] Unsigned bit31 independently journals the third source orb; prior 48-byte records intact. Actual unsupported fall and 18→9 player checkpoint rollback, warm/cold equivalent; 745 grounded contacts / 2,110 native emulator frames.
- [ ] Next source F12240–12300 final cave entry: actual left lip and ledge, two new green gems, source skull and nest, ladder. Before adding flags, implement backwards-compatible journal extension and run all old saves/slots/checkpoint migration tests. Earlier alternate bridge F2320–2620 remains; source finale/results, audio and animation QA. Full game WIP, physical hardware untested.

## v0.65 — source upper cable pole and spike rock

- [x] Source F11980–12100 upper island, pole and visible cable, spike rock with individually fitted spike heads, same-species source guard two-hit defeat. Actual body and spike contact reduce HP.
- [x] Source-measured board upper stop y810 (100 tick dwell), real no-input carry / reverse jump, normal cold restart upper island and defeated guard. Spike rock never becomes a safe respawn. Actual void life-loss and own checkpoint rollback, warm/cold equivalence.
- [x] Lossless exterior horizontal strip with unchanged left bank and cave preserved; 820 actual grounded contact checks and 3,549 native frames.
- [ ] Next source F12060–12230 moving cable/deck and further final cave route. Earlier alternate bridge still pending; remaining source results, audio and animation QA. Full game WIP, physical hardware untested.

## v0.64 — actual moving board and lower diagonal archer

- [x] Source F10460–10560/repeat F11650–11760: actual vertical wooden deck and lower island, restrained source crest repair, separate exterior width 2560 and far 1920, previous legacy rows/banks intact.
- [x] Board timed source rate and measured lower dwell, one-way sweep, visible top and feet agree, two no-input direction reversals, actual reverse jump and cold static anchor. Genuine 17th gem.
- [x] Independent lower archer and angled source projectile, real body/arrow hurt, one slash defeat, actual cold p41 save. Four normal hits earn HP1, next real airborne diagonal hit commits one life debit, physical landing then source collapse/life tally. Warm/cold equivalent, actual 17→9 rollback.
- [ ] Next source F11960–12060 upper cable anchor/island/guard, spike rock and moving cable route through F12230; then final cave, skull, ladders, flying enemies and results. Earlier alternate bridge still pending.
- [ ] Complete actual source route/results and audio/visual/collision QA. Physical hardware untested.

## v0.63 — lower archer bridge and sixteenth gem

- [x] Actual source near registration F10425–10460 and repeat F11590–11630: true left shelf, sagging bridge, right sign rock/foliage and independent sky/clouds, no actor or recording overlay baked.
- [x] Actual optional green gem x1897/y856, step-off versus bypass jump, real p38–40 contact and reverse bridge traversal, mirrored right-ledge catch/pull to p37. Updated scoped fall/camera bounds and lossless exterior bank rows445–1004.
- [x] Actual first lower bow creature ready/tumble/prone cels; one slash defeat and fitted independent aim/shot/body damage. Actual 16-gem cold save, real void and warm/cold retry, checkpoint restores 9 gems/2 skulls and archer.
- [ ] Next source F10460–10560 and repeat F11650 onward: moving board, upper gem x2068/y834, independent diagonal archer and actual source death/retry. Expand exterior atlas losslessly before further right-facing route.
- [ ] Earlier alternate bridge F2320–2620, full source result and final animation/audio/collision QA. Whole game remains WIP.

## v0.62 — source lower skull deck and plain island

- [x] Actual registered wooden deck, source sign, rocky pillar and shrub, next source island; clean independently registered gradient/clouds, no actor/recording overlay baked. Occluded bottom of pillar fitted, non-solid.
- [x] Real p36 and p37 physics; land from upper sign ledge, reverse jump to upper sign, alternate missed gem and actual airborne catch, third skull slash-only reward with raised/lowered/dissolve poses and correct HUD.
- [x] Two independent source gems, 13→14→15, genuine cold save p37, reverse p37→p36, true gap fall plus checkpoint rollback to own 9 gems/2 skulls and no double debit.
- [ ] Next source F10400–10440 and repeat F11575–11625: third lower gem x1899/y856 and next archer bridge. Earlier alternate bridge F2320–2620 still pending.
- [ ] Complete source route, animation, collision, original audio triggers and results. Whole game WIP, physical hardware untested.

## v0.61 — lossless cartridge space recovery

- [x] Actual linked foreground bank reduced by storing full-width rows 445–813 only; row boundaries, full occupancy spans, prior cave strip and far banks exactly equal to v0.60.
- [x] Native full regression, exact compared frame streams from v55 cave and v60 lifts, 532 exact captures and 14 earned save files; no gameplay or source audio change.
- [ ] Next source F10220–10430: lower skull deck (F10280 near 1680,709; F10320 near 1648,700), optional gem x1792/y760, rock island x1800–1857 around y830 and gem x1852/y800; next green gem x1899/y856. Registration NCC .998 on island F10285–10330 and .935 F10355. Source skull collectible, not contact-damage enemy, actual slash/dissolve/tally F10305–10330. Earlier alternate bridge still pending.
- [ ] Complete actual source route, collision, animation, audio cues and results. WIP.

## v0.60 — source two vertical platforms and lower sign ledge

- [x] Actual F10030/F10070–10180 separate vertical boards. Extracted two clean F10120 wooden deck cels, removed baked preview, verified one-way swept airborne collision and exact feet-to-actual-top carry. Source board 1 native arrival y607 (source around609), source board2 y683→652→lower, fitted reversal/dwell. Separate phases, both direction changes and transient cold SRAM anchors; true missed jumps remain falls.
- [x] Source lower spike island, actual rotating wheel and left cliff profile. Real source-style overhead spike hit when jumping onto board2, alternate clean step-off, independent wheel contact and wall collision. Actual source lower rock silhouette/mist with fitted occlusions; earlier cave strip retained byte-exact.
- [x] Native next sign ledge p35 and source independently patrolling yellow/grey guard, actual ready/walk/hit/tumble/prone source cels, body wound, blade defeat, cold live/dead states. Actual reverse transfer and checkpoint rollback 13→9, prior levels/slots and ordinary saved 13-gem tally preserved. Historical v57–59 test falls use true recovered gap rather than WIP void.
- [ ] Next source F10220–10300 onward lower skull creature, lower deck, additional actual world gems, lower floating islands, further source route. Source earlier alternate bridge F2320–2620 remains required.
- [ ] Final source results and source animation, terrain, enemy collision and audio QA; Level 3 unfinished. Physical hardware and exact original engine unverified.

## v0.59 — source right-hand arch, guard, lower islands

- [x] Actual jump from the moving board to the right fixed destination board and pink rock shelf. Original right rock arch and summit direct registered from F9890–9970 with clean source exposures, separate far parallax and lower pillar/mist detail; wider atlas preserves previous cave right strip exactly.
- [x] Source tan guard actual ready/white-hit/tumble/prone cels, independent fitted two-hit battle. Real body wound and ordinary cold live guard, air sword contact, ground sword defeat, persistent defeated cold state. Source hit cue reused. No additional unobserved ranged attack.
- [x] F9970/F9985/F10030 source plain rock island and spiked island. Third and fourth exterior gems (x1837/y465, x1725/y494) acquired through actual descent and west jump; 13 implemented. Individual spike-tip overlap hurts, avoiding tips in real jump does not. Safe cold state, reverse jumps back to arch, actual fall/Game Over 13 and Continue/checkpoint rollback 9, earlier slots/levels retained. Old v58 miss test moves to newly confirmed gap instead of now-recovered lower island.
- [ ] Next source F10030–10100+ lower-left spiked island and suspended board, further lower route. Source actual left-side scenery previewed but not yet reachable. Recover every remaining source supported level section and results, original alternate bridge F2320–2620, animation/collision/audio audit. Level 3 WIP, physical hardware and original engine unverified.

## v0.58 — moving rope platform, two exterior gems and authentic tally

- [x] Actual source F9770–9900 board and sloped cable; F9820 clean deck and F9900 pulley, source-colored slings, independent same-world render/collision and carry pose. Native input jump from fixed board, descent, two direction reversals, constant local rider offset and reverse jump, deliberate missed boarding and actual fall. Reversal is fitted because it is not shown directly. F9970 clean right arch visible; next landing not reachable yet.
- [x] Source exterior heart x1694/y316 heals 4→5, first exterior gem x1751/y389 and second x1824/y414 genuinely collected from board. Native 9→10→11 tally; actual full two-digit glyphs and zero-life glyph, Game Over displays 11. No fake count mutation.
- [x] Ordinary cold reload while riding uses last static safe anchor p29; eleven gems and independent heart bit persist. Actual life loss, Game Over/Continue and cold pending debit restore checkpoint p28, own 9-gem snapshot and reset later pickups/enemy. Earlier SRAM unchanged.
- [ ] Next source F9890–9970 right destination board/arch and actual guard combat; third exterior gem below board around F9980, lower rocky islands and spikes F9990–10000 onward. Preserve scroll, movement, collision, actor animations and source event sound triggers.
- [ ] Earlier alternate bridge F2320–2620 remains unimplemented; finish all source routes and actual Level 3 results. Full game and original hidden internal code not claimed recovered.

## v0.57 — eighth hanging ladder, exterior checkpoint and nest

- [x] Actual source F9500–9770 upper exterior ledge, eighth hanging ladder (jump+Up, no ground snap, release, actual top and reverse route), bridge and fixed board. Distinct near/far scrolling with source-derived visible far pinnacle, cloud bank, mast and cable; footage-overlaid top edge suppressed. Some occluded terrain/sky and exact parallax remain fitted.
- [x] Source bridge sparkle, white statue and intentional full white flash (F9554–9575); original small skull marker is not the trigger. Reuse earlier captured user-supplied source checkpoint cue, verify it starts exactly once and does not repeat on cold reopen/backtrack.
- [x] Later source retry (F10671 onward) starts beside statue, not at level opening. F9845 and F11095 both show tally 5 when same first exterior gem is collected after death. Store actual earned snapshot separately from normal last-safe platform. Version-compatible pre-checkpoint CRC plus checksum-authenticated snapshot in existing 48-byte journal. Verify live and cold pending debit route, ordinary cold resume on a different platform, post-activation enemy defeat rollback, fall/life count, Game Over/Continue fallback, previous slots intact.
- [x] Independent red bird nest, actual recovered wing/defeat cels, body and sword contact, three fitted hits; normal save/cold reload and checkpoint respawn. Nine implemented gems. Shared gem count helper for Game Over and gameplay, source-specific tenth gem not yet reached.
- [ ] Next source F9770–9885 moving rope board, heart, gems on the cable, moving platform carries Sia relative to the same render/collision world pose. Test no-input carry through reversal, deliberate miss, real jumping, tenth and eleventh gems, true two-digit HUD and Game Over.
- [ ] Finish original alternate bridge and further exterior/later caves, source results, actual audio triggers, animation and terrain/enemy collision. Level 3 remains unfinished; exact original engine and physical console unverified.

## v0.56 — upper cave, sixth/seventh ladder, four enemies, ninth gem

- [x] Directly registered F9090–9500 source upper cave, actual suspended ladder ends/y720 and upper platform at y658. Native no ground snap, no-Up jump, deliberate lateral miss, valid jump catch, pause, top-out, reverse down/free drop and cold rollback. Source front-lip F9240–9350 second hang/pull and actual seventh ladder x1395 y582→476; source exact contact samples and both directions. Source far match F2010→F9260 NCC .961 recovers actual upper silhouette, no abrupt rectangular sky patch; earlier colors retained outside observed region.
- [x] Four actual upper enemy encounters with independent durable bits and separately owned arrows: two-hit green guard, two-hit upper archers, three-hit mace. Source enemy raised/wind-up/crouched/knocked/fallen poses, same-deck body/weapon bounds, arrow leading-tip sweep and interruptible wind-up; actual under-deck jump without phantom mace damage, source lethal ranged shot and active mace weapon collapse/life-debit. Source companion motion follows ladders.
- [x] Ninth gem x1230/y580 and upper blue orb x1460/y537 through real airborne collection; separate lower and upper orb flags, cold nine gems/source enemy states/saves retained. Generic two-digit HUD ready but ten not yet legitimately earned, spell mechanics still pending.
- [ ] Next source F9500–9600 upper board/west dangling eighth ladder, then exterior source moving ropes, subsequent gems/skulls/heart, earlier optional bridge F2320–2620, all source animation/terrain/enemy collision and audio refinements then actual 18-gem reference results. Source hidden edge/physics fitted; do not claim physically exact engine or unseen content.

## v0.55 — right gap, native lower archer, cave nest and fifth ladder

- [x] Actual 74-pixel rope gap and source opposite board, region registered from F8940–9090; successful jumps and reverse crossing; independently reachable lower archer platform actual rim and fitted matching repeated source rock from F11798. Native under-board jump, source-style hang and pull, cold interruption restores perch, source-fitted board/ladder/crest feet.
- [x] Lower archer F8930/8940 bow cels, F11716/F11726 tumble/fallen; actual body damage, two sword hits, durable independently saved defeat, grounded lethal contact real source collapse/one-life retry. Source cave nest F8990/F9010 raised/restless/flash, matching empty nest repeated source tile, separate actual red flyer wing/fall animation, three fitted sword hits, contact damage, durable defeat. Alternate live bird path and independently animated companion during fifth ladder.
- [x] Fifth ladder x1433, source top y784/bottom868; reverse, source west gems x1229/y708 and x1234/y758 obtained separately while airborne. Eight implemented gems, two skulls, cold resume verified with earlier save bytes unchanged. Source earlier scene and far atlas preserved exactly up to new cave boundary. Further observed/right guard and upper ledge art still not playable.
- [ ] Next source F9060–9100 dangling ladder x1288 top about650, upper ledge guard(s), further source route; restore earlier optional bridge F2320–2620 with two gems and in-game guard/archer/perch before completion. Source F12960–13020 actual Level 3 results: 02:12, 18 gems, 15 skull points, 10 HP, 25 energy, rating 68; reconstruct actual ending with normal input. Observed result not proof all optional gems collected. Further original collision, animation, audio triggers and every reachable alternate path remain WIP.

## v0.54 — source death/retry, diagonal arrow and continuous far scrolling

- [x] Actual source F2020–2028 diagonal arrow and observed lower archer bow cels F8930/F8940; swept shared leading-tip anchor, exact visible shaft overlap near-miss without damage, independent ranged tip contact/HP damage in mGBA.
- [x] Source F2030–2062 impact/recoil/kneel/collapse/prone sequence, intentional source blink, empty HP and original source life face/count. Source-paced loading around F2131, repeated opening dialogue. Durable pending debit, live/cold retry same native opening image and SRAM/actors, source 6→0 gem reset; other actor/item reset fitted, earlier levels/slots and ordinary void fall preserved. Last-life Game Over/Continue is a fitted interactive fallback.
- [x] Confirmed far atlas switch mismatch fixed with a single source-spatially blended far atlas, actual bidirectional x260→262 compensated mGBA pixel checks, clean continuous sky gradient/fog. Earlier source opening colors preserved. Other near/far/animation fidelity still subject to further source review.
- [ ] Next source F8950–9010: jump over the 74-pixel unsupported rope gap onto the actual right board and cave; lower archer full support/defeat, cave nest and fifth ladder. F9020–9090: next two source gems, upper/lower path. Earlier alternate opening upper bridge F2320–2620 with two gems and guard/archer/perch remains absent; include before Level3 completion.
- [ ] Remaining Level 3 progression, source spell use, all original recoverable sprites/animations, further hitbox refinement, exact supplied-audio trigger review, actual results and alternate routes. Physical hardware and exact original inner code unverified.

## v0.53 — right slope, long suspended board, second sign, combat and fine scroll

- [x] Actual source sloped rock and attached board, accurate fitted foot/contact and two-way seams, second sign/short board, actual gap fall life debit. No new gem before source shows it.
- [x] Source mace ready/run/raised/flash/tumble/fallen, second archer aim/release/crouch/knockdown/fallen, independent arrows and flags with cold journal. Native explicit body, blade, mace weapon and leading arrow tip collision; tested over-head clear, body collision, ranged damage and dodge; no arrow credited as melee contact.
- [x] Finer two-pixel horizontal native scrolling, independent parallax and stack-safe DMA16; both camera phases verified. Source companion wing phases along jump; actual source stationary cloud/rope not arbitrarily animated. Further original animations and old enemy/player collision need review throughout.
- [ ] Next source F8930–8970 lower archer and diagonal arrow, true large gap jump and cave. Source F2030–2130 empty HP, prone Sia, animated life icon and count 2; F2150–2210 loading; F2230–2290 retry opening dialogue. Implement visual and cold-reset single life debit tests; distinguish nonfinal retry from existing true void and zero-life Game Over. Source later confirmed six-to-zero gem tally reset; other item/actor reset fitted in v0.54.
- [ ] Continue remaining source-supported route, spell use, exact supplied-audio trigger review, complete results and alternate routes. Physical hardware and exact original code unverified.

## v0.52 — exterior heart, suspended planks, archer, gems 5–6

- [x] Optional source heart x488/y704: ordinary jump, independent bypass, +1 HP, consumed/healed HP atomically saved and tested via immediate midair cold boot.
- [x] Correct near registration of actual sign ledge and three plank supports; rope gaps not solid, real failed jump costs one life; airborne gems 5 and 6 (x580/y836, x633/y840).
- [x] Recovered actual archer and arrow cels; timing fitted. Demonstrated visible projectile, ranged damage, dodge, two hits and persistent defeat in native mGBA. Six gems/two skulls remain on cold reopen and older slots unchanged.
- [ ] Next source F1840–1910 right slope, mace guard, long board; actual source route and later gems. Continue to source-supported results; source audio and spell mechanics still need review. Work in progress.

## v0.51 — fourth gem, rock arch, fourth ladder and second skull

- [x] Actual source gem 4 collected while airborne (x325,y736), independently tested deliberate miss without blocking arch landing. Native camera follows descent before ground; source independent near/far assets expanded; actual arch and lower floor feet.
- [x] Fourth ladder x392 top y770/bottom y852, both directions, cold arch resume; source lower slope and spike damage; real right-edge gap retry.
- [x] Dark armored guard source poses, native HP damage and two hits, persistent actual fallen defeat; second skull and source-style Skull 2 tally. Pixel comparison on actual opaque HUD digit and cold restart, no duplicate pickup.
- [ ] Next source F1550–1610 optional exterior heart (visible x~490,y703), F1670–1750 lower ledge and suspended planks with green gems and archer; source repeat F8580–8700. Register further exterior far/near, actual signs and source actor cels.
- [ ] Remaining Mountain Tops route, spell use, exact supplied-audio trigger review, full results and alternate routes. Physical hardware and exact original inner code unverified.

## v0.50 — third ladder, floating islands and lower armored guard

- [x] Actual source third ladder from F970/1000/8395; true release at y638, two-way climb and earned native landing on three rock supports, lower real sloped terrain and spike intervals.
- [x] Source lower armored guard, contact damage, two sword hits, intentional source-style damage flash and saved defeat. Blue orb pickup and source-style energy HUD, cold persistence. Native spell use still pending.
- [x] Mid-rung/midair cold rollback, earned island reset, reverse traversal, HP0 guard retry and genuine new right gap one life, prior save bytes preserved. Expanded near bounds and exact previous upper atlas.
- [ ] Next: source F1210–1270 / F8430+ rock arch and gem 4, fourth ladder; F1300–1420 dark armed guard, second skull. Recover clean arch exposures; implement actual support and backtracking. Current three gems deliberately WIP.
- [ ] Further source ropes/lifts, combat, magic, complete results and source audio timing. Do not invent later levels.

## v0.49 — lower shelf, guard island, skull and third gem

- [x] Source lower shelf and three additional source ledges; true terrain and reverse guard/left route.
- [x] Source guard two-hit contact/defeat, adjacent skull, second and third gems, actual HUD, spike damage and real gap life loss.
- [x] Expanded row bounds, source-registered near/far, stable palette and old save compatibility; native earned lower landing/cold state.
- [ ] Next: third ladder down to the next platforms, source ropes/lifts and subsequent enemies/gems. Current 3 gems is a deliberate WIP.
- [ ] Later complete source progression and actual results; review source audio timing and lifecycle, no unseen stages.

## v0.48 — native first airborne encounter and map zoom

- [x] Actual six map zoom phases before source loading, recording overlay removed.
- [x] Recovered complete red flyer cels from later unobscured encounters; actual diving contact, health/recoil, sword damage, falling defeat, persistent SRAM state and native mGBA proof.
- [x] Cleaned static hit-star remnants and improved source far cloud/pillar visibility.
- [ ] Next source lower ledge and second nest: reuse clean repeated exposures around F2830–2900 and F8180+ instead of accepting rough draft camera seams. Guard island, left gem and skull creature, third gem/lower ladder are still unimplemented.
- [ ] Remaining source route, original sound trigger audit, full actual result/ending. No completion claim.

## v0.47 native opening checkpoint

- [x] A/Start on genuine earned Bayou result advances through the actual Island/Mountain Tops selectors, source loading, four captured dialogues, controllable original-style Sia and departing companion.
- [x] First ledge, first and second ladders (both directions), lower bank, native first gem and source nest creature: real contact damage/recoil, two fitted hits, actual source corpse pose/retreat, defeat persistence and real fall/life retry, Game Over/Continue and cold reopen.
- [x] Real native source map and opening mixed audio, original source material only. Source sky/near terrain reconstructed from observed exposures; masked hidden areas and exact original mechanics remain fitted.
- [ ] Source zoom/fade refinement, next ledges and enemy route beyond first nest, subsequent rope/lift/collision/animations and full actual Level 3 results. Current cap after first gem is deliberate WIP.
- [ ] Continue source-supported route progressively; no invented later stages or physical hardware claim.

## v0.46 readiness checkpoint
- [x] Lossless source verification and native frame index.
- [x] Inspect Mountain Tops world selector/map (F0–180), source loading (F200–280), four opening dialogue pages (F295–415), initial play F425 onward.
- [x] Make space for new native scenery without degrading Levels 1–2: 156 Level 1 sky phases repacked into two aligned, exactly reconstructed strips; safe independent linker asset retention/GC, SRAM marker explicitly kept and aligned. 8,925,772 bytes cartridge headroom.
- [x] Full expanded native regression runs, source intro/audio digest invariants and exact selected earlier emulator frames.
- [x] v0.47 initial playable transition and first gem/nest encounter; frozen previous results and other slots preserved.
- [ ] Carefully register source cliff and far sky/parallax; source ladders, narrow ledges and lower slopes; actual red nest creature, other enemies, damage/health/recovery, reverse routes. No fabricated unseen source art.
- [ ] Later source sequences include lifts/ropes, moving suspended platforms, airborne enemies, multiple lives/deaths and retries, source finale. The walkthrough repeats substantial route sections; distinguish actual unique level geometry from repeated attempts. Source ending still to be audited in detail; no claim complete.
- [ ] Use only source supplied sound, exact input material where isolated. Preserve native audio behavior. Complete route and evidence/alternate runs before asking for any further level.
