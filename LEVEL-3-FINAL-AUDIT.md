# World 1, Level 3 — Mountain Tops: source-supported completion audit

**Scope:** the complete supplied Mountain Tops video, not the original game's source code or unseen routes. The three original parts were rejoined and verified against SHA-256 `d219613580e0fd194c40a66420ec2bffc235cad0facbc1dfdb2ab660024998ef`. The 435.188390-second recording contains 13,053 indexed frames. Original media remains private; no recording overlays are included in the game's assets.

A final chronological review sampled the full recording every 150 frames (89 captures including the last frame), supplemented by the earlier densely registered source ranges and the last 153 frames sampled every six frames. The source contains several attempts, including actual deaths, continued play, a lower detour and the successful final traversal; one successful path alone would not represent the whole recording.

| Source frames (approx.) | Observed content | Native reconstruction / verification |
|---|---|---|
| 0–450 | Island map, zoom, loading, companion dialogue and opening ledge | v47–48 opening, actual map selection, zoom, four dialogues, controller gameplay |
| 450–1500 | First two ladders, nest/flyer, lower shelf, sword and hit reactions, skulls, third ladder and floating islands, guarded rock arch | v47–51 native ladder catch/release/reverse, enemy contact and defeat, pickups, real falls |
| 1500–2290 | Fourth ladder, heart, plank crossings, bow and mace encounters, diagonal arrow death, loading and full retry | v52–54 actual swept leading-tip/weapon/body collisions, observable collapse and life tally, retry with durable life debit |
| 2300–2670 | Alternate upper bridge, second green gem, whip guard and lower rock archer | v70 independent optional pickups, whip/arrow evasion, reverse hang/pull and cold return |
| 2670–4650 | Repeated opening and lower route, second sequence of cliff and cave bridges, nest, jumping, climbing, upper guards/archers, blue orb | v55–57 actual accessible platforms, ladders five to eight, four independent upper enemies, native pickups and collisions |
| 4650–6600 | Red birds, checkpoint flashes, moving cable, heart, stone islands, spike/wheel, two lifts and archers; later cliff and cave approach | v57–68 source-specific animation and timed moving board/lift traversal, backtracking and retry; actual checkpoint rollback |
| 6600–7360 | Lower ladder/deck, pursuing red nest bird, independent lower sword guard, lower archer and heart, two descending/lifting boards, fog and fall | v71–73 distinct source guard/cels, bird pursuit and retreat, native lower branches, backtracking, independent foreground fog and source Continue transition |
| 7420–7800 | Illustrated Continue? sequence, countdown, map and loading, repeated opening dialogue | v70 source countdown/acceptance art and provided audio excerpts; actual quit, timeout and checkpoint/new attempt recovery |
| 7800–9500 | Successful repeated early section through the upper cave and ladders | v47–56 same implemented persistent environment and independent encounters; optional paths remain accessible |
| 9500–12180 | Checkpoint and bird fight, repeated board/lift paths, new gems, lower archer death/retry, sky and cliff scrolling | v57–66 actual source statue/flash, moving ropes/boards and alternate missed pickups, source death and checkpoint restoration |
| 12180–12942 | Final cave/ladders, flying enemy and three independently moving cable boards, final landing and victory pose | v67–69 source cave support, upper flyer, three genuine board landings, final victory and native results; v74–76 independent far/cloud and sky rendering |
| 12942–13038 | Original variable results view and final recording fade | v69 actual native results calculated from earned state and frozen across cold restart, not copied source numbers; game waits for a real exit input rather than ending like the video |

## Gameplay continuity and test scope

The source successful attempt ends with **02:12, 18 gems, 15 skull points, 10 health points, 25 energy points, rating 68**. This is the recorded player's outcome, not a level maximum or a fixed target score. Other attempts reveal extra reachable pickups. The reconstructed main tested route collects 23 gems and four skulls; the earlier alternate bridge includes two independent additional pickups. The rating is calculated from the actual route, health, energy and skulls.

The three source blue-orb pickups and energy meter are present. No clear charged cast was identified in the full Mountain Tops footage. To preserve established controller semantics from the earlier levels, v0.77 adds the inherited source charge poses, directional aim and released orb. This is a fitted gameplay-continuity feature, not a claim that the original Level 3 cast or internal thresholds were recovered. Small/medium/full charge, one contact per projectile, actual damage, defeat, cold resource persistence, spent-energy result and checkpoint rollback are verified by input-only native tests.

All 50 native regression tests passed, including 15 linked Bayou segments and 22 separately audited Mountain Tops save handoffs. The final unspent native route earned 23 gems, 20 skull points, 5 health points, 25 energy points, rating 73; the fitted spent-energy route produced rating 48. [SHA-256 handoff manifest](proof/v0.77/native-save-chain.json). The native controller tests use a fresh Bayou clear and actual save handoffs; this is a segmented route with cold resumes and retries, not an uninterrupted real-time run. The older journal stores no historical elapsed ticks until migration to the extended journal, and checkpoint retries can reset the level timer. Accordingly the native test result time is partial and is not compared with the recording's 02:12. Earlier legacy saves and other slots remain intact.

## Remaining fidelity limitations

- The original game binary, original engine, hidden pixels and exact internal collision/AI rules are unavailable. Inferred rules or occluded terrain are fitted from observed source detail.
- Source audio is supplied mixed footage, not isolated stems. The game uses an exact short continuous source music passage and source-matched/reused cues; the complete original isolated soundtrack and every foley trigger cannot be established from this recording. No missing musical passage has been reconstructed.
- The recording overlay is absent in the native render; source obscured areas are fitted. A real GBA 15-bit palette and fixed-point movement impose hardware-specific differences.
- Native mGBA tests are not physical cartridge or console testing. The remaining levels and ending are **work in progress** and require their own footage.

