.syntax unified
.arm
.section .text.start,"ax",%progbits
.global _start
_start:
    b reset
    .space 188
reset:
    ldr sp, =0x03007F00
    ldr r0, =__iwram_load
    ldr r1, =__iwram_start
    ldr r2, =__iwram_end
copy_iwram:
    cmp r1,r2
    ldrlo r3,[r0],#4
    strlo r3,[r1],#4
    blo copy_iwram
    bl main
1:  b 1b
