# Original companion flight — all four World 1 levels

![Actual Level 1 native eight wing phases](native-level1-companion-poses.png)

![Actual Bayou native launch and reversal](native-bayou-launch-poses.png)

![Actual Mountain native source launch](native-mountain-launch-poses.png)

The original source companion was previously rendered as three repeated cels
in the earlier levels. v0.164 shares the same eight source-derived rooted
wing/body cels previously restored in Marine Village. The Level 1 original
82-refresh cadence is fitted to independently registered source exposures
F8895–8921, F9001–9029 and F9041–9060. Existing L+R command targeting,
actual contact/damage, world-root path and travel direction remain intact.

Bayou source F353–406 supplies measured launch roots, right-to-left reversal,
and top/left exit. F391–394 are explicitly fitted between observations where
the source top overlay hides part of the creature; subsequent interactive
overhead sweep is fitted to the recurring actual source motion F561–623.
Cold re-entry does not artificially repeat the first dialogue launch.
Mountain Tops source F423–441 supplies measured rightward launch after the
original dialogue, with F442–449 explicitly fitted only through the top-clipped
exit. Later source-visible bird flight uses the same eight cels and its actual
travel direction. Source absence in the lower cave F6580–7360 and the red-bird
pursuit remain unchanged. No new unrelated actors, art, gameplay physics,
collision, save format or audio introduced. Original resting sprite retained.

These are actual native mGBA captures, not generated visual mockups.
Independent source-palette matching proves all eight Level 1 and eight Bayou
wing phases and six source-visible Mountain launch phases. The Level 1 phase
4 intentionally intersects the original HUD17; 48 hidden pixels match its
exact source alpha mask. The Mountain initial downstroke overlaps Sia's
original idle sprite; 378 naturally occluded pixels match her exact alpha.
All other exposed source-cel pixels match original native palette rounding.
The original eight-phase Marine companion and the v0.163 ridge composition
remain intact.

ROM SHA-256 `54d6cf379eb8d976bac3b0cb0bdbce5a59f9b5f5d278fc5bb3368fbea47a7c0a`.
Raw 33,179,460 bytes, 374,972 bytes cartridge headroom. The eight shared cels
replace obsolete three-cel art, reclaiming 6,548 net bytes. Exact prior v0.163
source cartridge independently recompiled and hash-checked. Physical GBA
verification pending; overall game remains WIP, World 2 awaits footage.

## Exact native regressions on final v0.163 base

Independently booted the exact published v0.163 ROM and the current v0.164
ROM with the same actual controller routes. Level 1: 71 historically pinned
frames / 55 changed companion-only / 50,994 pixels. Bayou main: 102 / 100 /
101,719. Bayou independently linked 15-stage route: all 202 / 145 / 193,078.
Mountain: 518 / 171 / 146,617, including actual direct contact captures.
Together 893 comparisons, 471 intended companion-only images and 492,408
changed pixels, zero unrelated differences outside independently decoded
source silhouettes. All player/camera/tick/contact state preserved. 75 main
and 24 actually generated isolated-chain battery files byte-identical (19
additional copied main-only battery files are independently verified in main); all 22 Mountain native
save handoffs and recorded full-clear results remain exact. Bayou/Mountain
original actual airborne trace JSON and Mountain landing/moving/board
contact trace JSON byte-identical. The original v0.163 Marine ridge, prior
v0.162 companion and v0.161 chase proofs remain unchanged.

The initial Level 1 actual OBJ allocation peak remains 12,032 bytes. Earlier
peak witness screenshots are captured again at their exact original native
logic tick, while actual current route peaks are independently measured and
saved. Source-mist samples are saved at their true native callback rather
than using a later telemetry sample for an earlier cached framebuffer.
The original eight-phase Marine dedicated source test was replayed on the
integrated ROM, and current warm Bayou/Marine/Bayou proof preserves all
original state and Marine images while validating the three changed Bayou
companion-only source masks (4,502 pixels, included above).
Final native clock update executes only in existing unlocked companion draw branch. Original pre-unlock Summit controller route, 1706 grounded contacts, all 14 images and mirrored battery retained exactly.
