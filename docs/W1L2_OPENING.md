# W1L2 playable opening

Press **A** from the W1L1 clear screen to start W1L2. The run restarts its health, gems and guard count. Move with Left/Right, **A** jumps, **B** attacks, **Start** pauses and **Select** returns to the menu.

This checkpoint connects three sampled scenes from the supplied W1L2 video: the forest path at 20 seconds, suspended timber platforms at 50 seconds, and the rope-side plank at 60 seconds. The 20 and 30 second forest frames are combined to recover unobscured scenery. Captured actors, moving effects, collectible sprites and recording overlays are removed from the backgrounds; live Sia, the forest guard and two gems are drawn by the game.

The forest floor, enemy placement, platform tops, jumps and transitions are provisional. Pixels hidden under actors are harmonically filled, and the rope-side plank is extended left using captured timber pixels to provide a playable entry. The upper gem counter in the 60 second frame is recording HUD and is removed. W1L2 currently stops at the rope-side scene; the remaining reference scenes, large swamp enemy, results screen, stage completion and W1L2 audio are not integrated.

The reproducible conversion is `tools/convert_w1l2_opening.py`. Its source timings, changed regions and known limits are recorded in `assets/w1l2_opening_manifest.json`. Fresh views captured from the verified mGBA ROM: [forest entry](previews/w1l2_forest_entry.png), [platform entry](previews/w1l2_platform_entry.png), [mid-jump](previews/w1l2_platform_jump.png) and [rope-side entry](previews/w1l2_rope_entry.png).
