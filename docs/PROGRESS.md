# Avanzamento complessivo

**23.8% — stima editoriale ponderata, aggiornata il 2026-12-18.**

Non misura il tempo rimanente né la percentuale di pixel originali recuperati. I pesi sono una convenzione di pianificazione e potranno essere rivisti se cambia lo scopo. Un riferimento video archiviato non conta come livello implementato.

| Parte | Punti acquisiti / peso | Stato verificato |
|---|---:|---|
| Motore e sistemi di gioco | 10.6 / 15 | Controlli, nove guardie del W1L1, una guardia provvisoria nel bosco W1L2, vite/game over, camera continua, strisciamento, scala, danni dei sacchi e completamento locale verificati. L'apertura W1L2 usa un nuovo nemico e due gemme di livello, con statistiche azzerate all'ingresso. Il cuore cura un punto salute se manca. IA, collisioni, salute degli avversari e tempi restano provvisori. |
| Mondo 1 e boss | 10.4 / 20 | Le 28 viste parziali del W1L1 arrivano al portale; tre schermate campionate aprono ora il W1L2 dopo il completamento locale. L'apertura W1L2 integra il bosco a 20–30 s, le piattaforme a 50 s e il tratto di corda a 60 s, con guardia, due gemme e salto fra piattaforme. Raccordi, terreni e nemici restano stime; il resto del W1L2, parti non campionate del W1L1 e il boss autentico sono incompleti. |
| Mondo 2 e boss | 0 / 15 | Riferimenti disponibili; contenuti non integrati. |
| Mondo 3 e boss | 0 / 15 | Video indicizzati; contenuti non integrati. |
| Mondo 4, boss finale, finale e crediti | 0 / 15 | Video indicizzati; contenuti non integrati. |
| Fedeltà visiva, interfaccia, animazioni e audio | 1.3 / 15 | Menu e tutti i 588 fotogrammi dell'intro verificati nella ROM. Aggiunte quattro pose di scala, tre fasi di spada, una guardia estratta dal video, sette fondali finali W1L1 e tre fondali ricavati dalle scene W1L2 a 20–60 s. Gli attori e le gemme sono separati; le riparazioni armoniche, il tratto di plank esteso, collisioni e raccordi sono stime dichiarate. Sacchi senza animazione; altre animazioni, interfaccia e audio incompleti. |
| Riferimenti, validazione e consegna finale | 1.5 / 5 | Riferimenti fino al finale archiviati; test sanitizzati C, 22 test Python, build ARM7TDMI e percorso frontend mGBA con schermate di fine livello verificati localmente. Nessun risultato CI o test su hardware dichiarato. |

Aggiornare docs/progress.json solo dopo risultati verificati, poi eseguire `python3 tools/update_progress.py`. Audio sperimentale non integrato e materiali di riferimento non equivalgono a contenuti finiti.
