/* Native GBA Direct Sound A/B using only source-upload audio. Channel A
   contains a provisional repeated-source excerpt; B plays extracted source
   event residuals. Same Timer0 clock, separately scheduled DMA1/DMA2. */
#include "game_audio.h"
#include "game_audio_info.h"
extern const u32 source_bgm[],source_orb_sfx[],source_gem_sfx[],source_hit_sfx[],source_land_sfx[],source_checkpoint_sfx[],source_water_sfx[],source_sword_sfx[];
extern const u32 source_bayou_bgm[],mountain_bgm_audio[];
#define MOUNTAIN_BGM_SAMPLES 65536u
#define BAYOU_BGM_SAMPLES 245760u
#define REG16(x) (*(volatile u16*)(x))
#define REG32(x) (*(volatile u32*)(x))
#define DMA1SAD REG32(0x040000BC)
#define DMA1DAD REG32(0x040000C0)
#define DMA1CNT REG32(0x040000C4)
#define DMA2SAD REG32(0x040000C8)
#define DMA2DAD REG32(0x040000CC)
#define DMA2CNT REG32(0x040000D0)
#define T0D REG16(0x04000100)
#define T0C REG16(0x04000102)
#define T2D REG16(0x04000108)
#define T2C REG16(0x0400010A)
#define T3D REG16(0x0400010C)
#define T3C REG16(0x0400010E)
#define SCL REG16(0x04000080)
#define SCH REG16(0x04000082)
#define SCX REG16(0x04000084)
#define BIAS REG16(0x04000088)
static u32 elapsed(void){u32 h1,h2,l;do{h1=T3D;l=T2D;h2=T3D;}while(h1!=h2);return (h1<<16)|l;}
/* Deadlines are in Timer2 ticks (262144 Hz, 16 per PCM sample).
   A uses FIFO A, B uses FIFO B. Resetting A alone at a loop boundary
   must not clear, restart or truncate a concurrently playing B cue. */
static int reached(u32 now,u32 deadline){return (int)(now-deadline)>=0;}
static int priority(int e){return e==SFX_CHECKPOINT?7:e==SFX_WATER?6:e==SFX_GEM?5:e==SFX_HIT?4:e==SFX_SWORD?3:e==SFX_ORB?2:e==SFX_LAND?1:0;}
void game_audio_stop(GameAudio*a){
 if(!a->running)return;
 T0C=0;T2C=0;T3C=0;DMA1CNT=DMA2CNT=0;SCH=0x8800;SCX=0;
 a->running=0;a->effect_end=0;a->active=a->request=a->deferred=0;
}
static void music_start(GameAudio*a,u32 now){
 DMA1CNT=0;SCH=a->active==SFX_CHECKPOINT?0x3808:0x3B08; /* A reset only; independent FIFO B survives. */
 DMA1SAD=(u32)(a->level==3?mountain_bgm_audio:a->level==2?source_bayou_bgm:source_bgm);DMA1DAD=0x040000A0;DMA1CNT=0xB6400004;
 a->music_end=now+(a->level==3?MOUNTAIN_BGM_SAMPLES:a->level==2?BAYOU_BGM_SAMPLES:BGM_SAMPLES)*16u;a->loops++;
}
static void start(GameAudio*a){
 SCX=0x80;BIAS=0x0200;SCL=0;SCH=0xBB08;
 T2C=T3C=0;T2D=T3D=0;T3C=0x0084;T2C=0x0081;
 music_start(a,0);
 T0D=0xFC00;T0C=0x0080;a->running=1;
}
static void effect_start(GameAudio*a,int effect){
 DMA2CNT=0;SCH=effect==SFX_CHECKPOINT?0xB008:0xB308; /* B reset only; mute A during captured checkpoint excerpt. */
 const u32*p;u32 n;
 if(effect==SFX_ORB){p=source_orb_sfx;n=ORB_SAMPLES;}
 else if(effect==SFX_GEM){p=source_gem_sfx;n=GEM_SAMPLES;}
 else if(effect==SFX_HIT){p=source_hit_sfx;n=HIT_SAMPLES;}
 else if(effect==SFX_LAND){p=source_land_sfx;n=LAND_SAMPLES;}
 else if(effect==SFX_CHECKPOINT){p=source_checkpoint_sfx;n=CHECKPOINT_SAMPLES;}
 else if(effect==SFX_WATER){p=source_water_sfx;n=WATER_SAMPLES;}
 else if(effect==SFX_SWORD){p=source_sword_sfx;n=SWORD_SAMPLES;}
 else return;
 DMA2SAD=(u32)p;DMA2DAD=0x040000A4;DMA2CNT=0xB6400004;
 a->active=effect;a->effect_end=elapsed()+n*16u;
 a->effects++;a->started[effect-1]++;a->last_started=effect;
}
void game_audio_update(GameAudio*a,int enabled){
 if(!enabled){game_audio_stop(a);return;}
 if(!a->running){start(a);return;}
 u32 t=elapsed();
 if(a->active&&reached(t,a->effect_end)){
  DMA2CNT=0;SCH=0xB308;a->effect_end=0;a->active=0;
 }
 if(reached(t,a->music_end)){
  a->wraps++;if(a->active)a->wrap_with_effect++;
  music_start(a,t); /* don't reset timer or B FIFO */
 }
}
void game_audio_effect(GameAudio*a,int effect){
 if(!a->running||effect<1||effect>7)return;
 a->requested[effect-1]++;
 /* One request per game frame: collectible/impact beats incidental landing.
    The old code started both then immediately cut the first sample. */
 if(priority(effect)>priority(a->request)){
  if(a->request)a->suppressed++;
  a->request=effect;
 }else a->suppressed++;
}
void game_audio_flush(GameAudio*a){
 if(!a->running)return;
 int effect=a->request;a->request=0;
 /* The captured checkpoint briefly replaces the source music. Start exactly
    on the scheduled activation edge, never queue it behind a landing. */
 if(effect==SFX_CHECKPOINT){
  if(a->active)a->preemptions++;
  if(a->deferred){a->suppressed++;a->deferred=0;}
  effect_start(a,effect);return;
 }
 if(a->active==SFX_CHECKPOINT){
  if(effect)a->suppressed++;
  return;
 }
 if(effect==SFX_WATER){
  if(a->active)a->preemptions++;
  if(a->deferred){a->suppressed++;a->deferred=0;}
  effect_start(a,effect);return;
 }
 if(a->active){
  if(effect==SFX_LAND){a->suppressed++;effect=0;}
  /* A significant cue interrupts only an incidental landing. Preserve the
     other active residuals and defer the strongest new event at most once. */
  if(effect&&a->active==SFX_LAND){
   a->preemptions++;effect_start(a,effect);return;
  }
  if(effect){
   if(priority(effect)>priority(a->deferred)){
    if(a->deferred)a->suppressed++;
    a->deferred=effect;
   }else a->suppressed++;
  }
  return;
 }
 if(a->deferred){
  if(effect&&priority(effect)>priority(a->deferred)){
   int older=a->deferred;a->deferred=effect;effect=older;
  }else{
   int newer=effect;effect=a->deferred;a->deferred=0;
   if(newer==SFX_LAND)a->suppressed++;
   else a->deferred=newer;
  }
 }
 if(effect)effect_start(a,effect);
}
void game_audio_debug(GameAudio*a){
 volatile u32*d=(volatile u32*)0x020003C0;
 d[0]=0x41554432;d[1]=a->active;d[2]=a->deferred;d[3]=a->loops;d[4]=a->wraps;
 d[5]=a->wrap_with_effect;d[6]=a->suppressed;d[7]=a->preemptions;d[8]=a->last_started;
 for(int i=0;i<4;i++){d[9+i]=a->requested[i];d[13+i]=a->started[i];}
 d[17]=a->running?elapsed():0;d[18]=a->music_end;d[19]=a->effect_end;d[20]=a->requested[4];d[21]=a->started[4];d[22]=a->active==SFX_CHECKPOINT;d[23]=a->requested[5];d[24]=a->started[5];d[25]=a->requested[6];d[26]=a->started[6];
}
