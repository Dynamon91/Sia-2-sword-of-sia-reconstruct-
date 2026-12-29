/* Real native menu rendering. Source title animation/menu/arrow artwork,
   secondary screens are new functional user-requested game menus. */
#include "menu.h"
#include "menu_asset_info.h"
#include "results_audio_info.h"
#include "bayou_results_audio45.h"
extern const u16 title_anim_pixels[],menu_clean_pixels[],submenu_pixels[],arrow_pixels[];
extern const u32 menu_audio_data[];
#define REG_DISPCNT (*(volatile u16*)0x04000000)
#define REG_VCOUNT (*(volatile u16*)0x04000006)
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
#define OAM ((volatile u16*)0x07000000)
#define VRAM ((volatile u16*)0x06000000)
#define BUF ((u16*)0x02010000)
#define RGB(r,g,b) ((r)|((g)<<5)|((b)<<10))
#define GOLD RGB(31,24,5)
#define GREEN RGB(17,29,12)
#define DARK RGB(7,5,3)
#define CREAM RGB(31,30,25)
static void copy_words(const void *src,volatile void *dst,unsigned words){DMA3SAD=(u32)src;DMA3DAD=(u32)dst;DMA3CNT=0x84000000|words;}
static void wait_vblank(void){while(REG_VCOUNT>=160){}while(REG_VCOUNT<160){}}
static void pixel(int x,int y,u16 c){if(x>=0&&x<240&&y>=0&&y<160)BUF[y*240+x]=c;}
static inline __attribute__((always_inline)) void rect(int x,int y,int w,int h,u16 c){
 if(x<0){w+=x;x=0;}if(y<0){h+=y;y=0;}if(x+w>240)w=240-x;if(y+h>160)h=160-y;
 if(w<=0||h<=0)return;
 u16*p=BUF+y*240+x;for(int j=0;j<h;j++,p+=240)for(int i=0;i<w;i++)p[i]=c;
}
// Compact GBA-era pixel letterforms for newly authored screens; exact original
// MAIN MENU lettering remains in the source image, not replaced by this font.
static const u8 font[37][7]={
 {14,17,17,31,17,17,17},{30,17,17,30,17,17,30},{14,17,16,16,16,17,14},
 {30,17,17,17,17,17,30},{31,16,16,30,16,16,31},{31,16,16,30,16,16,16},
 {14,17,16,23,17,17,14},{17,17,17,31,17,17,17},{14,4,4,4,4,4,14},
 {7,2,2,2,18,18,12},{17,18,20,24,20,18,17},{16,16,16,16,16,16,31},
 {17,27,21,21,17,17,17},{17,25,21,19,17,17,17},{14,17,17,17,17,17,14},
 {30,17,17,30,16,16,16},{14,17,17,17,21,18,13},{30,17,17,30,20,18,17},
 {15,16,16,14,1,1,30},{31,4,4,4,4,4,4},{17,17,17,17,17,17,14},
 {17,17,17,17,17,10,4},{17,17,17,21,21,21,10},{17,17,10,4,10,17,17},
 {17,17,10,4,4,4,4},{31,1,2,4,8,16,31},
 {14,17,19,21,25,17,14},{4,12,4,4,4,4,14},{14,17,1,2,4,8,31},
 {30,1,1,14,1,1,30},{2,6,10,18,31,2,2},{31,16,16,30,1,1,30},
 {14,16,16,30,17,17,14},{31,1,2,4,8,8,8},{14,17,17,14,17,17,14},
 {14,17,17,15,1,1,14},{0,4,4,0,4,4,0}};
static const u8* glyph(char c){
 if(c>='A'&&c<='Z')return font[c-'A'];
 if(c>='0'&&c<='9')return font[26+c-'0'];
 if(c==':')return font[36];
 return 0;
}
__attribute__((section(".iwram"),long_call,noinline)) static void text(int x,int y,const char*s,int scale,u16 color){
 for(;*s;s++,x+=6*scale){
  const u8*g=glyph(*s);if(!g)continue;
  for(int j=0;j<7;j++)for(int i=0;i<5;i++)if(g[j]&(16>>i))rect(x+i*scale-1,y+j*scale-1,scale+2,scale+2,DARK);
  for(int j=0;j<7;j++)for(int i=0;i<5;i++)if(g[j]&(16>>i))rect(x+i*scale,y+j*scale,scale,scale,color);
 }
}
static void arrow(int x,int y){for(int j=0;j<20;j++)for(int i=0;i<17;i++){u16 c=arrow_pixels[j*17+i];if(c!=0x8000)pixel(x+i,y+j,c);}}
static void title(int x,const char*t){text(x,17,t,2,GREEN);}
static void footer(const char*t){text(9,145,t,1,CREAM);}
static void item(int x,int y,const char*t,int selected){if(selected)arrow(x-19,y-2);text(x,y,t,2,selected?GOLD:CREAM);}
static void status_line(int x,int y,const SaveRecord*r,int valid){
 if(!valid){text(x,y,"EMPTY  NEW GAME",1,CREAM);return;}
 char s[]="LEVEL 1  GEMS 00";
 unsigned n=0;for(unsigned bit=1;bit<=2097152;bit<<=1)if(r->gems&bit)n++;
 if(r->flags&LEVEL1_CLEARED){char c[]="CLEAR   GEMS 00";c[13]='0'+n/10;c[14]='0'+n%10;text(x,y,c,1,GREEN);return;}
 s[14]='0'+n/10;s[15]='0'+n%10;text(x,y,s,1,CREAM);
}
void menu_draw(int scene,int pick,int slot,const SaveRecord*slots,u32 valid,u32 flags,int frame,int error){
 if(scene==TITLE)copy_words(title_anim_pixels+frame*38400,BUF,19200);
 else if(scene==MENU)copy_words(menu_clean_pixels,BUF,19200);
 else copy_words(submenu_pixels,BUF,19200);
 if(scene==MENU)arrow(20,43+24*pick);
 if(scene==FILES){
  title(10,"SELECT FILE");
  for(int i=0;i<3;i++){char s[]="FILE 1";s[5]='1'+i;int y=42+i*31;
   item(32,y,s,i==pick);status_line(35,y+17,&slots[i],(valid>>i)&1);}
  footer("A SELECT    B BACK");
 }else if(scene==SLOT_ACTION){
  char s[]="FILE 1";s[5]='1'+slot;title(31,s);status_line(35,42,&slots[slot],1);
  item(35,66,"CONTINUE",pick==0);item(35,93,"NEW GAME",pick==1);item(35,120,"CANCEL",pick==2);
  footer("A SELECT    B BACK");
 }else if(scene==OVERWRITE){
  title(9,"NEW GAME");text(17,48,"REPLACE THIS FILE",1,CREAM);
  text(17,62,"OLD PROGRESS LOST",1,CREAM);item(38,88,"NO",pick==0);item(38,113,"YES",pick==1);footer("A SELECT    B BACK");
 }else if(scene==OPTIONS){
  title(25,"OPTIONS");item(33,50,(flags&1)?"AUDIO ON":"AUDIO OFF",pick==0);
  item(33,78,(flags&2)?"INTRO SKIP":"INTRO SHOW",pick==1);
  item(33,106,"CONTROLS",pick==2);footer("A CHANGE    B BACK");
 }else if(scene==CONTROLS){
  title(20,"CONTROLS");
  text(20,45,"D PAD  MOVE",1,CREAM);text(20,59,"A      JUMP",1,CREAM);text(20,73,"B      SWORD",1,CREAM);
  text(20,87,"UP     CLIMB",1,CREAM);text(20,101,"DOWN   CRAWL",1,CREAM);text(20,115,"START  PAUSE",1,CREAM);footer("B BACK");
 }else if(scene==CREDITS){
  title(25,"CREDITS");text(12,43,"ORIGINAL GAME",1,GOLD);text(12,55,"RFX INTERACTIVE",1,CREAM);
  text(12,70,"PLANNED PUBLISHER",1,GOLD);text(12,82,"TDK MEDIACTIVE",1,CREAM);
  text(12,100,"FAN RECONSTRUCTION",1,GOLD);text(12,112,"REFERENCE FOOTAGE",1,CREAM);
  text(12,124,"SUPPLIED BY PLAYER",1,CREAM);footer("B BACK");
 }else if(scene==PAUSE){
  title(36,"PAUSED");item(31,50,"RESUME",pick==0);item(31,78,"SAVE QUIT",pick==1);item(31,106,"OPTIONS",pick==2);footer("A SELECT    B RESUME");
 }
 if(error)text(8,133,"SAVE FAILED",1,GOLD);
 // Paint the fully assembled screen at VBlank; no running OBJ overlays.
 wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(BUF,VRAM,19200);
}
static u32 elapsed(void){u32 h1,h2,l;do{h1=TM3D;l=TM2D;h2=TM3D;}while(h1!=h2);return (h1<<16)|l;}
void menu_audio_stop(int*running){
 if(!*running)return;
 TM0CNT=0;TM2CNT=0;TM3CNT=0;DMA1CNT=0;SOUNDCNT_H=0x0800;SOUNDCNT_X=0;*running=0;
}
void menu_audio_update(int enabled,int*running){
 if(!enabled){menu_audio_stop(running);return;}
 if(*running&&elapsed()<MENU_AUDIO_SAMPLES*16u)return;
 menu_audio_stop(running);
 SOUNDCNT_X=0x80;SOUNDBIAS=0x0200;SOUNDCNT_L=0;SOUNDCNT_H=0x0B04;
 DMA1SAD=(u32)menu_audio_data;DMA1DAD=0x040000A0;DMA1CNT=0xB6400004;
 TM2CNT=0;TM3CNT=0;TM2D=0;TM3D=0;TM3CNT=0x0084;TM2CNT=0x0081;
 TM0D=0xFC00;TM0CNT=0x80;*running=1;
}
extern const u16 loading_pixels[];
/* The only "Please wait" in the submitted Level 1 clip lasts 86 source
   frames, 107.200–110.067 seconds. 171 native refreshes approximate that
   observed 2.867s display. Full intro already includes it; use this when
   loading directly into an existing campaign or skipping the full intro. */
void loading_show(volatile Debug*d){
 d->screen=11;wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(loading_pixels,VRAM,19200);
 for(int i=0;i<171;i++)wait_vblank();
}

/* Source results values are dynamic. 4 observed pickup skulls correspond
 * to displayed 20 in the supplied clip; five points per pickup and the
 * visible additive 22+20+5+5=52 are a provisional scoring interpretation.
 * Enemy defeats remain separately counted, not conflated with pickups. */
static unsigned bitcount(u32 x){unsigned c=0;while(x){c+=x&1;x>>=1;}return c;}
LevelResult level_result(const SaveRecord*r){
 LevelResult v;
 v.seconds=(r->frames>4294967u?4294967u:r->frames)*1000u/59728u;
 if(v.seconds>5999)v.seconds=5999;
 v.gems=bitcount(r->gems&4194303u);v.skull_pickups=bitcount(r->complete&15u);v.skull_points=v.skull_pickups*5;
 v.health=(r->flags>>4)&15;v.energy=r->flags&15;
 v.rating=v.gems+v.skull_points+v.health+v.energy;
 v.defeats=0;for(unsigned i=0;i<30;i+=2)if(((r->guard>>i)&3)==2)v.defeats++;
 if(((r->birds>>5)&3)==2)v.defeats++;
 if(((r->birds>>8)&3)==2)v.defeats++;
 for(unsigned i=13;i<=19;i+=2)if(((r->birds>>i)&3)==2)v.defeats++;
 return v;
}
extern const u16 results_base_pixels[],results_digit_pixels[];
extern const u32 results_audio_data[];
static void result_digit(int x,int y,unsigned d){const u16*g=results_digit_pixels+(d%10)*160;
 for(int j=0;j<16;j++)for(int i=0;i<10;i++){u16 col=g[j*10+i];if(col)pixel(x+i,y+j,col);}}
static void result_pair(int x,int y,unsigned n){if(n>99)n=99;result_digit(x,y,n/10);result_digit(x+8,y,n%10);}
void results_draw(const SaveRecord*r){
 LevelResult v=level_result(r);
 copy_words(results_base_pixels,BUF,19200);
 result_pair(128,21,v.seconds/60);result_pair(152,21,v.seconds%60);
 result_pair(64,53,v.gems);result_pair(64,93,v.skull_points);
 result_pair(151,53,v.health);result_pair(151,93,v.energy);result_pair(168,125,v.rating);
 wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(BUF,VRAM,19200);
}
void results_audio_update(int enabled,int*running,int*started){
 if(!enabled){menu_audio_stop(running);return;}
 if(*started){if(*running&&elapsed()>=RESULTS_AUDIO_SAMPLES*16u)menu_audio_stop(running);return;}
 menu_audio_stop(running);*started=1;
 SOUNDCNT_X=0x80;SOUNDBIAS=0x0200;SOUNDCNT_L=0;SOUNDCNT_H=0x0B04;
 DMA1SAD=(u32)results_audio_data;DMA1DAD=0x040000A0;DMA1CNT=0xB6400004;
 TM2CNT=0;TM3CNT=0;TM2D=0;TM3D=0;TM3CNT=0x0084;TM2CNT=0x0081;
 TM0D=0xFC00;TM0CNT=0x80;*running=1;
}

/* Original Level2 supplied result artwork, variable numbers composed at
 * runtime using the same actual source digit font. */
extern const u16 bayou_results45_base[];
extern const u32 bayou_results45_audio[];
void bayou_results_draw(const LevelResult*v){
 copy_words(bayou_results45_base,BUF,19200);
 result_pair(128,21,v->seconds/60);result_pair(152,21,v->seconds%60);
 result_pair(64,53,v->gems);result_pair(64,93,v->skull_points);
 result_pair(151,53,v->health);result_pair(151,93,v->energy);result_pair(168,125,v->rating);
 wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(BUF,VRAM,19200);
}
extern const u16 mountain69_results_base[];
void mountain_results_draw(const LevelResult*v){
 copy_words(mountain69_results_base,BUF,19200);
 result_pair(128,21,v->seconds/60);result_pair(152,21,v->seconds%60);
 result_pair(64,53,v->gems);result_pair(64,93,v->skull_points);
 result_pair(151,53,v->health);result_pair(151,93,v->energy);result_pair(168,125,v->rating);
 wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(BUF,VRAM,19200);
}
void bayou_results_audio_update(int enabled,int*running,int*started){
 if(!enabled){menu_audio_stop(running);return;}
 if(*started){if(*running&&elapsed()>=BAYOU_RESULTS_AUDIO_SAMPLES*16u)menu_audio_stop(running);return;}
 menu_audio_stop(running);*started=1;
 SOUNDCNT_X=0x80;SOUNDBIAS=0x0200;SOUNDCNT_L=0;SOUNDCNT_H=0x0B04;
 DMA1SAD=(u32)bayou_results45_audio;DMA1DAD=0x040000A0;DMA1CNT=0xB6400004;
 TM2CNT=0;TM3CNT=0;TM2D=0;TM3D=0;TM3CNT=0x0084;TM2CNT=0x0081;
 TM0D=0xFC00;TM0CNT=0x80;*running=1;
}

/* The supplied Bayou source does not show Game Over. This fallback screen
 * uses the established source-derived menu backdrop and existing font. */
static void stage_gameover_draw(int pick,int gems,int reset){
 copy_words(submenu_pixels,BUF,19200);
 title(65,"GAME OVER");
 char count[]="GEMS 00";
 count[5]='0'+(gems/10)%10;count[6]='0'+gems%10;
 text(96,44,count,1,CREAM);
 item(40,66,"CONTINUE",pick==0);
 item(40,96,"QUIT TO FILES",pick==1);
 if(reset==2)text(40,125,"RETRY CHECKPOINT",1,GREEN);
 else if(reset)text(62,125,"RETRY LEVEL",1,GREEN);
 else text(54,125,"PROGRESS SAVED",1,GREEN);
 footer("A SELECT    B QUIT");
 wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;*(volatile u16*)0x04000050=0;*(volatile u16*)0x04000054=0;copy_words(BUF,VRAM,19200);
}

void bayou_gameover_draw(int pick,int gems){stage_gameover_draw(pick,gems,0);}
// Actual source Mountain Tops Continue? scene F7435–7510. Only recorded
// countdown numerals 10/9/8 are direct; further digits use the existing
// source result glyphs in the sampled source gold color. The actual menu
// has native selectable input and a countdown, not sequence playback.
extern const u16 mountain70_continue_base[],mountain70_continue_counts[],mountain70_continue_words[],mountain70_continue_confirm[];
extern const u32 mountain70_continue_idle_audio[],mountain70_continue_accept_audio[];
static void continue_patch(const u16*src,int x,int y,int w,int h){for(int j=0;j<h;j++){for(int i=0;i<w;i++)BUF[(y+j)*240+x+i]=*src++;}}
void mountain_continue_draw(int count,int phase,int pick){
 copy_words(mountain70_continue_base,BUF,19200);
 if(phase){continue_patch(mountain70_continue_confirm+(phase>4?3:phase-1)*197*111,23,49,197,111);}
 else{
  if(count>=8)continue_patch(mountain70_continue_counts+(10-(count>10?10:count))*29*17,101,107,29,17);
  else{const u16*g=results_digit_pixels+(count<0?0:count>7?7:count)*160;for(int y=0;y<16;y++)for(int x=0;x<10;x++)if(g[y*10+x])pixel(111+x,108+y,0x02DF);}
  if(count&1)continue_patch(mountain70_continue_words+98*22,68,131,98,22);
  if(pick){for(int y=132;y<153;y++)for(int x=70;x<166;x++)pixel(x,y,0x0C6A);text(96,139,"QUIT?",1,0x02DF);}
 }
 wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;*(volatile u16*)0x04000050=0;*(volatile u16*)0x04000054=0;copy_words(BUF,VRAM,19200);
}
void mountain_gameover_draw(int pick,int gems,int checkpoint){(void)gems;(void)checkpoint;mountain_continue_draw(10,0,pick);}
void mountain_continue_audio(int accept,int enabled,int*running){
 menu_audio_stop(running);if(!enabled)return;
 SOUNDCNT_X=0x80;SOUNDBIAS=0x0200;SOUNDCNT_L=0;SOUNDCNT_H=0x0B04;
 DMA1SAD=(u32)(accept?mountain70_continue_accept_audio:mountain70_continue_idle_audio);DMA1DAD=0x040000A0;DMA1CNT=0xB6400004;
 TM2CNT=0;TM3CNT=0;TM2D=0;TM3D=0;TM3CNT=0x0084;TM2CNT=0x0081;
 TM0D=0xFC00;TM0CNT=0x80;*running=1;
}
void mountain_continue_audio_tick(int accept,int*running){unsigned n=accept?29491u:28672u;if(*running&&elapsed()>=n*16u)menu_audio_stop(running);}


extern const u16 bayou_map_world[],bayou_map_level[];
extern const u32 bayou_map_world_audio[],bayou_map_level_audio[];
void bayou_map_audio(int page,int enabled,int*running){
 const u32*clip=page?bayou_map_level_audio:bayou_map_world_audio;
 menu_audio_stop(running);if(!enabled)return;
 SOUNDCNT_X=0x80;SOUNDBIAS=0x0200;SOUNDCNT_L=0;SOUNDCNT_H=0x0B04;
 DMA1SAD=(u32)clip;DMA1DAD=0x040000A0;DMA1CNT=0xB6400004;
 TM2CNT=0;TM3CNT=0;TM2D=0;TM3D=0;TM3CNT=0x0084;TM2CNT=0x0081;
 TM0D=0xFC00;TM0CNT=0x80;*running=1;
}
void bayou_map_draw(int page){
 wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;
 copy_words(page?bayou_map_level:bayou_map_world,BUF,19200);
 text(4,4,page?"THE BAYOU":"THE ISLAND",1,CREAM);
 copy_words(BUF,VRAM,19200);
}
void bayou_map_audio_tick(int page,int*running){
 unsigned limit=page?65536u:46421u;
 if(*running&&elapsed()>=limit*16u)menu_audio_stop(running);
}
extern const u16 mountain_map[];
extern const u32 mountain_world_audio[],mountain_map_audio[];
void mountain_map_draw(int page){
 if(!page){bayou_map_draw(0);return;}
 wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(mountain_map,BUF,19200);
 text(4,4,"MOUNTAIN TOPS",1,CREAM);copy_words(BUF,VRAM,19200);
}
void mountain_map_audio_start(int page,int enabled,int*running){
 menu_audio_stop(running);if(!enabled)return;
 SOUNDCNT_X=0x80;SOUNDBIAS=0x0200;SOUNDCNT_L=0;SOUNDCNT_H=0x0B04;
 DMA1SAD=(u32)(page?mountain_map_audio:mountain_world_audio);DMA1DAD=0x040000A0;DMA1CNT=0xB6400004;
 TM2CNT=0;TM3CNT=0;TM2D=0;TM3D=0;TM3CNT=0x0084;TM2CNT=0x0081;
 TM0D=0xFC00;TM0CNT=0x80;*running=1;
}
void mountain_map_audio_tick(int page,int*running){
 unsigned limit=page?77005u:24576u;
 if(*running&&elapsed()>=limit*16u)menu_audio_stop(running);
}

extern const u16 mountain_zoom[];
void mountain_map_zoom_draw(int phase){
 wait_vblank();REG_DISPCNT=0x0403;copy_words(mountain_zoom+phase*38400,BUF,19200);
 text(4,4,"MOUNTAIN TOPS",1,CREAM);copy_words(BUF,VRAM,19200);
}
