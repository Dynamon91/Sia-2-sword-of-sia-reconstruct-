# Lady Sia 2: Sword of Sia 1.1 — World 1 Level 1
## Source-supported completion audit, v0.27

**Status: Level 1 complete from the supplied 6:08 reference, as a playable native GBA recreation.** The original game code and hidden content are not recovered. Every major observed area, progression event and visible action in this first video is represented. The full intro and results are included. Areas beyond the final results require the next user-supplied footage.

The interactive recreation is not a frame-for-frame video player: player-controlled timing, route, health, pickups and score can differ. The intro uses source-timed frames and supplied audio. The requested menu, three save files, replay and backward exploration are intentional interactive additions. No real Level 2 content has been made up.

### Source coverage and native verification

| Supplied footage | Source content represented in the native build | Evidence from actual mGBA |
|---|---|---|
| 0:00–1:47 | Original title/story introduction, source frames/audio, interactive Start/menu | Full native intro, 3,226 shown, 0 late; title, options and credits |
| 1:47.20–1:50.07 | Source-observed black Please wait transition, no fabricated extra loading screens | Full intro and separate skip/Continue load |
| 1:50–2:02 | Arrival, initial dialogue, bird, ladder, first gem; newly recovered original lower mountain and opening conifer sway | New Game, normal movement/jump/climb; fixed-camera 90-frame tree capture |
| 2:02–2:17 | Wooden bridge, two fleeing birds, second gem, cliff gap, spike crawl, animated first bridge tree | Fresh-file upper route, normal/reverse crawl, ledge contacts |
| 2:17–2:31 | Upper ladder, guards, raised sword/green slash, rocky slope, mace, heart/energy HUD | Seven earned gems with deliberate reverse collection, cold save; new grounded sword wind-up and actual recorded slash cue |
| 2:31–2:43 | Energy ball instruction, hold/aim/release, gap, additional guards, blue and heart pickups | Energy route, actual orb and collectible cue, 8 gems |
| 2:43–3:08 | Wall shelf, hang and pull-up, diagonal bridge, lever, removed thorns, reverse crawl | Climb route, 10 gems, lever/gate logic, reversible traversal |
| 3:08–3:28 | Upper ladder, islands, guards, skull/heart, checkpoint tutorial and activation/flash | 14-gem checkpoint, actual source checkpoint audio, fall/retry and cold persistence |
| 3:28–3:52 | Tiptoe, drummer, wooden gate puzzle and next mace guard | Summit route, gate collision, underside and ladder, switch and reverse |
| 3:52–4:25 | Gem 15, source magic dialogue, demonstrated Water sequence with early swirls, boars, tree, ladder | Water command, original recorded cue, independent boars and foliage, second skull |
| 4:25–5:10 | Floating islands, energy pickup, two weapon guards, pink companion introduction and flight, ladders, gems 16–18 | Skyway route, independent companion and enemy, alternate fall/reverse ladder, cold save |
| 5:10–5:27.5 | Optional island and skull, bird, gems 19–20, high ladder and mace | Alternate branch, Water on upper guard and reverse path |
| 5:27.5–5:51 | Wall jumps and guard, gem 21, four animated hanging weights and bridges, fourth skull | Final cliff route and hazard contact, timed reverse crossing |
| 5:51–6:06 | Two tan boars, source tree movement, dark boar, gem 22, skull sign, final guard, floating island, victory | Full route through clear with 22 gems, 4 skulls, 20 defeats; alternate 21-gem/19-defeat route |
| 6:06–6:08 | Original-style black results, source labels/icons and exact supplied results audio excerpt | Dynamic totals, saved rating and cold cleared-slot reload |

### Final corrections found during the source audit
- A missing lower mountain/volcano visible behind the first bridge and ladder was recovered from eight actual source exposures. 3,598 opaque source pixels; 609 recovered from alternate exposures where foreground trees obscured the reference. Smoke peak positions compared to six source observations within about 0–4 horizontal and 1–2 vertical native pixels. The periodic placement and unobscured crop are estimated, not recovered engine data.
- The two previously static opening trees now sway using 10 and 7 actual source cels, with their original fixed world anchors and preserved trunk contact. No redrawn or generic tree art. Fixed-camera native capture showed up to 749 changed foliage-mask pixels with the player and camera stationary. 
- Recovered source ground-sword drawn-back pose (158.2 s) and source-recorded repeated slash effect. Five source events from separate attacks aligned coherently (0.849–0.913 peak correlation); a sixth empty swing was held out and matched 0.700 in the event band. Actual native playback residual matched the extracted source signal at 0.982; one request/start. Grounded wind-up now precedes the source-style green swing. The blade hit window follows the wind-up, with gameplay geometry unchanged.
- v0.26 Water early cels and recorded cue, source checkpoint flash/cue, source sky motion and prior source sprite/dialogue edge cleanup retained. Prior ROM versions remain saved.

### Release gates
- Native boot and full intro: 3,226 frames, no late presentation.
- Ten linked gameplay routes from a fresh file; all progress earned via normal controller inputs and each earned battery save used for the next stage. Full intro separately verified; the quick linked route skips it with Start.
- 22 green gems, 4 skull pickups and 20 defeated enemies, Level 1 clear and cold reopen. Optional path deliberately misses final gem and bypasses dark boar, 21 gems / 19 defeats.
- Three independent files, settings/audio mute, Save & Quit, cold reload, checkpoint fall/retry, backtracking and missing-item recovery.
- 1,175 final-route grounded contact checks, no reported render overrun, late plan, VBlank overflow or sprite allocation error in final chain. Busy Water + live enemy + pickup route, alternate upper guard route.
- All 20 source dialogue pages checked: 121,752 opaque displayed glyph pixels, no differences >12/255 to the native expected packed masks.
- Source-only audio events: orb, gem/pickup, hit/defeat, landing, checkpoint, Water and sword. Music and results/menu/intro use only the supplied recording; soundtrack and effect layers are not original independently recovered stems. Native audio wrap, active cue preservation and mute verified.

### Reference limits (not missing playable progression)
- The source recording is a single sequence, not the original ROM. Exact engine code, collision constants, unexposed pixels, source timing under every possible controller input and original rating formula are not recoverable. Our in-game calculation is provisional but reflects actual player totals.
- The Air and Fire input instructions appear in dialogue, but the footage demonstrates only Water. Exact unseen effects and physics for Air/Fire, original companion Carry mechanics, and the mostly offscreen Water impact are not established by this footage. The demonstrated companion approach/flight is playable; these additional mechanics need footage showing them. No invented source effects are supplied as originals.
- The music and effects were captured together. All identifiable event cues above were derived from the supplied recording; a distinct clean companion cue, individual footsteps/other subtle foley and exact isolated soundtrack/loop boundaries remain unverified. No external soundtrack or synthesized replacement of missing original material.
- Physical cartridge hardware has not been tested; verification is on native mGBA 0.10.5. Future source footage can clarify any of the above without redoing the existing Level 1 implementation.

**Next step:** provide the next source recording showing Level 2, preferably with its transition from the Level 1 results if available. Build on this saved ROM and source without inventing unseen content.
