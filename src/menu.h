#pragma once
#include "save.h"
enum {TITLE=0,MENU=1,PLAY=2,INTRO=3,FILES=4,SLOT_ACTION=5,OPTIONS=6,CREDITS=7,PAUSE=8,OVERWRITE=9,CONTROLS=10,RESULTS=12};
void menu_draw(int scene,int pick,int slot,const SaveRecord*slots,u32 valid,u32 flags,int title_frame,int error);
void menu_audio_update(int enabled,int*running);
void menu_audio_stop(int*running);
void loading_show(volatile Debug*d);

#define LEVEL1_CLEARED 0x40000000u
typedef struct {u32 seconds,gems,skull_pickups,skull_points,health,energy,rating,defeats;} LevelResult;
LevelResult level_result(const SaveRecord*r);
void results_draw(const SaveRecord*r);
void results_audio_update(int enabled,int*running,int*started);

void bayou_gameover_draw(int pick,int gems);
