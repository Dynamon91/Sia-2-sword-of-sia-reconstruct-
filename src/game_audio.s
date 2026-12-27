.syntax unified
.section .rodata,"a",%progbits
.balign 4
.global source_bgm
source_bgm: .incbin "game_audio/bgm.bin"
.balign 4
.global source_orb_sfx
source_orb_sfx: .incbin "game_audio/orb.bin"
.balign 4
.global source_gem_sfx
source_gem_sfx: .incbin "game_audio/gem.bin"
.balign 4
.global source_hit_sfx
source_hit_sfx: .incbin "game_audio/hit.bin"
.balign 4
.global source_land_sfx
source_land_sfx: .incbin "game_audio/land.bin"

.balign 4
.global source_checkpoint_sfx
source_checkpoint_sfx: .incbin "game_audio/checkpoint.bin"

.balign 4
.global source_water_sfx
source_water_sfx: .incbin "game_audio/water.bin"

.balign 4
.global source_sword_sfx
source_sword_sfx: .incbin "game_audio/sword.bin"
