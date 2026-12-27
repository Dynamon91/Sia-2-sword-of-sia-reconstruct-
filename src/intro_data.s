.section .rodata.intro,"a",%progbits
.balign 4
.global intro_frames
intro_frames: .incbin "cinematic/frames.bin"
.balign 4
.global intro_offsets
intro_offsets: .incbin "cinematic/offsets.bin"
.balign 4
.global intro_palettes
intro_palettes: .incbin "cinematic/palettes.bin"
.balign 4
.global intro_scenes
intro_scenes: .incbin "cinematic/scene_ids.bin"
.balign 4
.global intro_audio
intro_audio: .incbin "cinematic/audio.bin"
