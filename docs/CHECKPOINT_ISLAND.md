# Isola del checkpoint a 199 secondi

La nuova area riproduce il fotogramma a 199 secondi del riferimento W1L1, archiviato in `reference/w1l1_reference.zip`. Lo script `tools/convert_checkpoint_island.py` estrae la schermata, rimuove banner, interfaccia e personaggi registrati, genera il fondale e conserva i parametri della ricostruzione in `assets/checkpoint_island_manifest.json`.

La scena è raggiungibile in gioco. Dalla piattaforma superiore si salta verso destra attraverso il muro per entrare nell’area 21. Si corre fino al bordo della prima isola e si salta sulla seconda. La guardia usa il combattimento già presente e ha due punti vita. Il cuore cura un punto se Sia ha salute mancante. Il checkpoint locale e il ritorno alla piattaforma superiore sono verificati.

Il fondale conserva i pixel non coperti nel video. Sia, HUD, banner e guardia del filmato non sono incorporati nell’immagine: i personaggi di gioco vengono renderizzati separatamente. Le superfici di collisione sono provvisorie: la prima isola è a 116 pixel, mentre il piccolo pianerottolo a 139 pixel è limitato alla zona coperta dalla guardia nel filmato. Il salto tra le aree 20 e 21 salta il tratto di video non disponibile fra 194 e 199 secondi. Anche l’origine camera è stimata. Il cielo coperto dietro agli attori e il tratto di terra sotto la guardia, ricostruito con una texture dell’isola visibile, sono dichiarati nel manifest.

[Cattura di gioco reale dalla ROM mGBA, all’ingresso nell’isola](previews/checkpoint_island_entry.png). Questa è una cattura del build, non un fotogramma video riutilizzato.

Verifiche locali completate: `python3 tools/convert_checkpoint_island.py --check`, `python3 tools/prepare_scroll_assets.py --check`, 20 test Python, `ASAN_OPTIONS=detect_leaks=0 make test`, build ROM GCC ARM, frontend mGBA completo con 22 viste e persistenza SRAM su un core mGBA riaperto. Nessun test su hardware né risultato CI è dichiarato.
