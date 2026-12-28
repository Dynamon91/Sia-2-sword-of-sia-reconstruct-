.section .rodata.bridge,"a",%progbits
.section .rodata.asset.bridge_palette,"a",%progbits
.balign 4
.global bridge_palette
bridge_palette: .incbin "bridge_data/palette.bin"
.section .rodata.asset.bridge_bg,"a",%progbits
.balign 4
.global bridge_bg
bridge_bg: .incbin "bridge_data/bg_packed_v46.bin"
.section .rodata.asset.bridge_terrain,"a",%progbits
.balign 4
.global bridge_terrain
bridge_terrain: .incbin "bridge_data/terrain.bin"
.section .rodata.asset.bridge_run_offsets,"a",%progbits
.balign 4
.global bridge_run_offsets
bridge_run_offsets: .incbin "bridge_data/run_offsets.bin"
.section .rodata.asset.bridge_runs,"a",%progbits
.balign 4
.global bridge_runs
bridge_runs: .incbin "bridge_data/runs.bin"
.section .rodata.asset.bridge_ui_data,"a",%progbits
.balign 4
.global bridge_ui_data
bridge_ui_data: .incbin "bridge_data/ui_data.bin"
.section .rodata.asset.bridge_ui_offsets,"a",%progbits
.balign 4
.global bridge_ui_offsets
bridge_ui_offsets: .incbin "bridge_data/ui_offsets.bin"
.section .rodata.asset.bridge_ui_runs,"a",%progbits
.balign 4
.global bridge_ui_runs
bridge_ui_runs: .incbin "bridge_data/ui_runs.bin"
.section .rodata.asset.thorn_data,"a",%progbits
.balign 4
.global thorn_data
thorn_data: .incbin "bridge_data/thorn.bin"
.section .rodata.asset.lever_off_data,"a",%progbits
.balign 4
.global lever_off_data
lever_off_data: .incbin "bridge_data/lever_off.bin"
.section .rodata.asset.lever_on_data,"a",%progbits
.balign 4
.global lever_on_data
lever_on_data: .incbin "bridge_data/lever_on.bin"

.section .rodata.asset.summit_down_data,"a",%progbits
.balign 4
.global summit_down_data
summit_down_data: .incbin "bridge_data/summit_down.bin"

.section .rodata.asset.summit_up_data,"a",%progbits
.balign 4
.global summit_up_data
summit_up_data: .incbin "bridge_data/summit_up.bin"

.section .rodata.asset.summit_gate_data,"a",%progbits
.balign 4
.global summit_gate_data
summit_gate_data: .incbin "bridge_data/summit_gate.bin"


.section .rodata.asset.mountain_repeat,"a",%progbits
.balign 4
.global mountain_repeat
mountain_repeat: .incbin "bridge_data/mountain_repeat.bin"
.section .rodata.asset.mountain_offsets,"a",%progbits
.balign 4
.global mountain_offsets
mountain_offsets: .incbin "bridge_data/mountain_offsets.bin"
.section .rodata.asset.mountain_runs,"a",%progbits
.balign 4
.global mountain_runs
mountain_runs: .incbin "bridge_data/mountain_runs.bin"

.section .rodata.asset.volcano_repeat,"a",%progbits
.balign 4
.global volcano_repeat
volcano_repeat: .incbin "bridge_data/volcano_repeat.bin"
.section .rodata.asset.volcano_offsets,"a",%progbits
.balign 4
.global volcano_offsets
volcano_offsets: .incbin "bridge_data/volcano_offsets.bin"
.section .rodata.asset.volcano_runs,"a",%progbits
.balign 4
.global volcano_runs
volcano_runs: .incbin "bridge_data/volcano_runs.bin"

.section .rodata.asset.opening_tree_data,"a",%progbits
.balign 4
.global opening_tree_data
opening_tree_data: .incbin "bridge_data/opening_tree_data.bin"

.section .rodata.asset.opening_tree_offsets,"a",%progbits
.balign 4
.global opening_tree_offsets
opening_tree_offsets: .incbin "bridge_data/opening_tree_offsets.bin"

.section .rodata.asset.opening_tree_runs,"a",%progbits
.balign 4
.global opening_tree_runs
opening_tree_runs: .incbin "bridge_data/opening_tree_runs.bin"

.section .rodata.asset.bridge_tree_data,"a",%progbits
.balign 4
.global bridge_tree_data
bridge_tree_data: .incbin "bridge_data/bridge_tree_data.bin"

.section .rodata.asset.bridge_tree_offsets,"a",%progbits
.balign 4
.global bridge_tree_offsets
bridge_tree_offsets: .incbin "bridge_data/bridge_tree_offsets.bin"

.section .rodata.asset.bridge_tree_runs,"a",%progbits
.balign 4
.global bridge_tree_runs
bridge_tree_runs: .incbin "bridge_data/bridge_tree_runs.bin"
