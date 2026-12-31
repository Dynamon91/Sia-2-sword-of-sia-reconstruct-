# v0.139 — shared genuine Continue and retry polish (work in progress)

The supplied Mountain Tops video includes the game's original Continue? countdown and acceptance animation (F7435–7510). The same source-derived sequence now replaces Bayou's reconstructed generic Game Over menu; Marine returns to its own checkpoint/opening rather than incorrectly showing the Mountain Tops map; and the Chief fight uses the complete four-part dice acceptance (44 refreshes, rather than the previous shortened 12). The original Mountain map/zoom flow is retained where observed in Mountain Tops. Existing user-supplied audio cues are reused unchanged.

Verified from actual controller input in mGBA, not injected damage or positions:
- Bayou: all three lives lost through actual rock damage and water falls; original 10/9/8 cards, all four acceptance phases, countdown expiration to files, cold decline, three-life retry and preserved collected gems/defeated guard.
- Marine: actual three-life loss to the archer, original countdown and full acceptance, warm/cold pending save handling, return to Marine (never Mountain), restored three lives.
- Village Chief: actual ten inflicted wounds, countdown and full four-stage acceptance, retry with both health bars restored, unchanged saved progress.
- Mountain Tops: earlier original Continue/acceptance/map/zoom and checkpoint test still passes.
- Full Bayou chain: 200 of 202 native screenshots and full-clear battery save byte-identical; only the two known generic Game Over menu screenshots are replaced with the exact source Continue card. The prior screenshots and exact old/new hashes are preserved in baseline/ and regression/.

| Old Bayou reconstruction | Original source-derived Continue in Bayou |
|---|---|
| ![Old generic menu](baseline/bayou-v35-gameover-eight.png) | ![Genuine countdown](bayou-v139-ten.png) |

| Countdown | Acceptance | Bayou actual retry |
|---|---|---|
| ![9 seconds](bayou-v139-nine.png) | ![Dice reaction](bayou-v139-accept-4.png) | ![Retry](bayou-v139-restored-checkpoint.png) |

| Marine after actual loss | Chief after actual loss |
|---|---|
| ![Marine retry](marine-v139-retry.png) | ![Chief retry](boss-v139-retry.png) |

The code uses a single shared source-backed interactive sequence. Existing stage-specific retry/save rules and Mountain Tops' known map return remain distinct. The earliest Level 1 still needs a carefully integrated, backwards-compatible lives/Continue system; this is not yet a claim of full game completion. No original source executable is available, so applying the observed UI in regions where the source has not shown Game Over remains a reconstruction choice.

ROM SHA-256: `6038fca1dfb66771a335c5852a3699a23ef0293164f2312b825a2296fc09e154`; unpadded 33,542,128 bytes, 12,304 bytes headroom. Seven earlier targeted regression tests plus three independent source Continue tests passed. All proof captures are from the actual native build.
