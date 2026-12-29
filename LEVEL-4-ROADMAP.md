# World 1, Level 4 — The Marine Village (Seaport) (WIP)

The newly supplied reference is 152.137143 seconds / 4,564 frames at 30 fps, SHA-256 `84d90c1d6bd19ca56518a8a2ab4fc6cc7d767190dea0cf45a1db2c292ce1da8b`. The original recording remains private; only runtime reconstruction assets and validation are included.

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
