# Avanzamento complessivo

**23% — stima editoriale ponderata, aggiornata il 2026-12-17.**

Non misura il tempo rimanente né la percentuale di pixel originali recuperati. I pesi sono una convenzione di pianificazione e potranno essere rivisti se cambia lo scopo. Un riferimento video archiviato non conta come livello implementato.

| Parte | Punti acquisiti / peso | Stato verificato |
|---|---:|---|
| Motore e sistemi di gioco | 10.5 / 15 | Controlli, nove guardie prototipo, vite/game over, camera continua, strisciamento, due tratti di scala, danni dei sacchi e completamento locale verificati. Il cuore cura un punto salute se manca. 8.227 aggiornamenti in 8.227 fotogrammi attivi mGBA nelle aree 1–27. IA, collisioni, salute degli avversari e tempi restano provvisori. |
| Mondo 1 e boss | 10 / 20 | Ventotto viste parziali collegate fino al portale: le aree 22–27 ricostruiscono grotta, ponte, scala, piattaforme sospese, sacchi e fine livello dai riferimenti a 214–364 secondi. Otto gemme persistono e i due nuovi salti sono attraversabili; danno, guardia e completamento sono verificati nei test. Raccordi, terreni e nemici restano stime; parti non campionate del W1L1 e il boss autentico sono incompleti. |
| Mondo 2 e boss | 0 / 15 | Riferimenti disponibili; contenuti non integrati. |
| Mondo 3 e boss | 0 / 15 | Video indicizzati; contenuti non integrati. |
| Mondo 4, boss finale, finale e crediti | 0 / 15 | Video indicizzati; contenuti non integrati. |
| Fedeltà visiva, interfaccia, animazioni e audio | 1 / 15 | Menu e tutti i 588 fotogrammi dell’intro verificati nella ROM. Aggiunte quattro pose di scala, tre fasi di spada, una guardia estratta dal video e sette fondali delle isole finali del W1L1. Attori, gemme registrate, banner e HUD sono separati dal fondale; cielo coperto, riparazioni della scala e del ponte, gate, superfici di collisione e raccordi 194–364 s restano stime dichiarate. Sacchi senza animazione; altre animazioni, interfaccia e audio incompleti. |
| Riferimenti, validazione e consegna finale | 1.5 / 5 | Riferimenti fino al finale archiviati; test sanitizzati C, 22 test Python, build ARM7TDMI e percorso frontend mGBA con schermate di fine livello verificati localmente. Nessun risultato CI o test su hardware dichiarato. |

Aggiornare docs/progress.json solo dopo risultati verificati, poi eseguire `python3 tools/update_progress.py`. Audio sperimentale non integrato e materiali di riferimento non equivalgono a contenuti finiti.
