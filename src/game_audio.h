#pragma once
#include "intro.h"
enum { SFX_ORB=1,SFX_GEM=2,SFX_HIT=3,SFX_LAND=4,SFX_CHECKPOINT=5,SFX_WATER=6,SFX_SWORD=7 };
typedef struct {
 int running,level;u32 effect_end,effects,loops,music_end;
 int active,request,deferred;
 u32 requested[7],started[7],suppressed,preemptions,wrap_with_effect,last_started,wraps;
} GameAudio;
void game_audio_update(GameAudio*a,int enabled);
void game_audio_stop(GameAudio*a);
void game_audio_effect(GameAudio*a,int effect);

void game_audio_flush(GameAudio*a);
void game_audio_debug(GameAudio*a);
