# Avanzamento complessivo

**18.5% — stima editoriale ponderata, aggiornata il 2026-12-17.**

Non misura il tempo rimanente né la percentuale di pixel originali recuperati. I pesi sono una convenzione di pianificazione e potranno essere rivisti se cambia lo scopo. Un riferimento video archiviato non conta come livello implementato.

| Parte | Punti acquisiti / peso | Stato verificato |
|---|---:|---|
| Motore e sistemi di gioco | 10 / 15 | Controlli, sette guardie prototipo, vite/game over, camera continua, strisciamento, scala e checkpoint locale verificati. Il cuore cura un punto salute se manca. 7.131 aggiornamenti su 7.131 fotogrammi attivi di scorrimento in ventidue viste. IA, collisioni e tempi restano provvisori. |
| Mondo 1 e boss | 7 / 20 | Ventidue viste parziali collegate: si raggiunge la scala superiore e, dopo un salto stimato tra i riferimenti a 194 e 199 secondi, l’isola del checkpoint. Il varco tra le due piattaforme è attraversabile; la settima guardia, il cuore, il respawn e il ritorno sono verificati. Sei gemme persistono nella partita. Il resto del Mondo 1, gli altri livelli e il boss restano incompleti. |
| Mondo 2 e boss | 0 / 15 | Riferimenti disponibili; contenuti non integrati. |
| Mondo 3 e boss | 0 / 15 | Video indicizzati; contenuti non integrati. |
| Mondo 4, boss finale, finale e crediti | 0 / 15 | Video indicizzati; contenuti non integrati. |
| Fedeltà visiva, interfaccia, animazioni e audio | 0.5 / 15 | Menu e tutti i 588 fotogrammi dell’intro verificati nella ROM. Aggiunte quattro pose di scala, tre fasi di spada, una guardia estratta dal video e lo sfondo dell’isola del fotogramma a 199 secondi. Attori e sovrapposizioni di registrazione sono rimossi dal fondale; cielo dietro agli attori, piccola riparazione sotto la guardia, superfici di collisione e raccordo 194–199 s restano stime dichiarate. Altre animazioni, interfaccia e audio incompleti. |
| Riferimenti, validazione e consegna finale | 1 / 5 | Riferimenti ricevuti fino al finale e test del prototipo; collaudo completo e hardware mancanti. |

Aggiornare docs/progress.json solo dopo risultati verificati, poi eseguire `python3 tools/update_progress.py`. Audio sperimentale non integrato e materiali di riferimento non equivalgono a contenuti finiti.
