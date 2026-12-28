ENTRY(_start)
SECTIONS {
 . = 0x08000000;
 .text : { KEEP(*(.text.start)) *(.text*) KEEP(*(.rodata.save_signature)) *(.rodata*) }
 . = ALIGN(4);
 .data : { *(.data*) }
 . = ALIGN(4);
 __rom_data_end = .;
 .iwram 0x03000000 : AT(__rom_data_end) { __iwram_start = .; *(.iwram*) . = ALIGN(4); __iwram_end = .; }
 /* The native main/Bayou stack is live above the IWRAM renderer. */
 ASSERT(__iwram_end <= 0x03006C00, "IWRAM renderer leaves insufficient native stack")
 __iwram_load = LOADADDR(.iwram);
 __rom_load_end = LOADADDR(.iwram) + SIZEOF(.iwram);
 ASSERT(__rom_load_end <= 0x0A000000, "GBA ROM exceeds 32 MiB cartridge space")
 /DISCARD/ : { *(.comment*) *(.ARM.attributes*) *(.ARM.exidx*) *(.eh_frame*) }
}
