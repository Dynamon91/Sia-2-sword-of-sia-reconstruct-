.syntax unified
.section .rodata,"a",%progbits
.section .rodata.asset.title_anim_pixels,"a",%progbits
.balign 4
.global title_anim_pixels
title_anim_pixels: .incbin "menu_data/title_anim.bin"
.section .rodata.asset.menu_clean_pixels,"a",%progbits
.balign 4
.global menu_clean_pixels
menu_clean_pixels: .incbin "menu_data/menu_no_cursor.bin"
.section .rodata.asset.submenu_pixels,"a",%progbits
.balign 4
.global submenu_pixels
submenu_pixels: .incbin "menu_data/submenu_bg.bin"
.section .rodata.asset.arrow_pixels,"a",%progbits
.balign 4
.global arrow_pixels
arrow_pixels: .incbin "menu_data/arrow.bin"
.section .rodata.asset.menu_audio_data,"a",%progbits
.balign 4
.global menu_audio_data
menu_audio_data: .incbin "menu_data/menu_audio.bin"
.section .rodata.asset.loading_pixels,"a",%progbits
.balign 4
.global loading_pixels
loading_pixels: .incbin "menu_data/loading.bin"
.section .rodata.asset.results_base_pixels,"a",%progbits
.balign 4
.global results_base_pixels
results_base_pixels: .incbin "menu_data/results_base.bin"
.section .rodata.asset.results_digit_pixels,"a",%progbits
.balign 4
.global results_digit_pixels
results_digit_pixels: .incbin "menu_data/results_digits.bin"
.section .rodata.asset.results_audio_data,"a",%progbits
.balign 4
.global results_audio_data
results_audio_data: .incbin "menu_data/results_audio.bin"
