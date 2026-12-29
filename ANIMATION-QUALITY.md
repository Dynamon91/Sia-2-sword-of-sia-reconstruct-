# Cross-level animation checklist (work in progress)

A native, interactive reconstruction must not merely show accurate still frames. The source footage defines observed movement; the game's independently running states and controller tests define the current implementation. Each future repair should note the source frame range, fitted masks, native states and actual visual test.

| Stage | Existing native motion already tested | Further accuracy work |
| --- | --- | --- |
| Title / intro | Native title size/prompt timing, all 3,226 intro frames and source PCM | Keep menu transitions and overlay repairs intact; improve any visibly fitted missing art. |
| Level 1 | Walking, sword/charging, jump, crouch/climb/hang/pull, birds, companion, boars, source conifers/tree sway, moving clouds, spells, checkpoint effects | Revisit all source action transitions, enemy recoveries, foliage and hanging props in stationary-camera footage. |
| Level 2 — Bayou | Scrolling near/far forest, water, lilies, raft/boat motion, tentacle and flying/ground enemies, ladders, ropes, spell and retry effects | Repair remaining source-occluded forest joins and inspect actual foliage/fog/lantern/character/enemy animation temporal evidence. |
| Level 3 — Mountain Tops | Independent source-measured sky and fog, ladders, cable/lift boards, bird/archer/guard and projectile states, checkpoints, death/retry | Revisit exposed near/far cliff masks, vegetation and enemy recovery transitions; preserve actual platform movement. |
| Level 4 — Marine Village | Four independent water phases, both scrolling layers and independent actual guards, Sia, companion, damage/retry. v0.82 registers the lower water/shadow at near speed and adds F526/F542/F550 guard wind-up/extension/true-white hit. | Clean any remaining masked sky and scenery joins, recover observed pose transitions; then continue boat, ladders and later observed objects. |

All rows remain subject to visual comparison; no claim that every missing animation across the project is already restored. The source itself does not reveal the original internal logic or every hidden pixel. Keep these notes current with each new source video and milestone.
