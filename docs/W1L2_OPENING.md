# W1L2: tratta giocabile campionata

Da **W1L1 CLEAR**, premi A per entrare nel W1L2. Frecce muovono Sia, A salta, B attacca, Start mette in pausa e Select torna al menu. Le statistiche del livello si azzerano all'ingresso.

La tratta collega il bosco (20–30 s), le piattaforme sospese (50 s), la corda (60 s), la palude (90 s), le isole (100 s), la capanna (110 s), le piattaforme sull'acqua (120 s), il boss (130 s) e il completamento mostrato a 134 s. Include tre gemme e tre combattimenti. Sono scene campionate collegate da passaggi giocabili; non è una ricostruzione dei secondi intermedi del filmato.

## Asset e stime

`tools/convert_w1l2_opening.py` ricostruisce i fondali iniziali da 20, 30, 50 e 60 s. `tools/convert_w1l2_late.py` ricostruisce le scene successive e separa due nemici da pose registrate: una creatura della palude (posa singola dal campione a 70 s) e la guardia della capanna (110 s). Gli altri nemici riusano la creatura estratta. Le sovrapposizioni di attori, HUD e banner sono rimosse; le aree coperte sono riempite dai pixel circostanti e possono risultare sfumate. La superficie delle isole, l'acqua, le collisioni, le distanze fra viste, il movimento dei nemici e il boss sono provvisori. L'animazione autentica dei nemici non è recuperata.

W1L2 riproduce il sottofondo stimato dal video fornito, dal campione a 20 s fino alla fine del riferimento; pausa e ripresa seguono la posizione audio. `tools/convert_w1l2_audio.py` converte la sorgente FLAC disponibile in PCM per il GBA e richiede `ffmpeg` per rigenerare il file. La separazione è una stima del fondo ricorrente, non uno stem musicale pulito; i residui dei singoli eventi non sono ancora identificati né associati a salti, gemme o colpi. La traccia si ferma dopo il materiale disponibile.

Le immagini e i metadati riproducibili sono registrati in `assets/w1l2_opening_manifest.json` e `assets/w1l2_late_manifest.json`; il materiale audio e la conversione sono descritti in `assets/w1l2_audio_manifest.json`. Il test ROM percorre il ramo a input simulati, verifica le tre sconfitte, le gemme, i salti e il completamento e confronta i fondali renderizzati con gli asset convertiti fuori dalle aree coperte dagli sprite.

## Catture della ROM

Le anteprime qui sotto sono schermate nuove della ROM in mGBA, non immagini del video di riferimento.

![Ingresso nella palude e creatura giocabile](previews/w1l2_swamp_entry.png)

![Ingresso alle isole e salto fra piattaforme](previews/w1l2_islands_entry.png)

![Guardia presso la capanna](previews/w1l2_hut_entry.png)

![Trampolini sull'acqua](previews/w1l2_pads_entry.png)

![Arena finale e boss provvisorio](previews/w1l2_boss_entry.png)

![Schermata di completamento W1L2](previews/w1l2_level_clear.png)

Le immagini delle scene iniziali sono disponibili anche come [bosco](previews/w1l2_forest_entry.png), [piattaforme sospese](previews/w1l2_platform_entry.png), [salto iniziale](previews/w1l2_platform_jump.png) e [corda](previews/w1l2_rope_entry.png).
