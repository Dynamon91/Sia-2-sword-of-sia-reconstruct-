.syntax unified
.arm
.section .iwram,"ax",%progbits
.balign 4
.global bayou_decode
.type bayou_decode,%function
/* r0: 1,200 u16 block indices; r1: 32-byte blocks; r2: hidden page.
 * 20 groups of 8 scanlines, sixty 4-pixel columns. All words aligned.
 * Only modifies the hidden output page, never the active picture.
 */
bayou_decode:
    push {r4-r11,lr}
    mov r3,#20
1:  mov lr,#60
2:  ldrh r12,[r0],#2
    add r12,r1,r12,lsl #5
    ldmia r12,{r4-r11}
    str r4,[r2,#0]
    str r5,[r2,#240]
    str r6,[r2,#480]
    str r7,[r2,#720]
    str r8,[r2,#960]
    str r9,[r2,#1200]
    str r10,[r2,#1440]
    str r11,[r2,#1680]
    add r2,r2,#4
    subs lr,lr,#1
    bne 2b
    add r2,r2,#1680
    subs r3,r3,#1
    bne 1b
    pop {r4-r11,lr}
    bx lr
.size bayou_decode,.-bayou_decode
