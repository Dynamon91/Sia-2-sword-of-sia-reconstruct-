#pragma once
#define INTRO_COUNT 3226
typedef unsigned int u32;
typedef unsigned short u16;
typedef unsigned char u8;
typedef struct {u32 magic,tick,screen,x,y,mode,gem,face,grounded,attack,cine_frame,cine_time,cine_shown,cine_late,cine_audio,cine_finished;} Debug;
void intro_play(volatile Debug *debug,int enabled);
