# Avanzamento complessivo

**25.4% — stima editoriale ponderata, aggiornata il 2026-12-25.**

Non misura il tempo rimanente né la percentuale di pixel originali recuperati. I pesi sono una convenzione di pianificazione e potranno essere rivisti se cambia lo scopo. Un riferimento video archiviato non conta come livello implementato.

| Parte | Punti acquisiti / peso | Stato verificato |
|---|---:|---|
| Motore e sistemi di gioco | 10.8 / 15 | Controlli, guardie e tratto W1L1 fino al portale; W1L2 collega scene campionate fino al clear con tre nemici e tre gemme. Vite/game over, camera continua, strisciamento, scala, danni dei sacchi e statistiche di livello separate sono verificati. IA, attacchi, collisioni e tempi degli incontri restano provvisori. |
| Mondo 1 e boss | 11.2 / 20 | Le 28 viste parziali del W1L1 arrivano al portale; dopo il clear locale, W1L2 collega le scene campionate a 20–30, 50, 60, 90, 100, 110, 120 e 130 s alla schermata a 134 s. Include tre gemme e tre combattimenti. Le viste e i secondi intermedi non sono completi; superfici, raccordi, nemici e boss sono provvisori, e il boss autentico non è ricostruito. |
| Mondo 2 e boss | 0 / 15 | Riferimenti disponibili; contenuti non integrati. |
| Mondo 3 e boss | 0 / 15 | Video indicizzati; contenuti non integrati. |
| Mondo 4, boss finale, finale e crediti | 0 / 15 | Video indicizzati; contenuti non integrati. |
| Fedeltà visiva, interfaccia, animazioni e audio | 1.7 / 15 | Menu e tutti i 588 fotogrammi dell'intro verificati nella ROM. Aggiunte quattro pose di scala, tre fasi di spada, nemici separati, fondali W1L2 a 20–130 s e sottofondo ricavato dal video. Attori e HUD rimossi; riempimenti, quantizzazione, superfici e raccordi restano stime e alcune aree riparate sono sfumate. Nemici con pose singole, effetti singoli non mappati, sacchi senza animazione; altre animazioni, interfaccia e audio incompleti. |
| Riferimenti, validazione e consegna finale | 1.7 / 5 | Riferimenti fino al finale archiviati; test C con ASan/UBSan, 22 test Python, converter degli asset, build ARM7TDMI e percorso frontend mGBA fino al clear verificati localmente. Nessun risultato CI o test su hardware dichiarato. |

Aggiornare docs/progress.json solo dopo risultati verificati, poi eseguire `python3 tools/update_progress.py`. Audio sperimentale non integrato e materiali di riferimento non equivalgono a contenuti finiti.
