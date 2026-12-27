/* Native GBA source-cutscene decoder.
   Palette indexed 30 fps deltas and converted exact user-supplied PCM.
   Hardware timer is authoritative; Mode4 double-buffered presentation keeps
   the source video timeline separate from the independent gameplay logic. */
#include "intro.h"
extern const u32 intro_frames[],intro_offsets[],intro_audio[];
extern const u16 intro_palettes[];
extern const u8 intro_scenes[];
#define REG_DISPCNT (*(volatile u16*)0x04000000)
#define REG_VCOUNT (*(volatile u16*)0x04000006)
#define REG_KEYINPUT (*(volatile u16*)0x04000130)
#define DMA3SAD (*(volatile u32*)0x040000D4)
#define DMA3DAD (*(volatile u32*)0x040000D8)
#define DMA3CNT (*(volatile u32*)0x040000DC)
#define DMA1SAD (*(volatile u32*)0x040000BC)
#define DMA1DAD (*(volatile u32*)0x040000C0)
#define DMA1CNT (*(volatile u32*)0x040000C4)
#define TM0D (*(volatile u16*)0x04000100)
#define TM0CNT (*(volatile u16*)0x04000102)
#define TM2D (*(volatile u16*)0x04000108)
#define TM2CNT (*(volatile u16*)0x0400010A)
#define TM3D (*(volatile u16*)0x0400010C)
#define TM3CNT (*(volatile u16*)0x0400010E)
#define SOUNDCNT_L (*(volatile u16*)0x04000080)
#define SOUNDCNT_H (*(volatile u16*)0x04000082)
#define SOUNDCNT_X (*(volatile u16*)0x04000084)
#define SOUNDBIAS (*(volatile u16*)0x04000088)
#define BGPAL ((volatile u16*)0x05000000)
#define OAM ((volatile u16*)0x07000000)
#define EBUF ((u32*)0x02001000)
#define PAGE0 ((volatile u32*)0x06000000)
#define PAGE1 ((volatile u32*)0x0600A000)
#define PAGEWORDS 9600u
static void copy_words(const void *src,volatile void *dst,unsigned words){DMA3SAD=(u32)src;DMA3DAD=(u32)dst;DMA3CNT=0x84000000|words;}
static void wait_vblank(void){while(REG_VCOUNT>=160){}while(REG_VCOUNT<160){}}
static u32 elapsed(void){
 u32 h1,h2,l;
 do{h1=TM3D;l=TM2D;h2=TM3D;}while(h1!=h2);
 return (h1<<16)|l;
}
static u32 due(unsigned frame){return (frame*262144u)/30u;}
__attribute__((section(".iwram"),long_call,noinline)) static void prepare(unsigned frame){
 const u32 *p=intro_frames+(intro_offsets[frame]>>2);
 u32 *dst=EBUF;
 for(;;){
  u32 cmd=*p++;if(!cmd)break;
  dst+=cmd&65535u;
  unsigned n=(cmd>>16)&32767u;
  if(cmd&0x80000000u){u32 v=*p++;while(n--)*dst++=v;}
  else {
   // Word-copy runs; DMA large runs avoids slow ROM instruction loops.
   if(n>=32){DMA3SAD=(u32)p;DMA3DAD=(u32)dst;DMA3CNT=0x84000000|n;dst+=n;p+=n;}
   else while(n--)*dst++=*p++;
  }
 }
}
static void audio_start(void){
 TM0CNT=0;DMA1CNT=0;
 SOUNDCNT_X=0x80;SOUNDBIAS=0x0200;SOUNDCNT_L=0;
 SOUNDCNT_H=0x0B04;
 DMA1SAD=(u32)intro_audio;DMA1DAD=0x040000A0;
 DMA1CNT=0xB6400004;
 TM0D=0xFC00;TM0CNT=0x0080;
}
static void audio_stop(void){TM0CNT=0;DMA1CNT=0;SOUNDCNT_H=0x0800;SOUNDCNT_X=0;}
static void clock_start(void){
 TM2CNT=0;TM3CNT=0;TM2D=0;TM3D=0;
 TM3CNT=0x0084;TM2CNT=0x0081; // cascade + /64 source
}
static void clock_stop(void){TM2CNT=0;TM3CNT=0;}
void intro_play(volatile Debug *d,int enabled){
 for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 d->screen=3;d->cine_frame=0;d->cine_time=0;d->cine_shown=0;d->cine_late=0;d->cine_finished=0;d->cine_audio=0;
 REG_DISPCNT=0x0484; // forced blank, prepare Mode4 page0
 for(unsigned i=0;i<PAGEWORDS;i++)EBUF[i]=0;
 prepare(0);copy_words(EBUF,PAGE0,PAGEWORDS);copy_words(intro_palettes+intro_scenes[0]*256,BGPAL,128);
 wait_vblank();REG_DISPCNT=0x0404;
 clock_start();if(enabled)audio_start();d->cine_audio=enabled;d->cine_shown=1;
 unsigned front=0,scene=intro_scenes[0],lastkeys=(~REG_KEYINPUT)&1023,skip=0;
 for(unsigned f=1;f<INTRO_COUNT;f++){
  prepare(f);
  unsigned back=front^1;copy_words(EBUF,back?PAGE1:PAGE0,PAGEWORDS);
  // All source frames decoded and presented in order. The clock permits
  // measuring late presentation rather than silently dropping frames.
  do{
   wait_vblank();
   unsigned k=(~REG_KEYINPUT)&1023;
   if((k&~lastkeys)&8)skip=1;
   lastkeys=k;d->cine_time=elapsed();
   if(skip)break;
  }while(d->cine_time<due(f));
  if(skip)break;
  if(d->cine_time>due(f)+4389u)d->cine_late++;
  unsigned s=intro_scenes[f];
  if(s!=scene){copy_words(intro_palettes+s*256,BGPAL,128);scene=s;}
  REG_DISPCNT=0x0404|(back?0x10:0);
  front=back;d->cine_frame=f;d->cine_shown++;
 }
 if(!skip){
  do{wait_vblank();d->cine_time=elapsed();}while(d->cine_time<due(INTRO_COUNT));
  d->cine_finished=1;
 }
 audio_stop();clock_stop();d->cine_audio=0;
 // Return to gameplay Mode3; existing source background and OBJ palettes
 // are restored by the caller before accepting its controller commands.
 REG_DISPCNT=0x1483;
}
