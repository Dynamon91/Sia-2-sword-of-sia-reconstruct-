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
void mountain_gameover_draw(int pick,int gems,int checkpoint);
void mountain_continue_draw(int count,int phase,int pick);
void mountain_continue_audio(int accept,int enabled,int*running);
void mountain_continue_audio_tick(int accept,int*running);

void bayou_results_draw(const LevelResult*v);
void mountain_results_draw(const LevelResult*v);
void bayou_results_audio_update(int enabled,int*running,int*started);

void bayou_map_draw(int page);
void bayou_map_audio(int page,int enabled,int*running);
void bayou_map_audio_tick(int page,int*running);
void mountain_map_draw(int page);
void mountain_map_zoom_draw(int phase);
void mountain_map_audio_start(int page,int enabled,int*running);
void mountain_map_audio_tick(int page,int*running);
