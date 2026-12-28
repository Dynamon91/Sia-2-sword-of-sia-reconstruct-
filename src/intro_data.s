.section .rodata.intro,"a",%progbits
.section .rodata.asset.intro_frames,"a",%progbits
.balign 4
.global intro_frames
intro_frames: .incbin "cinematic/frames.bin"
.section .rodata.asset.intro_offsets,"a",%progbits
.balign 4
.global intro_offsets
intro_offsets: .incbin "cinematic/offsets.bin"
.section .rodata.asset.intro_palettes,"a",%progbits
.balign 4
.global intro_palettes
intro_palettes: .incbin "cinematic/palettes.bin"
.section .rodata.asset.intro_scenes,"a",%progbits
.balign 4
.global intro_scenes
intro_scenes: .incbin "cinematic/scene_ids.bin"
.section .rodata.asset.intro_audio,"a",%progbits
.balign 4
.global intro_audio
intro_audio: .incbin "cinematic/audio.bin"
