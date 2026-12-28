.syntax unified
.section .rodata,"a",%progbits
.section .rodata.asset.source_bgm,"a",%progbits
.balign 4
.global source_bgm
source_bgm: .incbin "game_audio/bgm.bin"
.section .rodata.asset.source_orb_sfx,"a",%progbits
.balign 4
.global source_orb_sfx
source_orb_sfx: .incbin "game_audio/orb.bin"
.section .rodata.asset.source_gem_sfx,"a",%progbits
.balign 4
.global source_gem_sfx
source_gem_sfx: .incbin "game_audio/gem.bin"
.section .rodata.asset.source_hit_sfx,"a",%progbits
.balign 4
.global source_hit_sfx
source_hit_sfx: .incbin "game_audio/hit.bin"
.section .rodata.asset.source_land_sfx,"a",%progbits
.balign 4
.global source_land_sfx
source_land_sfx: .incbin "game_audio/land.bin"

.section .rodata.asset.source_checkpoint_sfx,"a",%progbits
.balign 4
.global source_checkpoint_sfx
source_checkpoint_sfx: .incbin "game_audio/checkpoint.bin"

.section .rodata.asset.source_water_sfx,"a",%progbits
.balign 4
.global source_water_sfx
source_water_sfx: .incbin "game_audio/water.bin"

.section .rodata.asset.source_sword_sfx,"a",%progbits
.balign 4
.global source_sword_sfx
source_sword_sfx: .incbin "game_audio/sword.bin"
