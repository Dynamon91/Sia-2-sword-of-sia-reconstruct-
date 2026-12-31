# v0.129 — Player animation refinement (WIP)

This milestone deliberately leaves Chief attack decisions, health, hit windows, and player movement physics unchanged. It refines Super Sia first, using actual supplied WORLD 1 BOSS footage.

- F1284–1286: side-on half-turn of the grounded kick, before the existing back-facing spin. Both source facings render all 1,887 retained source RGB555 pixels.
- F1274–1276: distinct downward finishing slash, after the upper/lower aerial sword. Both grounded landing captures match all 2,299 retained source pixels, including the actual white/gold arc.
- F873: source recoil pose (2,412 retained source pixels). A normal enemy strike during a jump shows the original bent-knee, leaning-back reaction instead of the ordinary jump tuck. The visual state follows the trajectory even after invulnerability ends and then returns through the existing planted recovery at deck y=116. A new accepted strike interrupts that visual latch, without adding damage.

All six PNGs here are actual native mGBA captures, not footage compositing or mockups. Six historical captures that changed are preserved in earlier proof folders, with new screenshots and exact change metrics in regression/. The source mask bank and native linked-ROM audit verify every retained color. Audio is unchanged and remains the supplied mixed recording. Boss mechanics, further animation, and the rest of the game remain work in progress.
