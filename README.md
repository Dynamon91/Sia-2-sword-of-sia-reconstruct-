# Lady Sia 2: Sword of Sia — GBA Reconstruction

Ricostruzione nativa per Game Boy Advance basata sui video di riferimento del gioco non pubblicato, registrati da Papacube. **Progetto in sviluppo.**

<!-- PROJECT_PROGRESS -->
![Avanzamento complessivo stimato: 23.8%](docs/progress.svg)

**Progetto completo: circa 23.8%** — stima ponderata, non misura del tempo rimanente. [Criteri e stato delle singole parti](docs/PROGRESS.md).
<!-- /PROJECT_PROGRESS -->

## Base del progetto: menu e intro verificati

**Il menu principale e l’intro ripulita costituiscono la base verificata da cui proseguire la ricostruzione.** Il ramo `main` raccoglie questa base insieme al percorso parziale del Mondo 1.

- **Menu:** PLAY, OPTIONS e CREDITS, con cursore alle coordinate native misurate nel riferimento: x=16, y=44/68/92. Navigazione, ritorno circolare e priorità di B durante l’annullamento sono verificati nella ROM.
- **Intro:** 588 fotogrammi a 240×160 e 6 fps, per 98 secondi, con audio. PLAY avvia il filmato; A mette in pausa/riprende; START passa al Please wait originale. Il termine naturale porta allo stesso caricamento.
- **Preferenze:** SOUND e INTRO si salvano in SRAM e vengono ricaricate dopo la chiusura e riapertura dell’emulatore.

![Menu principale: cattura reale della ROM verificata in mGBA](previews/menu_v06.png)

![Intro ripulita: testo e scena notturna acquisiti dalla ROM in mGBA](previews/intro_cleanup_comparison.png)

La barra e l’avatar della registrazione sono rimossi. I pixel osservati mantengono posizione e palette; le piccole zone coperte sono ricostruite dai bordi visibili e rimangono stime dichiarate. Le schermate OPTIONS, pausa e crediti sono ancora interfacce provvisorie.

La priorità è confrontare la grafica con i riferimenti e con catture reali della ROM, correggendo artefatti e posizioni errate senza alterare i pixel osservati. [Menu: misure e controlli](references/MENU_CURSOR_ALIGNMENT_STATUS.md) · [Intro: sorgenti, pulizia e limiti](references/INTRO_RESTORATION_STATUS.md).

## Stato del percorso giocabile

Sono collegate **28 inquadrature parziali del W1L1** e, dopo il suo completamento locale, **tre scene campionate dell'apertura W1L2**. W1L1 ha otto gemme e nove guardie prototipo. W1L2 aggiunge il tratto di bosco, due gemme, una guardia provvisoria e il salto fra piattaforme sospese. Le statistiche si azzerano quando si entra nel W1L2. Il livello prosegue solo fino alla scena della corda a 60 secondi; il resto resta da ricostruire.

La leva si attiva con A a terra nelle vicinanze e conserva lo stato durante il respawn. Dopo la discesa sul piano inferiore, Giù+sinistra permette di strisciare nel passaggio basso; Giù+destra torna indietro. Sotto il soffitto Sia resta bassa e si rialza dove c’è spazio. La camera segue il personaggio nello spazio comune alle viste. All’uscita del tunnel si può continuare a sinistra, affrontare la quinta guardia con B e raggiungere il piede della scala. Il ritorno conserva gemme, guardie sconfitte e leva durante la partita. Su permette di salire la scala; Giù permette di scendere anche dal piano superiore. Durante la salita Sia può fermarsi, orientarsi e attaccare con B. A lascia la scala con un salto e Giù+A lascia cadere. Il piano superiore ospita la sesta guardia e una seconda vista raggiungibile a destra; il ritorno conserva lo stato della partita.

Il seguito del W1L1 è ora collegato fino al portale: grotta, ponte, scala con gemma, salti tra due piattaforme sospese, pericoli dei sacchi, guardia e schermata di completamento. Le sei nuove viste derivano dai fotogrammi a 214, 224, 294, 314, 339 e 364 secondi. I raccordi e le collisioni sono stimati; i sacchi sono pericoli statici. La gemma della scala si raccoglie salendo con Su e A salta via. Boss autentico, tratti non campionati, altri livelli e mondi, movimento delle spine e diverse animazioni restano da ricostruire. Le musiche usano ancora la registrazione mista disponibile.

Da **W1L1 CLEAR**, premi A per entrare nel W1L2. L'apertura integra i fotogrammi a 20–30, 50 e 60 secondi; gli attori registrati vengono sostituiti da sprite giocabili e i raccordi fra schermate sono stimati. [Percorso, fonti e limiti del W1L2](docs/W1L2_OPENING.md).

- [Seguito giocabile del W1L1: sorgenti, percorso e limiti](docs/W1L1_TAIL.md)
- [Apertura giocabile del W1L2: sorgenti, percorso e limiti](docs/W1L2_OPENING.md)

- [Salita, discesa e attacchi dalla scala: riferimenti e verifiche](references/LADDER_CLIMB_STATUS.md)
- [Percorso fino alla scala: riferimenti, controlli e verifiche](references/LADDER_APPROACH_STATUS.md)
- [Leva e riscontro visivo](references/LEVER_VISUAL_STATUS.md)
- [Passaggio basso, controlli e riferimenti](references/CRAWL_STATUS.md)
- [Parete superiore e raccordi del fondale](references/UPPER_WALL_GRAPHICS_STATUS.md)
- [Cielo del passaggio basso: riquadro e puntinatura corretti](references/CRAWL_SKY_GRAPHICS_STATUS.md)
- [Bordo della roccia recuperato dai fotogrammi originali](references/CRAWL_ROOF_RESTORATION_STATUS.md)
- [Camera e continuità delle viste](references/CONTINUOUS_CAMERA_STATUS.md)
- [Persistenza e recupero delle preferenze](references/SAVE_RELOAD_STATUS.md)

## Verifica e build

La pipeline [Validate GBA reconstruction](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/workflows/validate.yml) esegue controlli delle sorgenti e degli asset, test con sanitizzatori, compilazione ARM7TDMI, regressione mGBA e riapertura del file SRAM. Il pacchetto `Lady-Sia2-GBA-build` viene pubblicato negli artifact solo dopo il superamento dei controlli.

La base di codice verificata nel checkpoint [99fe7d3](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/commit/99fe7d31fe1732919e91b709178c59e522a4f625) controlla **tutti i 588 fotogrammi presentati dell’intro**, le tre selezioni del menu e il percorso giocabile. [Esecuzione CI superata](https://github.com/Dynamon91/Sia-2-sword-of-sia-reconstruct-/actions/runs/43725681183).

Il milestone della scala aggiunge salita, discesa, attacchi e accesso al piano superiore. Le verifiche locali e i relativi limiti sono riportati nel [documento del milestone](references/LADDER_CLIMB_STATUS.md); i risultati della revisione pubblicata si trovano nella pipeline collegata sopra.

Il pacchetto comprende la ROM, screenshot reali, animazioni del gameplay, `TEST_REPORT.txt`, `BUILD_INFO.json` e checksum. I dati della build corrente si trovano nel suo artifact. **Hardware GBA reale non ancora verificato.**

![Salita della scala: cattura reale della ROM in mGBA](previews/ladder_climb_middle.png)

![Piano superiore: cattura reale della ROM in mGBA](previews/ladder_upper_arrival.png)

![Salita, attacchi, ritorno e discesa nella ROM](previews/ladder_climb_gameplay.gif)

## Controlli di base

| Contesto | Comando | Azione |
| --- | --- | --- |
| Menu | Su / Giù | Seleziona PLAY, OPTIONS o CREDITS |
| Menu | A / START | Conferma |
| Menu e opzioni | B | Torna indietro |
| Intro | A | Pausa / ripresa |
| Intro | START | Passa al caricamento |
| Gioco | Frecce, A, B | Movimento, salto e attacco |
| Scala | Su / Giù | Sali, scendi o entra dal piano superiore |
| Scala | Sinistra / Destra + B | Orienta e attacca senza lasciare la presa |
| Scala | A / Giù+A | Salta via / lascia cadere |
| Gioco | START / SELECT | Pausa / menu |
| Gioco | R | Ripristina la partita di test |

Le capacità e i comandi provvisori specifici delle nuove sezioni sono descritti nei rispettivi documenti di stato.
