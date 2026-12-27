# World 1 Level 2: The Bayou — source coverage and next work (v0.32)

## Source
User-supplied Level 2 clip, 720×480, 30 fps, 4,096 frames, 136.533 s video; AAC stereo 44.1 kHz.
SHA-256 `26f6ee3e2defeaab25cec45178ff9e75f80a7772b44c9e6ccd9a38295bcb1990`.
Full 240×160 source frame index in `level2_data/frame-index.csv`. The top ~14 native rows are permanently occluded by video title, and the upper-right avatar covers additional pixels. Do not copy these recording elements into game artwork. Recovered parts are source-registered; hidden pixels remain inferred, not certain.

## Chronological index (source timestamps, approximate except measured loading)
- 0–2.8: island selection, map wheel and arrow.
- 3.8–6.5: island overview, Level 1 result summary, selection changes to The Bayou and zoom.
- 6.833–9.466 (frames 205–284 inclusive): recorded “Please wait” (80 frames, 2.667 seconds); black fade before/after.
- 9.63–11.6: swamp entry and four dialogue pages, Sia asks companion to eat mosquitoes.
- 11.7–17.5: opening companion, first boats, lily pads, first three diamonds, magic energy indicator.
- 17.5–35: wooden platforms, tentacle and small enemy, flying enemy, armed humanoids, hearts, green ground enemy and ladder.
- 35–56: tree platform ascent, suspended rope platforms, more collectibles and enemies, ladder/branch transitions.
- 56–81: returns to low swamp then climbs again, multiple weapons/enemies and companion action.
- 81–125: traverses boards/boats/lily pads, swamp enemy encounters, skull and companion pickups, upward platform route.
- 125–132.5: final bridge, guard(s) and victory animation.
- 132.83–136.1: results. Visible values: timing 01:39, 24 gems, skull 20, heart 20, energy 25, rating 89. Internal formula not proven; preserve source values as reference.
- ~136.3: black; no next level visible.

## v0.28 implemented and tested
- Existing v0.27 Level 1 retained. Start/A from its results enters Level 2; B returns to files.
- Native loading artwork from Level 2 (masking recording banner and avatar); 159 refreshes matching source duration.
- Four actual source dialogue pages with user A/B progression.
- Fixed-camera opening test: source-derived forest, first lily and two boats; existing source-derived Sia jump/walk/sword sprites, independent animated companion hardware objects and first collectible. Fitted standing contact and water-fall retry are independently playable, not a video player.
- Source-only 15 s mixed audio excerpt of Level 2 converted to native PCM as provisional music. It is not an isolated music stem; it contains recorded game cues and is not final. Prior verified source-derived common sword/gem/landing cues are separately triggered; verify their Level 2 matches next.
- Independent two-bank Level 2 progress journal per cleared Level 1 slot; parent sequence prevents stale data from reused slots. Start saves and exits to files, results remains accessible. mGBA cold reopening preserves the gem and boat checkpoint, and all prior Level 1/settings bytes remain identical.
- Verified by ordinary controller input: first/second boat landing, gem, reverse route, water retry; no OBJ allocation, late-plan, or VBlank overrun in Level 2 test. No physical console testing.
- This is an opening test, not a Level 2 completion. Source camera begins following Sia while jumping, whereas this pilot deliberately keeps the source opening view fixed until a clean registered scrolling forest is ready.

## v0.29 implemented and tested
- Real reference-derived scrolling near forest and half-speed distant forest, using motion-consistent source registration, clean source medoid pixels and hand-checked trunk silhouettes; 66 camera positions, 4px increments, controller-driven parallax. Raw independent atlases and scripts retained. Some banner-obscured/hidden source pixels remain inferred from adjacent source art. Source map remains pending; loading and dialogue retained.
- Source-native two boats, subsequent lily and first plank, first three of 24 gems, gem world centers refined to 160/255/344. Standing positions y145/143, camera follows the player; temporary cap cx260 at edge of supported scenery. Four forward jumps and three reverse jumps verified. No copied source actor pixels or recording UI intentionally embedded in scrolling scene.
- Actual source-derived 4-frame animated water region, 7 tentacle cels and 4 small creature cels. Tentacle curls/rises/retracts, sword can cut it leaving source stump; small creature patrols and can be defeated. Damage, knockback, HP and persistence tested; actual combat timing/collision is fitted and not original engine code. Fallen creature effect/skull progression not yet confirmed. Source blue object confirmed as screen-space energy HUD, not pickup; HUD preview exists but full magic logic remains pending.
- Persistent three-gem/two-enemy progress and HP in compatible Level 2 journal. mGBA 22-gem clear route and alternate genuine 21-gem/19-defeat clear both enter Level 2 without perfection requirement; old v0.28 save migrated. Level 1 bytes preserved, 3-file regression passed.
- Native test passed 559+ gameplay frames including reverse path and water retry, maximum 9,600 OBJ bytes, no allocation failure/late plan/VBlank overrun. 21-gem damage path and cold reopen with HP3 verified. Actual 7.43-second gameplay capture, 444 native frames. Physical hardware not tested.
- ROM 29,069,464 bytes unpadded, headroom 4,484,968 bytes. A true two-atlas row DMA attempt exceeded VBlank once; now camera-indexed scenery cache plus sparse per-cel overlays passes mGBA. Need compact storage or more efficient layer renderer before growing the full level; do not remove verified Level 1 to fit.
- Source actual footage coverage now through first tentacle/creature area ~18–19s; remaining Level 2 still largely unimplemented. Source 15-second mixed soundtrack from v28 remains provisional; separate clean Level 2 event audio not recovered.

## v0.30 verified storage milestone — work in progress
- All 66 independent controller-camera phase pages now use a lossless palette-indexed 8-row × 4-column block dictionary. 11,078 unique blocks, 354,496 bytes dictionary + 158,400 bytes indices = 512,896 bytes, down from 2,534,400 bytes (79.76% reduction). ARM assembly draws aligned words to hidden Mode 4 page; no time-indexed source playback.
- All packed pages decode byte-for-byte in Python. Native mGBA ordinary controller route across all 66 phases produced identical 597-frame digest for v0.29 and v0.30. Worst draw 2,130 Timer1 ticks at /64 (136,320 cycles; ~8.13ms), max gap 4,699 counts; no plan-late, VBlank, or sprite allocation failure reported. Previous Level 1 clear, alternate clear, legacy save and three slot regression passed.
- Native build 27,048,220 bytes unpadded / 6,506,212 bytes free; this is 2,021,244 extra cartridge bytes over v0.29. Native ROM SHA-256 f844da8ab6b1ae3358f34b564eec86927ebd8250b809f9fc3bf9fd1a94d4f27b.
- Source extension reviewed with fixed gem4 world x642, bridge end x~624 and second lily source region x~665–721; farther forest and dynamic guard/mosquito extraction require further refinement. Draft source atlas has unacceptable upper artifacts and was intentionally not integrated.
- Level 2 actual playable progress remains 3/24 gems, both first enemies. Next source-supported bridge and fourth gem, no claim of completion.

## v0.31 verified bridge/guard milestone — WIP
- Source near/far atlas cleaned through cx400 and native player can walk to world x608; source bridge end x~624. New 35 camera phases (101 total), 66 prior page RGB555 values provably unchanged.
- 10 source whip guard cels (F570,585,588,591,603,609,612,633,642,645), 7 actual winged creature cels (F573,576,579,597,609,621,624). Source stationary whip guard pivot x~560, y149; actual source fly trajectory x428–559, y~54–93. Native independent guard windup, strike, damage and two hits, source hit/collapse/corpse, derived fly patrol/departure after guard defeat. Source hidden/occluded pixels and exact internal health/timing remain inferred. No score or gem invented.
- Palette duplicate RGB555 slots recycled while preserving all previous visible pixels. Lossless source page dictionary 763,104 bytes for 101 phases; ROM 27,408,592 bytes unpadded / 6,145,840 free. Worst measured draw 2,737 Timer1 /64 ticks (~10.44 ms); 639 grounded contacts, all 101 phases, no reported allocation/plan-late/VBlank failure. Native QA: 2 sword hits, 3 intentionally suffered wounds, guard death persists with HP2, normal reverse route/2 water retries and cold revisit. Prior 21-gem clear, legacy save, three-file tests passed. Actual mGBA screenshots, source-only audio unchanged.
- WIP remains 3/24 gems. Next fourth gem world x642, source bridge edge x624, lily x~665–721, fifth gem x736, next actual green ground guard and ladder. Source boar-like overhead enemy is actually a large bipedal creature, recover its full source pose later in the clip; do not substitute unrelated Level1 boar.

## v0.32 verified second-lily/raft milestone — work in progress
- Source camera registered using gem4 x642, gem5 x736, gem6 x863 and estimated next anchor x1044; near tree5, source hut, distant forest and original bridge edge recovered to cx620. 156 camera phases, 101 prior RGB555 pages exactly preserved. Source lower lily x~670–716 and raft x780–821 have real independent source art and collision; source gem4 and gem5 collected through actual jumps. Source stone thrower on perch uses visible original lower pose F657, full same-character poses F924/F951, source rock crop and static branch. Hidden areas and attack timing inferred from source, not claimed exact hidden pixels.
- Actual source skull indicator 1 observed after small creature falls; native now displays the source matching counter temporarily, no unconfirmed extra score. Rock throws independent source-derived projectile, collision and HP persistence tested. Source audio unchanged, no external protected music.
- Native aligned paired opaque span copies, with sparse and clipped source overlay functions explicitly in IWRAM. Initial ROM-side call placement exceeded VBlank; fixed and full main route passed 726 grounded contacts, all 156 camera phases, 2627 max Timer1 ticks draw / 64 (~10.02 ms) with no reported late plan, VBlank, or sprite allocation error. Source 5 gems, new lily/raft, reverse and fall retry, cold earned raft at 5 gems, old guard still defeated. Independent genuine v31-earned save rock hit test HP2→1 plus cold save, genuine 21-gem alternate, legacy v28 and three file tests passed.
- Native ROM 27,825,220 bytes unpadded, free 5,729,212; SHA-256 c20620ae038796f28aa5827209f369ab3b81ca39d5274117e76d28d322d8a33c; dictionary 1,153,888 bytes for 156 phases. Work in progress: 5/24 gems, next actual island x~840+, gem6 x863, green ground enemy and upper ladder. Do not claim later unseen gameplay complete.

## Next milestone / quality gates
1. Extend atlas/cartridge efficiently to the next bridge swath. Lossless dictionary verified in v0.30; use separate region banks before exceeding u16 block count and maintain renderer timing; remove camera cap only when next scene is clean. Source footage ~18.5–35s: actual flying mosquito, armed human guard, heart, green ground enemy and ladder; capture their source cels/behaviors, source skull/heart/energy effects and verify collision.
2. Add interactive world/level map from source and exact map-to-loading zoom/fade, preserve save-file flow. Confirm source energy HUD timing and implement actual Level 2 magic/companion behavior, not a fake collectible.
3. Continue remaining chronological route in short, tested native stages, with individual ladder/ramp/rope contact measurements, environmental animation, companion behavior, save/restore and clean original artwork. No placeholders in releases.
4. Extract/confirm source event audio, keep actual user-provided source audio only, avoid untriggered mixed cues; don't claim clean stems if not available.
5. Reconstruct final bridge, victory and results with alternate real-play test, verify three independent files, Level 1 regression, all observed gems/skulls/heart/energy scoring evidence and cartridge space. Request Level 3 footage only after complete source-supported Level 2.
