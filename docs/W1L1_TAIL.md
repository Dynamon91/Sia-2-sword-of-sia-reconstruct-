# Seguito giocabile del W1L1

Il seguito collega il checkpoint del riferimento a 199 secondi al portale mostrato a 364 secondi. Le nuove inquadrature di gioco si basano sui fotogrammi a 214, 224, 294, 314, 339 e 364 secondi del video W1L1, archiviato in `reference/w1l1_reference.zip`.

Le sei schermate sono fondali separati dagli attori: grotta con guardia, ponte, isola con scala e gemma, due piattaforme sospese con gemma, sacchi oscillanti rappresentati come pericoli statici e portale con guardia. Le gemme sono oggetti di gioco persistenti: la prima si raccoglie salendo la scala con Su, la seconda durante il salto fra piattaforme. Le collisioni dei sacchi sottraggono salute. Nell'area conclusiva bisogna sconfiggere la guardia a due colpi prima di completare il livello al portale.

Il raccordo giocabile prosegue dall'area del checkpoint: destra porta alla grotta, sinistra al ponte, destra all'isola con scala. In prossimità della scala si sale con Su; A permette di saltare via. I salti a destra conducono alle piattaforme sospese, poi ai sacchi e all'area del portale. B attacca; si possono attraversare le aree tornando indietro. Le distanze dei raccordi fra le inquadrature campionate sono stime, non coordinate estratte dalla ROM originale.

Gli asset binari per la ROM, le immagini di confronto e il manifest sono in `assets/tail_*` e `assets/w1l1_tail_manifest.json`. `tools/convert_w1l1_tail.py` li rigenera dal video. Il filmato rimosso dagli attori, HUD e banner resta la fonte dei pixel osservati; la gemma sovrapposta alla scala e quella sospesa sono rimosse e ricreate come oggetti dinamici. Il manifest dichiara le riparazioni, inclusi il cielo coperto dietro agli attori, i riquadri dell'HUD e i raccordi stimati. L'illustrazione del gate è ricostruita dai pixel luminosi visibili.

La geometria delle piattaforme, la portata dei salti, il posizionamento e il comportamento dei nemici sono provvisori. I sacchi non oscillano ancora e i tratti di livello non visibili in questi sei fotogrammi non sono ricostruiti. Il portale conclude il prototipo di questa tratta; il boss autentico, gli altri livelli e il finale originale restano da realizzare.

La [cattura del portale dalla ROM mGBA](previews/w1l1_tail_portal.png) e la [cattura della schermata di completamento](previews/w1l1_level_clear.png) provengono dal build, non sono fotogrammi riciclati dal video.
