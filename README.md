# Lady Sia 2: Sword of Sia

**A fan-led reconstruction of the unreleased, near-complete Game Boy Advance sequel to *Lady Sia*.**

[![Native GBA validation](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml)
**Platform:** Game Boy Advance · **Status:** Work in progress

## Latest gameplay

![Actual native Pirate Ships fifth boat and source blue energy gauge](proof/v0.171/native-fifth-hull-montage.png)

*Actual 240×160 native mGBA screenshots, enlarged with nearest-neighbor sampling. The continuous route now reaches the fifth unsailed hull, with five source-observed energy-gauge glow phases, an additional green gem, actual reverse crossing and a fixed cold resume.*

[Current build (v0.171 WIP)](proof/v0.171/) · [Long raft (v0.170)](proof/v0.170/) · [Sword-hook crossing (v0.169)](proof/v0.169/) · [Lossless storage (v0.168)](proof/v0.168/) · [Galleon route (v0.167)](proof/v0.167/) · [Pirate Ships opening (v0.166)](proof/v0.166/) · [World 1 final scenery polish (v0.165)](proof/v0.165/) · [World 1 companion flight (v0.164)](proof/v0.164/) · [Original chase (v0.161)](proof/v0.161/).

World 1's four stages and the Village Chief are playable through their source-supported conclusions; v0.165 preserves original chase, companion and scenery refinements. All World 2 level and boss footage has now been supplied. v0.166 starts the interactive Pirate Ships reconstruction with source maps, loading and dialogue, source-matted independent sprites and scenery, independent source-fitted sky parallax, native movement/combat, first gem, actual damage, falls, Continue and save persistence. From an earned Chief clear, press Right at the Island selector to reach The Whirlpool, then confirm Pirate Ships. The footage starts at the World 2 selector, so the preceding unseen Chief transition is not claimed. A short continuous excerpt of the supplied stage audio plays provisionally with original same-game source event cues; the complete soundtrack is not yet isolated. v0.167 extends the source route through the galleon, both lower/upper decks and four genuine pirate defeats; still only part of this level. v0.168 recovers 619,964 cartridge bytes using an exact source-intro word dictionary; all 3,226 source frames, 6,426 native video refresh hashes and the original source audio callback stream are unchanged, freeing space for the remaining route. v0.169 adds the actual bow-to-third-vessel traversal in the same continuously scrolling world, source-matched three hang and seven pull cels, both real falls, fixed checkpoints and moving raft carry, three gems and four defeated pirates. Camera sky no longer clamps or stretches at the old boat limit. v0.170 extends the same navigable source playfield to the long rope raft and fourth hull. The original moving lid is reactive to actual sword contact, the next black pirate damages Sia and requires four genuine attacks, and the next green gem and blue pickup have distinct persisted state. The latter is not counted as a gem; further source magic behavior remains WIP. Prior 46 native gameplay states are exact, and the previous 576-column sky remains byte-identical. v0.171 restores the actual transient five-phase blue energy gauge, its transparent meter aperture, and the original source-repeated fifth hull; an additional green gem is independently reachable. The native QA route collects the optional earlier gem too (five green gems total at this point, whereas the source run shows four). Genuine reverse traversal and fixed cold resume preserve prior progress. The rest of the stage and later worlds are still work in progress, and the original unreleased binary has not been recovered.

### Historical World 1 highlight: Village Chief victory (v0.136)

![Actual native boss victory](proof/v0.136/boss-v136-master-victory.png)

## Development milestones — World 1

### Marine Village (v0.114) and contact refinement (v0.115)

| Original final crate | Source confrontation |
| :---: | :---: |
| ![Final crate](proof/v0.114/final-crate.png) | ![NPC dialogue](proof/v0.114/recorded-npc-dialogue.png) |
| **Source victory pose** | **Native recorded-route results** |
| ![Victory](proof/v0.114/recorded-actual-victory.png) | ![Results](proof/v0.114/recorded-source-recorded-results.png) |

*Actual native 240×160 mGBA captures.* [Full v0.114 emulator proof](proof/v0.114/), [previous pursuit boards](proof/v0.113/).

**v0.114:** The supplied Marine Village footage is playable through its actual source-supported conclusion: final crate and hut, both dialogue pages, victory and dynamic results. The source route reaches 23 gems and a 93 rating; both optional source pickups make 25 and 95 possible. Native time is player-driven and cold results persist. Six original ground-death cels, authentic life tally, genuine damage/fall, checkpoint and retry are independently tested. The results artwork is directly recovered from the supplied video with actual numeric values drawn at runtime. The Marine Village clip itself does not show the boss; the separately supplied World 1 Chief footage was used for the later encounter.

**v0.115 visual contact refinement:** Source-measured grounded rider placement on Marine Village’s rowboat and Mountain Tops’ moving decks. The original sprites now meet the visible deck interior instead of floating above the rim, preserving all logical terrain/landing, airborne, save and carry behavior. [Actual native before/after gallery](proof/v0.115/Lady-Sia-2-v0.115-native-contact-proof.png) · [Contact audit](proof/v0.115/).

**v0.116 sprite matte cleanup:** 26 source-confirmed stray background pixels removed from four grounded Marine death poses, without changing any other native frame pixel. [Actual mGBA before/after details](proof/v0.116/Lady-Sia-2-v0.116-native-fringe-proof.png).

**v0.117 cartridge expansion preparation:** 672,528 more bytes recovered without altering source artwork, audio, animation timing or the game engine. Native intro validation compared all 6,426 rendered refreshes and the complete audio callback stream against v0.116, byte-for-byte; all 3,226 source frames retain their exact presentation refresh. [Actual mGBA captures and verification](proof/v0.117/).

**v0.118 — World 1 boss, The Village Chief (entry milestone):** Native progression from a genuine Marine Village result now reaches the Island selector, source boss map and VS marker, loading, five source dialogue pages and the source-timed transformation, including the actual supplied transformation audio. Both live and cold-clear campaign handoffs preserve earned ratings and save slots. [Actual mGBA proof](proof/v0.118/). The recording obscures part of the HUD; the concealed portions are explicitly fitted from the visible source ornaments and Chief portrait, not claimed as recovered original pixels.

**v0.119 — First playable Village Chief combat:** Source-derived Super Sia and Chief sprites now move, jump, crouch, attack, block, take real damage and update the native health bars. Independent parallax follows the measured 99/154-pixel source shifts. Eleven source-matted cels/effects, source impact audio triggered only by actual hits, native foot contact, full scroll and reverse traversal are verified. [Actual mGBA fight screenshots](proof/v0.119/). Additional source attack/recoil animations remain WIP; defeat, reward and save/retry are implemented in v0.120, and original-source mixed battle audio is now playable in v0.123.

**v0.120 — Village Chief defeat and original reward:** Real player loss/Continue/retry, ten-hit native victory, all 18 original reward pages and the source Super Sia instruction. The earned unlock and pending dialogue persist across cold resets in a separate CRC-validated save journal. The actual recorded final-strike audio is triggered only by victory. [Native mGBA reward proof](proof/v0.120/). The battle remains work in progress, including further animation polish; source mixed audio playback was added in v0.123. No World 2 content is invented.

| Actual native boss defeat | Original reward instruction |
| :---: | :---: |
| ![Chief defeat](proof/v0.120/source-defeat.png) | ![Super Sia](proof/v0.120/reward-17.png) |

**v0.121 — Chief low sweep and recovery:** Two more source-derived Chief poses reproduce the original low kicking sweep, white impact arc, and grounded recovery. Both facings are verified from actual mGBA controller gameplay against the original source-color pixels. Lossless arena storage preserves every earlier source cel and frees 3,936 cartridge bytes despite the extra poses. [Native mGBA sweep and recovery proof](proof/v0.121/).

| Original-style low kick | Grounded recovery |
| :---: | :---: |
| ![Chief low sweep](proof/v0.121/right-sweep.png) | ![Chief recovery](proof/v0.121/right-recovery.png) |

**v0.122 — lossless cartridge recovery:** Seven static loading, map and results cards now use the existing native dictionary and BIOS LZ77 renderers. They preserve all original RGB555 source pixels, dynamic result digits, and the measured loading display duration. 366,776 net bytes were recovered, leaving 378,548 free bytes for further boss content. [Actual native emulator verification](proof/v0.122/). This storage-only milestone adds no new music or speculative content.

| Source loading | Source results |
| :---: | :---: |
| ![Loading](proof/v0.122/audit-loading.png) | ![Mountain Tops results](proof/v0.122/mountain-v69-source-native-results.png) |

**v0.123 — original-source boss audio:** The Chief fight and reward now play a directly extracted 21.564697-second repeating interval of the supplied recording (native 16,384 Hz PCM). Actual hit cues replace the mixed background briefly, music resumes at its clock-derived phase, and the saved mute option works through a cold restart. Actual native music wrap, reward decode and sound callback correlation are verified. No recreated music or isolated-stem claim. [Native proof](proof/v0.123/).

| Actual native source music loop | Native mute setting |
| :---: | :---: |
| ![Boss music wrap](proof/v0.123/wrap-native.png) | ![Audio off](proof/v0.123/native-mute-setting.png) |

**v0.124 — more distinct source combat animation:** Sia now alternates the sword strike with the observed grounded kick and spinning follow-through; the Chief alternates the source diagonal arm sweep with his low leg sweep. Both directions and the source-specific six/eight-refresh Sia phases are verified with actual controller input and exact source pixels. The native source audio remains integrated. [Native mGBA animation proof](proof/v0.124/).

| Sia ground kick | Spinning follow-through |
| :---: | :---: |
| ![Original source kick](proof/v0.124/sia-right-kick.png) | ![Original source spin](proof/v0.124/sia-right-spin.png) |

**v0.125 — Chief rising kick and cartridge recovery:** The diagonal arm sweep now transitions to the original rising kick against airborne Sia, followed by grounded recovery. Both facings and successful jump evasion are verified in the native game. Seven menu/Continue frames are now losslessly packed, leaving 140,792 bytes for further content; 27 actual previous menu and Continue captures remain pixel-identical. [Native mGBA proof](proof/v0.125/).

| Chief rising kick (left) | Chief rising kick (right) |
| :---: | :---: |
| ![Native rising kick left](proof/v0.125/rising-left.png) | ![Native rising kick right](proof/v0.125/rising-right.png) |

**v0.126 — Super Sia movement and source animation:** Native planted takeoff compression, airborne tuck/kick/return, landing compression and ready stance, plus three distinct sword sweep phases and recovery. Four additional actual source cels, both orientations and actual terrain contact are tested; the source combat audio and the earned reward persist. [Native mGBA player-animation proof](proof/v0.126/).

| Sia planted takeoff | Sia sword follow-through |
| :---: | :---: |
| ![Native takeoff](proof/v0.126/right-prepare.png) | ![Native sword phase](proof/v0.126/right-20.png) |

**v0.127 — Super Sia running and recovery:** The extended run stride now has its actual compact passing phase, a movement-local cadence in both directions, grounded directional crouch, planted stopping and original recoil recovery. Three more exact source cels, no released-input drift, prior attack sequences and real source audio are verified. [Native mGBA running and recovery proof](proof/v0.127/).

| Extended run stride | Compact passing stride |
| :---: | :---: |
| ![Native extended stride](proof/v0.127/right-1.png) | ![Native passing stride](proof/v0.127/right-22.png) |

**v0.128 — Both combatants:** The Chief approaches with the complete four-part observed walk rather than a sliding pointing stance. Super Sia now alternates her source airborne kick and actual upper/lower aerial sword, including the sword's finish at ground contact. Five additional source cels, both facings, real movement and grounded contact are verified. [Native mGBA proof](proof/v0.128/).

| Chief source wide stride | Sia aerial sword lands |
| :---: | :---: |
| ![Native Chief stride](proof/v0.128/chief-left-26.png) | ![Native aerial sword](proof/v0.128/sia-landing-28.png) |
 
**v0.129 — Super Sia animation refinement:** The actual grounded kick now turns through the source side-on spin before the existing back-facing phase. The aerial sword includes its original falling final slash, and an actual midair hit now plays the source recoil through the trajectory and planted recovery. Chief decisions, hit rules, physics, and supplied audio are unchanged. [Actual native mGBA proof](proof/v0.129/). Work in progress.

| Source side-on spin | Source falling sword finish |
| :---: | :---: |
| ![Native Sia spin](proof/v0.129/left-29.png) | ![Native sword finish](proof/v0.129/left-30.png) |
| **Source airborne recoil** | **Native planted recovery** |
| ![Native recoil](proof/v0.129/recoil-air.png) | ![Native recovery](proof/v0.129/recoil-plant.png) |
 
**v0.130 — Source transition timing:** A late aerial kick now compresses and recovers at deck contact instead of morphing into a ground spin mid-attack. The falling sword finishes into the original planted recovery and then ready stance. Ground kick, half-turn and back-facing spin have the source 6/6/4-refresh cadence. Eleven actual native source-color animation captures; no changes to Chief mechanics or collision rules. [Native mGBA proof](proof/v0.130/).

| Aerial kick contact | Planted sword recovery |
| :---: | :---: |
| ![Native aerial kick](proof/v0.130/kick-land-6.png) | ![Native planted recovery](proof/v0.130/sword-land-23.png) |

**v0.131 — Source Chief leap and landing:** The low sweep now retracts and, when Sia retreats out of close range, the Chief repositions using five distinct source cels (F1228, F1230, F1235, F1237, F1240). The jump has a measured airborne trajectory, forward movement and grounded landing in both facings, without adding an unsupported hit. Native tests verify source colors, complete movement, no phantom hit, and unchanged campaign saves. [Actual mGBA captures](proof/v0.131/).

| Retracting sweep | Tucked takeoff | Airborne apex | Descent | Grounded landing |
| :---: | :---: | :---: | :---: | :---: |
| ![Retract](proof/v0.131/boss-v131-right-32.png) | ![Tuck](proof/v0.131/boss-v131-right-33.png) | ![Apex](proof/v0.131/boss-v131-right-34.png) | ![Descent](proof/v0.131/boss-v131-right-35.png) | ![Land](proof/v0.131/boss-v131-right-36.png) |

**v0.132 — Source Chief damage reaction:** Actual successful hits now use the raised-palm, head-back, knee-bent recoil visible in F969 and the repeated F1264 exposure rather than the shield pose. The source fight's brief white impact star appears only during a genuine aerial-strike hit; facing is latched during recoil. Native mGBA tests demonstrate real ground and airborne damage, left/right mirrored source colors, the intact hit/HP/audio rules, and return to normal behavior. Seven prior captures change only within the Chief's rendering rectangle; the rest of each frame matches exactly. [Actual native proof](proof/v0.132/).

| Aerial kick contact | Chief recoil | Aerial sword contact | Ground hit |
| :---: | :---: | :---: | :---: |
| ![Kick impact](proof/v0.132/boss-v132-left-air-flash.png) | ![Chief recoil](proof/v0.132/boss-v132-left-air-recoil.png) | ![Sword impact](proof/v0.132/boss-v132-right-air-flash.png) | ![Ground strike](proof/v0.132/boss-v132-left-ground-recoil.png) |

**v0.133 — Source-matched aerial contact:** The visible aerial kick and upper/lower/finishing sword arcs now drive fitted contact regions, instead of a generic horizontal range and minimum height. A high kick can reach the Chief’s head at native Sia anchor Y64 (both directions); a late kick that never extends before landing cannot do invisible damage, even within the previous hit range. The target's actual vertical position and stance matter. Mirrored wrong-facing kicks miss. Native tests verify real input, one HP debit and impact cue, genuine whiffs, and unchanged campaign saves. Ground attacks and Chief offensive contact are still pending further calibration. [Actual native proof](proof/v0.133/).

| High head kick (left) | Close landing miss | High head kick (right) | Facing-away miss |
| :---: | :---: | :---: | :---: |
| ![Head contact](proof/v0.133/boss-v133-left-high-contact.png) | ![Landing miss](proof/v0.133/boss-v133-left-landing-miss.png) | ![Mirrored head contact](proof/v0.133/boss-v133-right-high-contact.png) | ![Facing-away kick](proof/v0.133/boss-v133-wrong-facing-miss.png) |

**v0.134 — Grounded strike contact:** The visible upper/lower/return sword arcs, extended boot and half-turn/back spin now use their individual fitted contact regions and shared animation clock. A real folded-shield block prevents damage. At the old generic 59px range, the extended boot visibly falls short; the later longer side-spin reaches the Chief and deals one hit, not two. Both ground strike facings, wrong-facing misses, actual guard, damage and complete win/retry/reward regression are tested. The Chief's own attack collision and variants remain to be refined. [Actual native proof](proof/v0.134/).

| Ground sword | Ground kick | Actual shield block | Boot misses at edge | Later spin lands |
| :---: | :---: | :---: | :---: | :---: |
| ![Sword hit](proof/v0.134/boss-v134-left-sword.png) | ![Kick contact](proof/v0.134/boss-v134-right-kick.png) | ![Real guard](proof/v0.134/boss-v134-real-block.png) | ![Short boot](proof/v0.134/boss-v134-edge-kick-miss.png) | ![Spin hit](proof/v0.134/boss-v134-edge-spin-hit.png) |







**v0.135 — Chief offensive contact and source attack variety:** The Chief now uses the horizontal arm sweep, diagonal sweep, low kick, front rising strike and high back uppercut with source-derived distinct poses. The active displayed pose determines the fitted contact region, so a high jump genuinely clears the low sweep while a high uppercut can strike airborne Sia. Both directions, single-hit damage, recovery and audio triggers are verified from native controller gameplay. The crouch behavior and attack selection are reconstruction choices, not recovered original engine logic. [Actual native proof](proof/v0.135/).

| Horizontal sweep (left) | Low-sweep dodge (right) | Airborne uppercut hit (left) |
| :---: | :---: | :---: |
| ![Horizontal sweep](proof/v0.135/boss-v135-left-horizontal.png) | ![Actual low dodge](proof/v0.135/boss-v135-right-low-dodge.png) | ![Airborne uppercut impact](proof/v0.135/boss-v135-left-uppercut.png) |

**v0.136 — World 1 boss footage milestone:** The Chief's source raised-elbow uppercut preparation (F873) and retracted two-fist horizontal preparation (F886) now precede their active strikes, with both facings verified from native controller input. A complete independent native encounter uses a real low-sweep jump dodge, genuine ground sword and kick plus aerial kick and sword hits, and wins with ten hits and nine HP. The actual 18-page reward and durable Super Sia unlock are checked after a cold reset; the separate native loss/retry and earlier campaign regressions remain intact. This is a source-supported reconstruction milestone, not a claim of original engine code or a finished full game. [Native mGBA screenshots and verification](proof/v0.136/).

| Horizontal windup | Uppercut windup | Actual boss victory | Cold unlock |
| :---: | :---: | :---: | :---: |
| ![Horizontal windup](proof/v0.136/boss-v136-right-horizontal-windup.png) | ![Uppercut windup](proof/v0.136/boss-v136-right-uppercut-windup.png) | ![Boss victory](proof/v0.136/boss-v136-master-victory.png) | ![Cold saved reward](proof/v0.136/boss-v136-master-cold-unlock.png) |

**v0.137 — Visible damage and recovery:** Sia now holds the source recoil pose while struck, cannot cancel the impact into another attack or movement, recovers through the planted stance, and visibly reacts to the final lethal hit before the original Continue screen. A native controller test takes ten actual independent hits, reaches zero HP and retries without corrupting the earned campaign save; the prior mixed-strike victory and cold unlock remain intact. [Native damage screenshots and detailed verification](proof/v0.137/). Boss polish remains work in progress.

| Actual impact | Sustained recoil | Planted recovery | Actual Continue |
| :---: | :---: | :---: | :---: |
| ![Impact](proof/v0.137/boss-v137-impact.png) | ![Recoil](proof/v0.137/boss-v137-sustained-recoil.png) | ![Recovery](proof/v0.137/boss-v137-recovery-plant.png) | ![Continue](proof/v0.137/boss-v137-game-over.png) |

**v0.138 — Genuine neutral stance:** The formerly mislabeled idle pose was in fact a source damage pose. Sia now stands in the original source-ready stance at full health, visibly recoils only on actual damage, plants her feet and returns to a genuine neutral stance. The native test verifies all 2,069 source-ready pixels in both facings, 2,354 visible recoil pixels, one real HP deduction and an unchanged save. [Native proof and source evidence](proof/v0.138/).

| Full-health stance | Actual damage | Recovery |
| :---: | :---: | :---: |
| ![Neutral](proof/v0.138/boss-v138-right-neutral.png) | ![Recoil](proof/v0.138/boss-v138-actual-recoil.png) | ![Neutral after hit](proof/v0.138/boss-v138-recovered-neutral.png) |

**v0.139 — Genuine Continue across World 1:** Bayou now uses the source-derived animated Continue countdown instead of the earlier generic menu. Marine correctly returns to Marine on retry, and the Chief uses the complete original four-stage dice reaction. Actual native three-life losses, timeout/cold decline and retry are verified, preserving earned saves. Mountain Tops' observed map/zoom stays intact. [Native Continue proof](proof/v0.139/). Level 1's lives system remains a separate WIP milestone.

| Source Continue countdown | Actual acceptance | Actual Chief retry |
| :---: | :---: | :---: |
| ![Countdown](proof/v0.139/bayou-v139-ten.png) | ![Acceptance](proof/v0.139/bayou-v139-accept-4.png) | ![Retry](proof/v0.139/boss-v139-retry.png) |

**v0.140 — Level 1 lives, genuine Continue and saved retry:** Level 1 now debits lives for genuine fatal damage or a void fall, shows the source life portrait during recovery, and uses the original animated Continue after three losses. Backwards-compatible save flags persist lives; accepting restores three lives and health without deleting earned gems; decline or timeout leaves pending state intact. Actual native warm/cold loss and retry verified. [Level 1 proof](proof/v0.140/). The earliest-level lifecycle is fitted from the later observed source behavior.

| Two lives | Original Continue | Warm retry |
| :---: | :---: | :---: |
| ![Two lives](proof/v0.140/level1-v140-life-2.png) | ![Continue](proof/v0.140/level1-v140-continue-ten.png) | ![Three lives](proof/v0.140/level1-v140-warm-continue-three.png) |

**v0.141 — Authentic damage-bar animation:** The real hit deducts exactly one health cell and now presents the retained two-phase source green cell, low-red damage fragments, and the original warning transition at five health after about 24 native refreshes. The Chief's final cell visibly drains in the three observed source phases (4, 6, 2 refreshes) before the defeat screen, instead of freezing a partially lost cell during reward preparation. Genuine damage, attacks, audio triggers and retry remain intact, as do the unlock and earned saves. [Actual native proof and source evidence](proof/v0.141/).

| Sia hurt: green retained cell | Five health: red warning | Chief final cell disappearing |
| :---: | :---: | :---: |
| ![Real wound](proof/v0.141/boss-v141-sia_green_a.png) | ![Warning](proof/v0.141/boss-v141-sia-five-red.png) | ![Final drain](proof/v0.141/boss-v141-chief_final_b.png) |

**v0.142 — Source-supported aerial follow-up:** The supplied Chief footage shows a same-facing extended kick, tuck and second kick in one jump (F966–977). A fresh late B press now fits that observed movement, without held-button auto-repeat, immunity bypass or an unintended sword/ground spin. Both facings, two actual contact hits after immunity, source-color flash and unchanged earlier saves verified. Original button input is not visible in the footage. [Native proof](proof/v0.142/).

| First real kick | Second real kick |
| :---: | :---: |
| ![First contact](proof/v0.142/boss-v142-contact-first.png) | ![Second contact](proof/v0.142/boss-v142-contact-second.png) |

**v0.143 — Lossless cartridge-capacity recovery:** 428,920 net bytes recovered while preserving the original Bayou camera/index stream, all 202 native Bayou screenshots and the exact earned battery. The existing instruction-RAM decoder budget is retained; Marine uses its byte-identical native decoder. Real warm Bayou → Marine → Bayou menu transitions match five pictures and all saved batteries against v0.142. No new areas or music. [Actual native proof](proof/v0.143/).

**v0.144 — Source-observed vertical boss camera:** the near dock tracks the aerial camera by up to 15 pixels while distant architecture moves by up to 9 pixels. 4,443 newly visible source RGB555 pixels retain coordinates in 220 supplied-video exposures; the response curve is fitted, not the recovered original executable. Native controller edges are sampled while rendering, the double kick still lands twice only after target immunity, and the final Chief health-cell sequence retains its exact 4/6/2 refresh timing. 170 real combat screenshots and 55 successive camera callbacks match independent source projections. [Actual native proof](proof/v0.144/). No new areas or music; work in progress.

**v0.145 — Sia locomotion first:** the actual source F1014/F1016 extended-stride translation corrected a false five-pixel art-root slide; literal source masks and colors are preserved. Normal direction starts with the observed low launch, fitted 1.75px/native extended stride, distinct non-skippable compact pass, planted jump preparation/landing and immediate held-direction resume. Foot art aligns to independently measured near-dock source roots y117/118/120 while logical collision remains y116. Native continuous stand/run/moving jump/landing/resume/stop in both facings checks source projection, world ground contact and all 2,271 observed boot pixels. [Real native proof](proof/v0.145/). Wider arena and new worlds postponed until movement satisfactory; overall WIP.


**v0.146 — Source-observed directional apex:** original F753 retains 1,317 visible RGB555 pixels; the distinctive diagonal airborne tuck repeats in six registered source exposures. The original upper portion is obscured, so this partial asset is selected only at the safe, camera-clipped directional apex. Actual native right/left takeoff, tuck, descent, landing, resume and stop are checked with 212 exact source-projected native captures; existing physics, real boss damage, dodge, Continue and campaign save behavior retained. [Real native proof](proof/v0.146/). Sia movement remains WIP, with jump cadence the next focus.

**v0.147 — Source-fitted jump movement:** four independently registered original source jumps show a shallower, longer arc than the old fit (14.03 → 3.46 px RMS residual; all four whole-jump held-out comparisons improve with nuisance art roots fitted on the other three). Actual native 53-refresh jump in both directions, safe visible source apex tuck, planted landing and immediate held-direction resume; actual rising/low dodge timings, uppercut damage, ten-hit loss and earned victory remain genuine. 234 independently source-projected native captures. [Real native proof](proof/v0.147/). Still WIP, no new music or World 2 areas.

**v0.148 — Original grounded combat alignment:** six grounded sword/kick source roots register y117–119 relative to the original deck while the logical floor remains y116. The visible active strike boxes follow that source art. Actual native both-facing six-attack sequence, 164 exact boot-row pixels, 62px real short-kick miss then longer spin hit once, and 246 independently source-projected native images. [Real native proof](proof/v0.148/). No new world or music; WIP.

**v0.149 — Original kick art-root travel:** two repeated source stationary kick cycles consistently show the extended/follow-through root 5–6 px backward and spin root 2 px backward relative to ready. The fitted native art and hitbox roots now follow this while logical player x stays unchanged. Actual both-facing source boot, active contact and original boss controls verified, 258 independently projected native captures. [Real native proof](proof/v0.149/). Still WIP, no new music or World 2 areas.

**v0.159 — Original grounded landing and source deck roots:** exact four-refresh source pose at actual swept contact in Mountain Tops and Marine Village (both facings, stationary/moving, moving board/boat). Lossless compact Marine lower sprite hardware rectangle avoids a renderer deadline without altering pixels. 10 actual native landing captures, 197 matched source-pose historical changes, all 202 isolated Bayou frames and 22 saved input handoffs unchanged. [Current native proof](proof/v0.159/). Work in progress.

**v0.160 — Marine Village original wreck restoration:** 825 missing source-confirmed indices across three pursuit banks; 25 real native before/after captures, all 11,441 changed pixels match the projected overlay. All 11 earned save snapshots remain unchanged. [Current native proof](proof/v0.160/). Work in progress.

**v0.161 — Authentic Marine Village pursuit:** 203 registered source actor roots/nearest original poses and 53 explicitly fitted gaps. Real runner movement, grounded waits and uninterrupted final dialogue exit. 102 actual old/new native captures, 98,385 runner-only changed pixels and 11 unchanged earned saves. [Current native proof](proof/v0.161/). Work in progress.

**v0.158 — Original ordinary air-motion order:** Bayou, Mountain Tops and Marine Village now select the actual source takeoff then descent pose; only six selector bytes change. 12 actual both-facing native source projections, 53 matched historical main and four isolated Bayou captures demonstrate only expected pose pixels, verified genuine companion/HUD overlap, and unchanged saves/physics/audio. [Native proof](proof/v0.158/). Work in progress.

**v0.157 — Additional source-confirmed edge cleanup:** 11 further original stride background pixels removed, 30 verified total over both cleanup milestones. Exact source patch registration, 64 direct native captures and 60 historical plus ten isolated Bayou recaptures confirm no unrelated changes. The cartridge differs only at 11 transparent OBJ indices; code/audio/geometry unchanged. [Current native proof](proof/v0.157/). Work in progress.

**v0.156 — Source-confirmed edge cleanup across World 1:** 19 background texels removed from shared ordinary Sia stride, independently confirmed against contrasting actual footage and nearby revealed world texels, stable under plausible ±1-pixel registration. 64 direct native captures and 26 matched-state historical frames, six isolated Bayou frames, zero unrelated pixel changes; complete cartridge differs by only 19 transparent OBJ indices, with code/audio/geometry unchanged. [Native before/after proof](proof/v0.156/). Work in progress.

**v0.155 — Ordinary Sia eight-phase Level 1 running:** two complete source cycles (56 actual exposures), 54 fitted native refreshes, authentic wall-block idle and reversal, sixteen exact native projections, six old/new same-state pairs with zero scenery changes, 24 identical opening callbacks, and ten prior save files byte-identical. All four World 1 levels now use independently registered ordinary stride. [Native proof](proof/v0.155/). Work in progress.

**v0.154 — Ordinary Sia eight-phase Mountain Tops running:** independently registered all eight poses in source F723–749, fitted to 54 native refreshes. Sixteen exact native projections, 38 old/new capture pairs with zero scenery changes, 22 byte-identical campaign save handoffs and identical clear results; passive cable contact/idle preserved. [Native proof](proof/v0.154/). Work in progress.

**v0.153 — Ordinary Sia eight-phase Bayou running:** independently registered all eight poses in supplied frames 562–589, fitted to 56 native refreshes. Exact 16 native pose projections, 17 old/new capture pairs with zero scenery changes, 202-frame isolated campaign and byte-identical full-clear save, passive raft carry remains idle with unchanged contact. [Native proof](proof/v0.153/). Work in progress.

**v0.152 — Ordinary Sia eight-phase Marine running:** four more recovered source cels, plus two existing poses formerly absent from Marine’s two-pose loop; fitted original 54-refresh motion only during actual ground travel, grounded contact and zero physical drift. Both facings, exact 16 native sprite projections and 62 verified changed historical native captures, no changes beyond Sia’s silhouette. [Native proof](proof/v0.152/). Work in progress.

**v0.151 — Source-aligned sword root:** two independently registered original source cycles agree on the five relative horizontal offsets (12, 1, 0, 7, 9 pixels), mirrored for both facings. Sia’s artwork and active strike origin follow that motion without changing her physical position. 278 exact source-projected native captures; native fight, miss, block and retry regression. [Real native proof](proof/v0.151/). WIP; no new areas or music.

**v0.150 — Original five-stage sword motion:** two recovering literal source cels F827 wind-up and F708 initial slash, 5,018 exact visible RGB555 pixels. Original repeated 17–18 exposure cycle now fitted to 34 native refreshes: wind-up, first slash, low sweep, upper arc and return. Genuine actual both-facing no-hit sequence, source contact/blocks and complete native win/loss unchanged. 268 source-projected native captures. [Real native proof](proof/v0.150/). WIP; no new areas or music.

**Campaign plan:** four worlds, each comprising four levels followed by a boss (20 stages), as described by the project owner. The supplied footage confirms the first world's boss. A further lossless intro packing pass recovered 196,784 bytes for this milestone; further cartridge storage recovery is planned.

## Earlier gameplay

| Title screen | World 1, Level 1 |
| :---: | :---: |
| ![Native GBA title screen](proof/readme/title.png) | ![Level 1 platforming and scenery running on mGBA](proof/readme/level-1.png) |
| **World 1, Level 2 — Bayou** | **World 1, Level 3 — Mountain Tops** |
| ![Bayou ledge traversal running on mGBA](proof/readme/level-2.png) | ![Mountain Tops optional upper bridge running on mGBA](proof/readme/level-3.png) |

*Earlier actual screenshots from the reconstruction running in mGBA, displayed at 2× native resolution.*

## About the project

*Sword of Sia* was the planned sequel to *Lady Sia*, developed for the Game Boy Advance by RFX Interactive and intended for publication by TDK Mediactive. It was cancelled in 2003, apparently very close to completion; Papacube's description of the surviving build indicates that the game was finished but never commercially released.

The goal of this project is to bring that lost experience back as faithfully as possible in the form of a **genuinely playable, native Game Boy Advance game**. Rather than simply recreating a few scenes, I want to reconstruct the complete experience, from the introduction and menus to the final boss and ending, with the attention to detail and polish that a commercial GBA release would have deserved. This is a reconstruction, not the original game binary or a video playback project.

### The surviving footage

The primary reference is authentic gameplay footage recorded and published on YouTube by **Papacube**. As far as I know, the footage documents the only known surviving playable copy to have surfaced publicly. No public ROM dump of that copy is known to me, and a public release may never happen. Even so, having genuine footage of this near-finished build is far better than having no record of it at all. It offers an invaluable opportunity to study how the game looked, played and progressed, and I am grateful to Papacube for making that footage available. Papacube (Michaël Garcini) also lists graphics work on the GBA sequel in his [public RFX professional profile](https://viadeo.journaldunet.com/p/michael-garcini-4537278). This does not imply endorsement or direct provision of the reconstruction.

- [Papacube — Lady Sia 2 GBA: unreleased game overview](https://www.youtube.com/watch?v=IsTmiTFK1vk)
- [Papacube — World 1, Level 4: The Marine Village gameplay reference](https://www.youtube.com/watch?v=J6Ew1h0FXJU)
- [Papacube — Last boss, ending and credits](https://www.youtube.com/watch?v=17WG19IjmI8)
- [ESRB — original Game Boy Advance title and publisher record](https://www.esrb.org/ratings/8712/sword-of-sia-lady-sia-2/)
- [Unseen64 — historical information on the cancelled sequel](https://www.unseen64.net/2010/05/13/sword-of-sia-lady-sia-2-gba-cancelled/)

### Development approach

For transparency, I am using an **AI development agent** to help build the reconstruction. My role is to direct the work, supply the authentic gameplay footage, review the results and guide the project toward the original game's quality. This approach has been much smoother and more productive than my earlier attempts: instead of rushing through the entire game, we work through each section carefully, refine its presentation and mechanics, and verify playable milestones with real controller input in mGBA before publishing them.

The priorities are:

- Match the original game's sprites, backgrounds, animation, scrolling and presentation using the surviving footage as evidence.
- Recreate movement, terrain contact, combat, hazards, collectibles, puzzles, and progression so the game is genuinely interactive.
- Preserve the original feel of the menus, checkpoints, lives, Game Over and save files.
- Use supplied audio material where available and verify its gameplay triggers; document source limitations rather than invent missing music or claim exact audio stems.
- Verify every milestone on the native GBA emulator and keep the source, progress history and actual gameplay proof available in this repository.

Where footage does not expose a detail or an internal mechanic, its reconstruction is explicitly fitted rather than presented as recovered original code.

## Current progress

| Section | Status |
| --- | --- |
| Title, introduction and interactive menus | Implemented and playable |
| World 1, Level 1 | Source-supported walkthrough reconstructed through results |
| World 1, Level 2 — Bayou | Source-supported walkthrough reconstructed through results |
| World 1, Level 3 — Mountain Tops | Source-supported walkthrough reconstructed through results, with observed alternate routes and core gameplay continuity |
| World 1, Level 4 — The Marine Village | **Source-supported walkthrough reconstructed through results:** moving boats, rope tray, ladders, switches, creature sequence, guards, checkpoint/retry, pursuit bridges and cargo, both final dialogue pages, source victory and native results. Recorded 23-gem/93-rating and optional 25-gem/95-rating routes verified. |
| World 1 boss — The Village Chief | Source-supported encounter reconstructed through native defeat, retry, victory and persistent Super Sia unlock, including distinct source attack preparations and active contact; original-source mixed audio preserved. |
| Worlds 2–4 and ending | Pending reconstruction |

See [Latest gameplay](#latest-gameplay) for the current movement/combat milestone. The full campaign is still under reconstruction.

- [Current native emulator proof (v0.161)](proof/v0.161/) · [Marine Village result (v0.114)](proof/v0.114/)
- [Visual quality gate](VISUAL-QUALITY.md) · [Cross-level animation checklist](ANIMATION-QUALITY.md)
- [Level 3 final source and native gameplay audit](LEVEL-3-FINAL-AUDIT.md)
- [Development history and detailed milestones](DEVELOPMENT-HISTORY.md)
- [Project roadmap](LADY-SIA-2-ROADMAP.md) · [Level 2 roadmap](LEVEL-2-ROADMAP.md) · [Level 3 roadmap](LEVEL-3-ROADMAP.md) · [Level 4 roadmap](LEVEL-4-ROADMAP.md)

**Returning players:** `CLEAR` and its gem count on the file picker refer to Level 1. Select **Continue**, then press **A** or **Start** at the Level 1 results to follow the Bayou handoff. Do not select **New Game** to resume a saved campaign.

## Build and test

The reconstruction is implemented in C and ARM assembly for the Game Boy Advance. The packed runtime assets and verified checkpoints in this repository are sufficient to build the current reconstruction; the original recordings are not included.

With Python 3, NumPy and the ARM bare-metal GCC/binutils toolchain installed:

```sh
python3 restore_assets.py
ARM_TOOLCHAIN=/usr/bin sh build.sh
```

Open the resulting `lady-sia-2-pilot.gba` in mGBA. To run the native regression suite, install a native C compiler and C standard-library headers, NumPy, Pillow, SciPy and the mGBA libretro core, then run:

```sh
ARM_TOOLCHAIN=/usr/bin \
MGBA_LIBRETRO=/usr/lib/x86_64-linux-gnu/libretro/mgba_libretro.so \
bash qa/ci_validate.sh
```

See the [GitHub Actions validation workflow](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml) and [validation details](.github/VALIDATION.md).

**Core controls:** D-pad to move, A to jump, B to swing the sword, Up/Down to climb, Start to pause and save. Additional interactions and spells are introduced by the reconstructed in-game tutorials.

## Credits and disclaimer

- **Original game:** RFX Interactive and TDK Mediactive.
- **Original gameplay reference:** Papacube, whose publicly shared footage made this reconstruction possible.
- **Reconstruction project and preservation brief:** Dynamon91, with AI-assisted implementation and emulator verification. See [the project’s preservation prompt](preserve%20prompt).

This is an unofficial fan reconstruction, not the original unreleased ROM, and is not affiliated with or endorsed by the original developers, publisher, or footage creator. The original game, characters, art and music remain the property of their respective rights holders.

Thank you for taking the time to check out this project. It is still a work in progress, and I hope it will eventually allow fans of *Lady Sia* and the Game Boy Advance to experience what this unreleased sequel could have been. Please explore the screenshots, follow the development history and check back for future verified milestones.

### Reproducible checkpoint builds

Restore assets only in a fresh checkout pinned to the intended commit (or a saved source checkpoint ZIP). The restoration script overlays generated source/assets; do not run it over uncommitted changes. The native validation workflow records the ROM and test evidence.
