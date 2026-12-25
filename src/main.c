#include "game.h"
#include "settings.h"
/* Standard emulator SRAM detection marker. */
static const char save_type[] __attribute__((used))="SRAM_V113";
#define SETTINGS_SRAM ((volatile unsigned char *)0x0E000000)
#include "alignment.h"
#include "scenery.h"
#include "crawl_sky.h"
#include "story.h"
#include "view_camera.h"
#include "ladder.h"
#include "loading.h"
extern const unsigned char loading_screen[],crawl_cycle[];
#include "../assets/assets.h"
#include "../assets/room.h"
#include "../assets/ui.h"
extern const unsigned char island_gap_background[],lever_entry_background[],lever_room_background[];
extern const unsigned char continuation_background[],bridge_run_background[],riser_background[],upper_background[],ui_digit5_tiles[];
extern const unsigned char ramp_lower_background[],ramp_upper_background[];
extern const unsigned char cliff_background[],guard_background[],guard_sprite[];
extern const unsigned char ambient_gems[],ledge_cycle[],jump_cycle[],cloud_strip[];
extern const unsigned char ladder_cycle[],ladder_attack_cycle[],ladder_attack_bounds[],ladder_upper_guard[];
extern const unsigned char checkpoint_island_background[],checkpoint_heart[];
extern const unsigned char tail_cave_background[],tail_bridge_background[],tail_ledge_background[],tail_float_background[],tail_sacks_background[],tail_portal_background[];
extern const unsigned char w1l2_forest_background[],w1l2_platform_background[],w1l2_rope_background[];
extern const unsigned char w1l2_swamp_background[],w1l2_islands_background[],w1l2_hut_background[],w1l2_pads_background[],w1l2_boss_background[];
extern const unsigned char w1l2_swamp_sprite[],w1l2_hut_guard[];
extern const unsigned char gap_background[],guard2_sprite[],walk_cycle[],attack_cycle[],ui_more_tiles[];
extern const unsigned char bridge_background[],bridge_sky[],bridge_run[];
extern const unsigned char room_backdrop[],room_spans[],bridge_backdrop[],bridge_spans[];
typedef unsigned short u16;
#define REG16(a) (*(volatile u16 *)(a))
#define REG32(a) (*(volatile unsigned *)(a))
#define RGB(r,g,b) ((r)|((g)<<5)|((b)<<10))
enum { TITLE,MENU,INTRO,STORY,OPTIONS,CREDITS,ARRIVAL,LAB,PAUSE,TUTORIAL,GAME_OVER,LOADING,GAME_CLEAR };
static volatile u16 *page;
static const u16 *pending_palette;
static unsigned front,state,selection,story_index,option_index,dirty;
static unsigned sound_enabled,intro_enabled,paused,previous_keys;
static unsigned clock_ticks,clock_last,audio_end,audio_active,intro_frame;
static unsigned arrival_index,loading_age;
static u16 object_shadow[128*4];
static unsigned char intro_cache[ASSET_FRAME_BYTES] __attribute__((aligned(4)));
static unsigned char intro_delta[ASSET_FRAME_BYTES] __attribute__((aligned(4)));
static volatile unsigned intro_decoded;
static Game game;
static ViewCamera view_camera;
static int sprite_dx,sprite_dy;
extern const unsigned char lever_lowered[];
extern const unsigned char scroll_world[],scroll_world_open[],scroll_world_sky[],scroll_cloud[];
extern const unsigned char crawl_passage_sky_patch[];
extern const unsigned char crawl_passage_roof_patch[];
static const u16 lab_palette[256]={
 RGB(3,5,10),RGB(8,12,18),RGB(10,18,19),RGB(25,21,12),RGB(23,10,15),RGB(30,29,24),
 [240]=0,[241]=RGB(31,31,31),[242]=RGB(31,26,10),[243]=RGB(10,27,30),[244]=RGB(1,3,6),[245]=RGB(27,12,17)
};
static inline __attribute__((always_inline)) void pixel(int x,int y,unsigned color){
 if((unsigned)x>=240||(unsigned)y>=160)return;
 volatile u16 *p=page+y*120+(x>>1);u16 v=*p;
 *p=(x&1)?(u16)((v&255)|(color<<8)):(u16)((v&65280)|color);
}
static void rect(int x,int y,int w,int h,unsigned color){
 int x2=x+w,y2=y+h;if(x<0)x=0;if(y<0)y=0;if(x2>240)x2=240;if(y2>160)y2=160;
 if(x>=x2||y>=y2)return;
 u16 pair=(u16)(color|(color<<8));
 for(int py=y;py<y2;py++){
  int px=x;volatile u16 *p=page+py*120+(px>>1);
  if(px&1){*p=(u16)((*p&255)|(color<<8));++p;++px;}
  for(;px+1<x2;px+=2)*p++=pair;
  if(px<x2)*p=(u16)((*p&65280)|color);
 }
}
static void __attribute__((section(".romtext"),noinline)) text(int x,int y,const char *s,unsigned color){
 int origin=x;
 for(;*s;s++){
  if(*s=='\n'){x=origin;y+=10;continue;}
  unsigned c=(unsigned char)*s;if(c<32||c>127)c='?';
  const unsigned char *glyph=asset_font+(c-32)*8;
  for(int row=0;row<8;row++)for(int bit=0;bit<6;bit++)
   if(glyph[row]&(1u<<bit))pixel(x+bit,y+row,color);
  x+=6;
 }
}
static void __attribute__((section(".romtext"),noinline)) wrapped(int x,int y,const char *s,unsigned color){
 int origin=x;
 while(*s){
  if(*s==' '){x+=6;s++;continue;}
  if(*s=='\n'){x=origin;y+=10;s++;continue;}
  int len=0;while(s[len]&&s[len]!=' '&&s[len]!='\n')len++;
  if(x+len*6>228){x=origin;y+=10;}
  for(int i=0;i<len;i++){
   char one[2];one[0]=*s++;one[1]=0;text(x,y,one,color);x+=6;
  }
 }
}
static void __attribute__((section(".romtext"),noinline)) number(int x,int y,unsigned value,unsigned color){
 char b[11];unsigned n=0;
 do{b[n++]=(char)('0'+value%10);value/=10;}while(value);
 for(unsigned i=0;i<n/2;i++){char t=b[i];b[i]=b[n-i-1];b[n-i-1]=t;}
 b[n]=0;text(x,y,b,color);
}
/* Counts beyond the five recorded digit tiles draw the native font doubled
   inside the same 16x16 pickup cell. Identified approximation: recorded
   glyphs for 6..9 have not been recovered from the supplied video yet. */
static void __attribute__((section(".romtext"),noinline)) big_digit(int x,int y,unsigned value,unsigned color){
 char b[3];unsigned n=0;
 do{b[n++]=(char)('0'+value%10);value/=10;}while(value&&n<2);
 for(int pass=0;pass<2;pass++){
  int cx=x+(n==1?2:0)+(pass?0:1),cy=y+(pass?0:1);
  for(unsigned i=n;i>0;i--){
   unsigned c=(unsigned char)b[i-1]-32;
   const unsigned char *glyph=asset_font+c*8;
   for(int row=0;row<8;row++)for(int col=0;col<6;col++)
    if(glyph[row]&(1u<<col))
     for(int sy=0;sy<2;sy++)for(int sx=0;sx<2;sx++)
      pixel(cx+col*2+sx,cy+row*2+sy,pass?color:244);
   cx+=12;
  }
 }
}
static void image(const unsigned char *p){
 pending_palette=(const u16*)p;
 REG32(0x040000D4)=(unsigned)(p+512);REG32(0x040000D8)=(unsigned)page;
 REG32(0x040000DC)=0x84000000|9600;
}
static void blit(unsigned frame){image(assets_visuals+frame*ASSET_FRAME_BYTES);}
static void clear(void){
 const volatile unsigned zero=0;
 pending_palette=lab_palette;
 REG32(0x040000D4)=(unsigned)&zero;REG32(0x040000D8)=(unsigned)page;
 REG32(0x040000DC)=0x85000000|9600;
}
static void wait_frame(void){
 while(REG16(0x04000006)>=160){}
 while(REG16(0x04000006)<160){}
}
static void __attribute__((section(".romtext"),noinline)) ui_init(void){
 REG32(0x040000D4)=(unsigned)ui_palette;REG32(0x040000D8)=0x05000200;
 REG32(0x040000DC)=0x84000000|128;
 REG32(0x040000D4)=(unsigned)ui_tiles;REG32(0x040000D8)=0x06014000;
 REG32(0x040000DC)=0x84000000|(UI_TILE_BYTES/4);
 REG32(0x040000D4)=(unsigned)ui_more_tiles;REG32(0x040000D8)=0x06014000+UI_TILE_BYTES;
 REG32(0x040000DC)=0x84000000|128;
 REG32(0x040000D4)=(unsigned)ui_digit5_tiles;REG32(0x040000D8)=0x06010000+720*32;
 REG32(0x040000DC)=0x84000000|64;
}
static void ui_hide(void){for(unsigned i=0;i<128;i++)object_shadow[i*4]=0x0200;}
static void ui_object(unsigned slot,unsigned x,unsigned y,unsigned size,unsigned tile){
 object_shadow[slot*4]=(u16)((y&255)|0x2000);
 object_shadow[slot*4+1]=(u16)((x&511)|(size<<14));
 object_shadow[slot*4+2]=(u16)tile;
}
static void present(void){
 wait_frame();
 REG32(0x040000D4)=(unsigned)pending_palette;REG32(0x040000D8)=0x05000000;
 REG32(0x040000DC)=0x84000000|128;
 REG32(0x040000D4)=(unsigned)object_shadow;REG32(0x040000D8)=0x07000000;
 REG32(0x040000DC)=0x84000000|256;
 front^=1;REG16(0x04000000)=(u16)(0x1444|(front?16:0));
}
static void clock_start(void){
 REG16(0x0400010A)=0;REG16(0x04000108)=0;
 clock_ticks=0;clock_last=0;REG16(0x0400010A)=0x83;
}
static void clock_update(void){
 unsigned now=REG16(0x04000108);
 if(!paused)clock_ticks+=(u16)(now-clock_last);
 clock_last=now;
}
static void audio_stop(void){
 REG32(0x040000C4)=0;REG16(0x04000102)=0;audio_active=0;
 REG16(0x04000082)=0x0B04;
}
static void audio_play(const unsigned char *p,unsigned length){
 audio_stop();audio_end=clock_ticks+length;
 if(!sound_enabled||!length)return;
 REG16(0x04000084)=0x80;REG16(0x04000082)=0x0B04;
 REG32(0x040000BC)=(unsigned)p;REG32(0x040000C0)=0x040000A0;
 REG32(0x040000C4)=0xB6400004;
 REG16(0x04000100)=0xFC00;REG16(0x04000102)=0x80;audio_active=1;
}
static unsigned intro_offset(unsigned frame){
 const unsigned char *p=intro_video+frame*4;
 return p[0]|((unsigned)p[1]<<8)|((unsigned)p[2]<<16)|((unsigned)p[3]<<24);
}
static int intro_decompress(const unsigned char *source,unsigned length,unsigned char *target){
 if(length<4||source[0]!=0x10)return 0;
 unsigned expected=source[1]|((unsigned)source[2]<<8)|((unsigned)source[3]<<16);
 if(expected!=ASSET_FRAME_BYTES)return 0;
 unsigned input=4,output=0;
 while(output<expected){
  if(input>=length)return 0;
  unsigned flags=source[input++];
  for(int bit=7;bit>=0&&output<expected;bit--){
   if(flags&(1u<<bit)){
    if(input+2>length)return 0;
    unsigned a=source[input++],b=source[input++];
    unsigned count=(a>>4)+3;
    unsigned distance=(((a&15)<<8)|b)+1;
    if(distance>output||output+count>expected)return 0;
    for(unsigned n=0;n<count;n++){target[output]=target[output-distance];output++;}
   }else{
    if(input>=length)return 0;
    target[output++]=source[input++];
   }
  }
 }
 return output==expected;
}
static int intro_decode_to(unsigned wanted){
 if(wanted>=INTRO_COUNT)wanted=INTRO_COUNT-1;
 if(intro_decoded==~0u||wanted<intro_decoded){
  unsigned first=intro_offset(0),last=intro_offset(1);
  if(last<=first)return 0;
  const unsigned char *block=intro_video+INTRO_INDEX_BYTES+first;
  if(!intro_decompress(block,last-first,intro_delta))return 0;
  for(unsigned i=0;i<ASSET_FRAME_BYTES;i++)intro_cache[i]=intro_delta[i];
  intro_decoded=0;
 }
 while(intro_decoded<wanted){
  unsigned next=intro_decoded+1;
  unsigned first=intro_offset(next),last=intro_offset(next+1);
  if(last<=first)return 0;
  const unsigned char *block=intro_video+INTRO_INDEX_BYTES+first;
  if(!intro_decompress(block,last-first,intro_delta))return 0;
  for(unsigned i=0;i<ASSET_FRAME_BYTES;i++)intro_cache[i]^=intro_delta[i];
  intro_decoded=next;
 }
 image(intro_cache);
 return 1;
}
static void enter(unsigned next){state=next;dirty=1;}
static void start_intro(void){
 paused=0;intro_frame=0;intro_decoded=~0u;clock_start();
 audio_play(audio_intro,AUDIO_INTRO_LEN);enter(INTRO);
}
static void start_loading(void){
 audio_stop();paused=0;intro_frame=0;loading_age=0;enter(LOADING);
}
static void arrival(void){audio_stop();paused=0;arrival_index=0;game_reset(&game);view_camera_reset(&view_camera,&game);enter(ARRIVAL);}
static void return_menu(void){audio_stop();paused=0;enter(MENU);}
static void start_level(void){
 paused=0;game_reset(&game);view_camera_reset(&view_camera,&game);game.previous=JUMP|ATTACK;
 clock_start();audio_play(audio_level,AUDIO_LEVEL_LEN);enter(LAB);
}
static void __attribute__((section(".romtext"),noinline)) start_w1l2(void){
 paused=0;game_begin_w1l2(&game);view_camera_reset(&view_camera,&game);game.previous=JUMP|ATTACK;
 clock_start();audio_play(audio_w1l2,AUDIO_W1L2_LEN);enter(LAB);
}
static void resume_level(void){
 paused=0;game.previous|=JUMP|ATTACK;
 unsigned offset=clock_ticks&~3u;
 if(game.area>=28){if(offset<AUDIO_W1L2_LEN)audio_play(audio_w1l2+offset,AUDIO_W1L2_LEN-offset);}
 else if(offset<AUDIO_LEVEL_LEN)audio_play(audio_level+offset,AUDIO_LEVEL_LEN-offset);
 enter(LAB);
}
static void footer(const char *s){rect(0,149,240,11,240);text(4,151,s,241);}
static void __attribute__((section(".romtext"),noinline)) dialog(unsigned index){
 const StoryPage *p=&story[index];blit(p->frame);
 rect(0,78,240,82,244);rect(0,78,240,1,242);
 text(10,83,p->speaker,242);text(188,83,p->time,243);
 wrapped(10,98,p->text,241);
}
static void sprite(int x,int y,int w,int h,const unsigned char *pixels,int flip){
 x+=sprite_dx;y+=sprite_dy;
 int left=x<0?-x:0,right=x+w>240?240-x:w,top=y<0?-y:0,bottom=y+h>160?160-y:h;
 if(left>=right||top>=bottom)return;
 int step=flip?-1:1;
 for(int row=top;row<bottom;row++){
  int col=left,screen=x+left;const unsigned char *source=pixels+row*w+(flip?w-1-left:left);
  if(screen&1){unsigned p=*source;source+=step;if(p)pixel(screen,y+row,p);col++;screen++;}
  volatile u16 *dst=page+(y+row)*120+screen/2;
  for(;col+1<right;col+=2){
   unsigned a=*source;source+=step;unsigned b=*source;source+=step;
   if(a&&b)*dst=(u16)(a|(b<<8));
   else if(a)*dst=(u16)((*dst&0xFF00)|a);
   else if(b)*dst=(u16)((*dst&255)|(b<<8));
   dst++;
  }
  if(col<right&&*source)pixel(x+col,y+row,*source);
 }
}
/* The sword atlas contains large transparent margins. Draw its recorded
   per-row bounds so those empty pixels cannot consume a second GBA frame. */
static void bounded_sprite(int x,int y,int w,int h,const unsigned char *pixels,const unsigned char *bounds,int flip){
 for(int row=0;row<h;row++){
  int first=bounds[row*2],count=bounds[row*2+1];
  if(count)sprite(x+(flip?w-first-count:first),y+row,count,1,pixels+row*w+first,flip);
 }
}
static void draw_clouds(unsigned phase){
 const unsigned char *bank=cloud_strip+(phase&1u)*CLOUD_BANK_BYTES;
 unsigned offset=phase&~1u;
 unsigned first=CLOUD_WIDTH-offset;if(first>240)first=240;
 for(unsigned y=0;y<CLOUD_HEIGHT;y++){
  const unsigned char *row=bank+y*CLOUD_WIDTH;
  REG32(0x040000D4)=(unsigned)(row+offset);REG32(0x040000D8)=(unsigned)(page+y*120);
  REG32(0x040000DC)=0x80000000|(first/2);
  if(first<240){
   REG32(0x040000D4)=(unsigned)row;REG32(0x040000D8)=(unsigned)(page+y*120+first/2);
   REG32(0x040000DC)=0x80000000|((240-first)/2);
  }
 }
}
static void cloud_span(int y,int x,int stop,int column,int row){
 const unsigned char *even=scroll_cloud+row*CLOUD_WIDTH;
 while(x<stop){
  if((x&3)||(stop-x<4)){
   pixel(x++,y,even[column]);if(++column==(int)CLOUD_WIDTH)column=0;continue;
  }
  int n=stop-x,available=(int)CLOUD_WIDTH-column;if(n>available)n=available;
  if(n>=4){
   unsigned shift=(unsigned)column&3;
   const unsigned char *source=scroll_cloud+shift*CLOUD_BANK_BYTES+row*CLOUD_WIDTH+column-(int)shift;
   REG32(0x040000D4)=(unsigned)source;REG32(0x040000D8)=(unsigned)(page+y*120+x/2);
   REG32(0x040000DC)=0x84000000|(unsigned)(n/4);
   int copied=n&~3;x+=copied;column+=copied;if(column==(int)CLOUD_WIDTH)column=0;
  }else{pixel(x++,y,even[column]);if(++column==(int)CLOUD_WIDTH)column=0;}
 }
}
static void draw_initial_background(void){
 const unsigned char *background=game.area?bridge_backdrop:room_backdrop;
 const unsigned char *spans=game.area?bridge_spans:room_spans;
 int shift=-game.camera_y;
 if(game.area==13)image(lever_room_background);else if(game.area==12)image(lever_entry_background);else if(game.area==11)image(island_gap_background);else if(game.area==10)image(ramp_upper_background);else if(game.area==9)image(ramp_lower_background);else if(game.area==8)image(upper_background);else if(game.area==7)image(riser_background);else if(game.area==6)image(bridge_run_background);else if(game.area==5)image(continuation_background);else if(game.area==4)image(gap_background);else if(game.area==3)image(guard_background);else if(game.area==2)image(cliff_background);else image(background);
 if(game.area<2)draw_clouds(cloud_phase(game.ticks));
 for(int row=0;row<160-shift&&game.area<2;row++){
  unsigned count=spans[0]|((unsigned)spans[1]<<8);spans+=2;
  for(unsigned run=0;run<count;run++){
   int x=spans[0];unsigned length=spans[1];spans+=2;
   const unsigned char *pixels=spans;spans+=length+(length&1);
   int y=row+shift;unsigned n=length;
   if(x&1){pixel(x++,y,*pixels++);n--;}
   if(!((unsigned)pixels&1)&&n>=2){
    REG32(0x040000D4)=(unsigned)pixels;REG32(0x040000D8)=(unsigned)(page+y*120+x/2);
    REG32(0x040000DC)=0x80000000|(n/2);
    if(n&1)pixel(x+(int)n-1,y,pixels[n-1]);
   }else{
    volatile u16 *dst=page+y*120+x/2;
    while(n>=2){*dst++=(u16)(pixels[0]|((unsigned)pixels[1]<<8));pixels+=2;n-=2;x+=2;}
    if(n)pixel(x,y,*pixels);
   }
  }
 }
}
static void __attribute__((section(".romtext"),noinline)) draw_crawl_passage_patch(const unsigned char *patch,int sx,int sy){
 /* Only declared reconstruction pixels have ink. Zero leaves observed
    terrain and the existing shared-world composition untouched. */
 int left=-view_origin[16][0]-sx;
 int top=380-view_origin[16][1]-sy;
 if(left>=240||left+CRAWL_SKY_WIDTH<=0)return;
 for(int y=0;y<CRAWL_SKY_HEIGHT;y++){
  int screen_y=top+y;if((unsigned)screen_y>=160)continue;
  unsigned offset=patch[y*2]|((unsigned)patch[y*2+1]<<8);
  const unsigned char *runs=patch+offset;
  unsigned count=*runs;runs+=2;
  for(unsigned i=0;i<count;i++){
   int x=left+*runs++;unsigned length=*runs++;
   const unsigned char *source=runs;unsigned even_bytes=(length+1)&~1u;
   runs+=even_bytes+((length+2)&~1u);
   int start=x<0?-x:0,stop=x+(int)length>240?240-x:(int)length;
   int recorded=crawl_patch_first_column(y)-(x-left);
   if(start<recorded)start=recorded;
   if(start>=stop)continue;
   x+=start;unsigned n=(unsigned)(stop-start);
   if((x^start)&1)source+=even_bytes+1;
   source+=start;
   if(x&1){pixel(x++,screen_y,*source++);n--;}
   if(n>=2){
    REG32(0x040000D4)=(unsigned)source;
    REG32(0x040000D8)=(unsigned)(page+screen_y*120+x/2);
    REG32(0x040000DC)=0x80000000|(n/2);
   }
   if(n&1)pixel(x+(int)n-1,screen_y,source[n-1]);
  }
 }
}
static void draw_world(void){
 if(!game.area&&!view_camera.x&&!view_camera.y&&!game.camera_y){draw_initial_background();return;}
 if(game.area==21){image(checkpoint_island_background);return;}
 if(game.area==22){image(tail_cave_background);return;}
 if(game.area==23){image(tail_bridge_background);return;}
 if(game.area==24){image(tail_ledge_background);return;}
 if(game.area==25){image(tail_float_background);return;}
 if(game.area==26){image(tail_sacks_background);return;}
 if(game.area==27){image(tail_portal_background);return;}
 if(game.area==28){image(w1l2_forest_background);return;}
 if(game.area==29){image(w1l2_platform_background);return;}
 if(game.area==30){image(w1l2_rope_background);return;}
 if(game.area==31){image(w1l2_swamp_background);return;}
 if(game.area==32){image(w1l2_islands_background);return;}
 if(game.area==33){image(w1l2_hut_background);return;}
 if(game.area==34){image(w1l2_pads_background);return;}
 if(game.area==35){image(w1l2_boss_background);return;}
 int sx=-view_camera.x/FP,sy=380-view_camera.y/FP;unsigned shift=(unsigned)sx&3;
 pending_palette=(const u16*)room_background;
 const unsigned char *world=game.progress.barrier_open?scroll_world_open:scroll_world;
 for(int y=0;y<160;y++){
  int row=sy+y;
  const unsigned char *source=world+shift*810000+row*1500+sx-(int)shift;
  REG32(0x040000D4)=(unsigned)source;REG32(0x040000D8)=(unsigned)(page+y*120);
  REG32(0x040000DC)=0x84000000|60;
  unsigned offset=(unsigned)row*2;
  const unsigned char *runs=scroll_world_sky+(scroll_world_sky[offset]|((unsigned)scroll_world_sky[offset+1]<<8));
  unsigned count=*runs++;
  for(unsigned i=0;i<count;i++){
   int start=runs[0]|((int)runs[1]<<8),n=runs[2]|((int)runs[3]<<8),sky_y=runs[4],sky_x=runs[5]|((int)runs[6]<<8);runs+=7;
   int a=start>sx?start:sx,b=start+n<sx+240?start+n:sx+240;
   if(a<b)cloud_span(y,a-sx,b-sx,(int)(cloud_phase(game.ticks)+(unsigned)(sky_x+a-start))%(int)CLOUD_WIDTH,sky_y);
  }
 }
 if(game.progress.barrier_open){
  draw_crawl_passage_patch(crawl_passage_sky_patch,sx,sy);
  draw_crawl_passage_patch(crawl_passage_roof_patch,sx,sy);
 }
}
static void entity_origin(unsigned area){sprite_dx=view_camera.x/FP-view_origin[area][0];sprite_dy=view_camera.y/FP-view_origin[area][1];}
static void __attribute__((noinline)) draw_level(void){
 unsigned profile_start=REG16(0x0400010C);
 draw_world();
 if(game.progress.lever_activated&&game.area<21){entity_origin(13);sprite(64,104,40,44,lever_lowered,0);}
 (*(volatile unsigned*)0x0203F0C8)=(u16)(REG16(0x0400010C)-profile_start);
 for(unsigned i=0;i<GEM_COUNT;i++){
  const Gem *gem=&level_gems[i];
  if((game.area<28)!=(gem->area<28))continue;
  entity_origin((unsigned)gem->area);
  if(!(game.collected&(1u<<gem->id)))
   sprite(gem->x,gem->y,16,16,ambient_gems+((game.ticks/8)%4)*256,0);
 }
 entity_origin(3);
 if(game.enemy_hp&&(!game.enemy_flash||(game.enemy_flash&2)))sprite(game.enemy_x/FP+9-20,88-55,41,60,guard_sprite,game.enemy_dir>0);
 entity_origin(4);
 if(game.enemy2_hp&&(!game.enemy2_flash||(game.enemy2_flash&2)))sprite(game.enemy2_x/FP+9-15,98-51,34,55,guard2_sprite,game.enemy2_dir>0);
 entity_origin(6);
 if(game.enemy3_hp&&(!game.enemy3_flash||(game.enemy3_flash&2)))sprite(game.enemy3_x/FP+9-20,104-55,41,60,guard_sprite,game.enemy3_dir>0);
 entity_origin(12);
 if(game.enemy4_hp&&(!game.enemy4_flash||(game.enemy4_flash&2)))sprite(game.enemy4_x/FP+9-15,63-51,34,55,guard2_sprite,game.enemy4_dir>0);
 entity_origin(17);
 if(game.enemy5_hp&&(!game.enemy5_flash||(game.enemy5_flash&2)))sprite(game.enemy5_x/FP+9-15,55-51,34,55,guard2_sprite,game.enemy5_dir>0);
 entity_origin(19);
 if(game.enemy6_hp&&(!game.enemy6_flash||(game.enemy6_flash&2))){
  int flip=game.enemy6_dir<0;
  sprite(aligned_sprite_x(game.enemy6_x/FP+9,48,24,flip),game_extension_floor(19,game.enemy6_x/FP+2)-58,48,64,ladder_upper_guard,flip);
 }
 if(game.area==21){
  entity_origin(21);
  if(game.enemy7_hp&&(!game.enemy7_flash||(game.enemy7_flash&2)))
   sprite(game.enemy7_x/FP+9-15,game_extension_floor(21,game.enemy7_x/FP+2)-51,34,55,guard2_sprite,game.enemy7_dir>0);
  if(!game.heart_collected)sprite(212,136,28,24,checkpoint_heart,0);
 }
 if(game.area==22){
  entity_origin(22);
  if(game.enemy9_hp&&(!game.enemy9_flash||(game.enemy9_flash&2)))
   sprite(game.enemy9_x/FP+9-15,game_extension_floor(22,game.enemy9_x/FP+2)-51,34,55,guard2_sprite,game.enemy9_dir>0);
 }
 if(game.area==27){
  entity_origin(27);
  if(game.enemy8_hp&&(!game.enemy8_flash||(game.enemy8_flash&2)))
   sprite(game.enemy8_x/FP+9-15,game_extension_floor(27,game.enemy8_x/FP+2)-51,34,55,guard2_sprite,game.enemy8_dir>0);
 }
 if(game.area==28){
  entity_origin(28);
  if(game.enemy9_hp&&(!game.enemy9_flash||(game.enemy9_flash&2)))
   sprite(game.enemy9_x/FP+9-15,game_extension_floor(28,game.enemy9_x/FP+2)-51,34,55,guard2_sprite,game.enemy9_dir>0);
 }
 if(game.area==31){
  entity_origin(31);
  if(game.enemy10_hp&&(!game.enemy10_flash||(game.enemy10_flash&2)))
   sprite(game.enemy10_x/FP,game_extension_floor(31,game.enemy10_x/FP+38)-56,76,56,w1l2_swamp_sprite,game.enemy10_dir>0);
 }
 if(game.area==33){
  entity_origin(33);
  if(game.enemy11_hp&&(!game.enemy11_flash||(game.enemy11_flash&2)))
   sprite(game.enemy11_x/FP,game_extension_floor(33,game.enemy11_x/FP+24)-64,48,64,w1l2_hut_guard,game.enemy11_dir>0);
 }
 if(game.area==35){
  entity_origin(35);
  if(game.enemy12_hp&&(!game.enemy12_flash||(game.enemy12_flash&2)))
   sprite(game.enemy12_x/FP,game_extension_floor(35,game.enemy12_x/FP+38)-56,76,56,w1l2_swamp_sprite,game.enemy12_dir>0);
 }
 entity_origin((unsigned)game.area);sprite_dy+=game.camera_y;
 unsigned air=game_air_frame(&game);
 const unsigned char *actor=room_sprites;
 int width=48,height=56,anchor=24;
 if(game.crawling){
  width=64;height=36;anchor=32;actor=crawl_cycle+game_crawl_frame(&game)*64*36;
 }else if(game.attack&&!game.climbing){
  width=80;height=64;anchor=39;actor=attack_cycle+game_attack_frame(&game)*80*64;
 }else if(air!=AIR_NONE){
  width=56;anchor=28;actor=jump_cycle+air*56*56;
 }else if(game.grounded&&game.vx)actor=walk_cycle+game_walk_frame(&game)*ROOM_SPRITE_SIZE;
 if(game.climbing==CLIMB_LADDER){
  int attacking=game.attack!=0,flip=attacking&&game.facing>0;
  width=attacking?LADDER_ATTACK_W:LADDER_SPRITE_W;
  height=attacking?LADDER_ATTACK_H:LADDER_SPRITE_H;
  anchor=attacking?LADDER_ATTACK_ANCHOR_X:LADDER_SPRITE_ANCHOR_X;
  actor=attacking?ladder_attack_cycle+game_attack_frame(&game)*LADDER_ATTACK_W*LADDER_ATTACK_H:
                  ladder_cycle+game_ladder_frame(&game)*LADDER_SPRITE_W*LADDER_SPRITE_H;
  int left=aligned_sprite_x(game.x/FP+PLAYER_W/2,width,anchor,flip),top=game.y/FP+PLAYER_H-height-game.camera_y;
  if(attacking)bounded_sprite(left,top,width,height,actor,ladder_attack_bounds+game_attack_frame(&game)*LADDER_ATTACK_H*2,flip);
  else sprite(left,top,width,height,actor,flip);
 }else if(game.climbing){
  sprite(game.x/FP+PLAYER_W/2-24,game.ledge_y-44-game.camera_y,
         48,104,ledge_cycle+game_ledge_frame(&game)*48*104,0);
 }else if(!game.hurt_timer||(game.hurt_timer&4))sprite(aligned_sprite_x(game.x/FP+PLAYER_W/2,width,anchor,game.facing<0),game.y/FP+PLAYER_H-height-game.camera_y+(game.crawling?CRAWL_FLOOR_BIAS:0),
        width,height,actor,game.facing<0);
 (*(volatile unsigned*)0x0203F0CC)=(u16)(REG16(0x0400010C)-profile_start);
 if(game.pickup_timer>0){
  ui_object(0,95,11,2,UI_GEM_TILE);
  if(game.gems<6)
   ui_object(1,129,29,1,game.gems==5?720:game.gems==4?712:game.gems==3?704:game.gems==2?UI_DIGIT2_TILE:game.gems?UI_DIGIT1_TILE:UI_DIGIT0_TILE);
  else
   big_digit(129,29,(unsigned)game.gems,241);
 }
}
static void draw_arrival(void){
 draw_level();ui_object(0,0,102,3,UI_PORTRAIT_TILE);
 const unsigned char *ink=ui_dialogs+arrival_index*(UI_DIALOG_W*UI_DIALOG_H);
 for(int y=0;y<UI_DIALOG_H;y++)for(int x=0;x<UI_DIALOG_W;x++){
  unsigned p=ink[y*UI_DIALOG_W+x];if(p)pixel(64+x,102+y,p==1?240:241);
 }
}
static void render(void){
 page=(volatile u16*)(front?0x06000000:0x0600A000);
 ui_hide();
 switch(state){
 case TITLE:blit(FRAME_TITLE);break;
 case MENU:
  blit(FRAME_MENU);
  ui_object(0,16,44+selection*24,1,UI_CURSOR_TILE);break;
 case INTRO:
  if(!intro_decode_to(intro_frame))blit(FRAME_TITLE);
  break;
 case STORY:
  dialog(story_index);footer("A NEXT B BACK START MENU");
  number(148,83,story_index+1,243);break;
 case LOADING:
  image(loading_screen);if(!loading_text_visible(loading_age))rect(0,0,240,160,0);break;
 case ARRIVAL:
  draw_arrival();break;
 case OPTIONS:
  clear();text(18,20,"OPTIONS",242);
  text(24,50,sound_enabled?"SOUND       ON":"SOUND       OFF",241);
  text(24,72,intro_enabled?"INTRO       ON":"INTRO       OFF",241);
  text(24,94,"BACK",241);ui_object(0,3,46+option_index*22,1,UI_CURSOR_TILE);
  footer("A CHANGE  B MENU");break;
 case CREDITS:
  clear();text(15,20,"RECONSTRUCTION CREDITS",242);
  wrapped(15,44,"Unofficial recreation.\nLady Sia 2: RFX Interactive\nOriginal publisher: TDK\nVideo reference: Papacube\nNative frontend: v0.6\nOriginal staff roll not shown\nin this supplied level video.",241);
  footer("A/B RETURN TO MENU");break;
 case LAB:draw_level();break;
 case GAME_OVER:
  draw_level();rect(24,43,192,86,244);text(66,53,"GAME OVER",242);
  text(40,77,"A / START: RETRY",241);text(40,96,"B: MAIN MENU",241);
  text(40,115,"RETRY RESETS THE RUN",243);break;
 case GAME_CLEAR:
  clear();text(72,20,game.area>=28?"W1L2 CLEAR":"W1L1 CLEAR",242);
  text(48,50,"GEMS",241);number(126,50,game.progress.gems,241);
  text(48,68,"GUARDS",241);number(126,68,game.progress.defeated,241);
  text(42,112,game.area>=28?"A REPLAY   B MENU":"A NEXT W1L2  B MENU",243);break;
 case PAUSE:
  draw_level();rect(35,42,170,84,244);text(52,51,"PAUSED",242);
  text(48,69,"HP",241);number(66,69,game.progress.health,241);
  text(96,69,"LIVES",241);number(132,69,game.lives,241);
  text(48,90,"A RESUME",241);text(48,107,"B MAIN MENU",241);break;
 case TUTORIAL:
  draw_level();rect(5,87,230,69,244);text(12,94,"CONTROLS",242);
  wrapped(12,108,"A: jump / pull up. B: attack.\nUP: pull up. DOWN: let go.\nSTART: pause. SELECT: menu.",241);
  text(12,143,"A / B: CONTINUE",243);break;
 }
 present();dirty=0;
 /* Snapshot the displayed pose after the page flip, rather than the next
    physics update. Native-frame tests can then check a moving sprite exactly. */
 volatile unsigned *shown=(volatile unsigned*)0x0203F100;
 shown[0]=state;shown[1]=(unsigned)(game.x+(view_camera.x/FP-view_origin[game.area][0])*FP);shown[2]=(unsigned)game.y;
 shown[3]=(unsigned)(view_origin[game.area][1]-view_camera.y/FP);shown[4]=game_air_frame(&game);
 shown[5]=(unsigned)game.facing;shown[6]=game.attack?game_attack_frame(&game):3;
 shown[7]=(unsigned)game.climbing;shown[8]=(unsigned)game.grounded;
 shown[9]=game.ticks;shown[10]=front;
 shown[11]=(unsigned)game.area;shown[12]=cloud_phase(game.ticks);
 shown[13]=(unsigned)(view_camera.x/FP-view_origin[game.area][0]);shown[14]=(unsigned)(view_camera.y/FP-view_origin[game.area][1]);
 shown[15]=(unsigned)view_camera.x;shown[16]=(unsigned)view_camera.y;
 shown[17]=game_ledge_frame(&game);shown[18]=(unsigned)game.ledge_y;shown[19]=game.lives;shown[20]=loading_age;shown[21]=(unsigned)game.crawling;shown[22]=game_crawl_frame(&game);shown[23]=intro_frame;
 shown[24]=game_ladder_frame(&game);shown[25]=(game.climbing==CLIMB_LADDER&&game.attack)?game_attack_frame(&game):3;
 shown[26]=(unsigned)game_ladder_base_feet(&game);
 shown[27]=(unsigned)game.enemy6_hp;
}
int main(void){
 REG16(0x04000204)=0x4317;REG16(0x04000000)=0x0404;
 REG16(0x04000088)=0x200;REG16(0x0400010E)=0x81;ui_init();
 settings_load(SETTINGS_SRAM,&sound_enabled,&intro_enabled);dirty=1;game_reset(&game);view_camera_reset(&view_camera,&game);
 clock_start();audio_play(audio_title,AUDIO_TITLE_LEN);
 for(;;){
  clock_update();
  if(audio_active&&clock_ticks>=audio_end)audio_stop();
  unsigned keys=(~REG16(0x04000130))&1023;
  unsigned pressed=keys&~previous_keys;previous_keys=keys;
  switch(state){
  case TITLE:if(pressed&9)enter(MENU);break;
  case MENU:
   if(pressed&2){enter(TITLE);break;}
   if(pressed&64){selection=(selection+2)%3;dirty=1;}
   if(pressed&128){selection=(selection+1)%3;dirty=1;}
   if(pressed&4){audio_stop();story_index=0;enter(STORY);}
   else if(pressed&9){
    audio_stop();
    if(selection==0){if(intro_enabled)start_intro();else start_loading();}
    if(selection==1){option_index=0;enter(OPTIONS);}
    if(selection==2)enter(CREDITS);
   }break;
  case INTRO:
   if(pressed&8){start_loading();break;}
   if(pressed&1){
    paused^=1;dirty=1;
    if(paused)audio_stop();else{
     unsigned offset=clock_ticks&~3u;
     if(offset<AUDIO_INTRO_LEN)audio_play(audio_intro+offset,AUDIO_INTRO_LEN-offset);
    }
   }
   if(clock_ticks>=INTRO_TICKS){start_loading();break;}
   {unsigned next=(clock_ticks*INTRO_FPS)>>14;
    if(next>=INTRO_COUNT)next=INTRO_COUNT-1;
    if(next!=intro_frame){intro_frame=next;dirty=1;}}
   break;
  case STORY:
   if(pressed&12){enter(MENU);break;}
   if(pressed&(2|32)){if(story_index)story_index--;else enter(MENU);dirty=1;}
   if(pressed&(1|16)){if(story_index+1<story_count)story_index++;else enter(MENU);dirty=1;}
   break;
  case LOADING:
   if(++loading_age>=LOADING_TOTAL_FRAMES)arrival();else dirty=1;break;
  case ARRIVAL:
   if(pressed&2)return_menu();
   else if(pressed&9){if(arrival_index==0){arrival_index=1;dirty=1;}else start_level();}
   break;
  case OPTIONS:
   if(pressed&2){enter(MENU);break;}
   if(pressed&64){option_index=(option_index+2)%3;dirty=1;}
   if(pressed&128){option_index=(option_index+1)%3;dirty=1;}
   if(pressed&(1|16|32)){
    if(option_index==0){sound_enabled^=1;audio_stop();}
    if(option_index==1)intro_enabled^=1;
    if(option_index<2)settings_store(SETTINGS_SRAM,sound_enabled,intro_enabled);
    if(option_index==2)enter(MENU);
    dirty=1;
   }break;
  case CREDITS:if(pressed&11)enter(MENU);break;
  case LAB:
   if(pressed&8){paused=1;audio_stop();enter(PAUSE);break;}
   if(pressed&4){return_menu();break;}
   {unsigned input=0;
    if(keys&32)input|=LEFT;
    if(keys&16)input|=RIGHT;
    if(keys&1)input|=JUMP;
    if(keys&2)input|=ATTACK;
    if(keys&64)input|=UP;
    if(keys&128)input|=DOWN;
    if(pressed&256)input|=RESET;
    unsigned old_lives=game.lives,old_area=(unsigned)game.area;
    game_step(&game,input);
    if((input&RESET)||game.lives!=old_lives||((unsigned)game.area!=old_area&&((unsigned)game.area>=21||old_area>=21)))view_camera_reset(&view_camera,&game);
    else view_camera_step(&view_camera,&game);
    dirty=1;
    if(game.game_over){paused=1;audio_stop();enter(GAME_OVER);}
    else if(game.progress.completed){paused=1;audio_stop();enter(GAME_CLEAR);}
    else if(game.sign_open){paused=1;audio_stop();enter(TUTORIAL);}
   }break;
  case GAME_OVER:
   if(pressed&9){if(game.area>=28)start_w1l2();else start_level();}
   else if(pressed&6)return_menu();
   break;
  case GAME_CLEAR:
   if(pressed&9)start_w1l2();
   else if(pressed&6)return_menu();
   break;
  case PAUSE:
   if(pressed&9)resume_level();
   else if(pressed&6)return_menu();
   break;
  case TUTORIAL:
   if(pressed&3){game.sign_open=0;resume_level();}
   else if(pressed&12){game.sign_open=0;return_menu();}
   break;
  }
  /* Test telemetry in unused EWRAM; never read as gameplay input. */
  volatile unsigned *debug=(volatile unsigned*)0x0203F000;
  debug[0]=state;debug[1]=intro_frame;debug[2]=story_index;
  debug[3]=sound_enabled;debug[4]=intro_enabled;debug[5]=paused;
  debug[6]=clock_ticks;debug[7]=audio_active;
  debug[8]=game.x;debug[9]=game.y;debug[10]=(unsigned)game.gems;
  debug[11]=(unsigned)game.climbing;debug[12]=(unsigned)game.collected;
  debug[13]=arrival_index;debug[14]=(unsigned)game.grounded;
  debug[15]=(unsigned)game.camera_y;
  debug[16]=game.ticks;
  debug[17]=(unsigned)game.area;debug[18]=(unsigned)game.falls;
  debug[19]=(unsigned)game.pickup_timer;
  debug[20]=game.progress.elapsed_frames;debug[21]=game.progress.gems;
  debug[22]=game.progress.health;debug[23]=(unsigned)game.game_over;debug[24]=(unsigned)game.hurt_timer;
  debug[25]=(unsigned)game.enemy_hp;debug[26]=game.progress.defeated;debug[27]=(unsigned)game.enemy_x;
  debug[31]=game.lives;debug[32]=game_ledge_frame(&game);debug[33]=game.ledge_ticks;debug[34]=(unsigned)game.ledge_y;
  debug[28]=game_walk_frame(&game);debug[29]=game.attack?game_attack_frame(&game):3;debug[30]=(unsigned)game.enemy2_hp;
  debug[35]=game_air_frame(&game);debug[36]=(unsigned)game.vy;debug[37]=(unsigned)game.facing;
  debug[38]=(unsigned)game.enemy3_hp;debug[39]=(unsigned)game.enemy3_x;
  debug[40]=(unsigned)game.enemy4_hp;debug[41]=(unsigned)game.enemy4_x;
  debug[42]=game.progress.lever_activated;debug[43]=game.progress.barrier_open;debug[44]=(unsigned)game.crawling;debug[45]=game_crawl_frame(&game);debug[46]=(unsigned)game_body_top(&game);
  debug[47]=(unsigned)game.enemy5_hp;debug[48]=(unsigned)game.enemy5_x;
  debug[49]=(unsigned)game.enemy7_hp;debug[50]=(unsigned)game.enemy7_x;debug[51]=(unsigned)game.heart_collected;
  debug[52]=(unsigned)game.enemy10_hp;debug[53]=(unsigned)game.enemy10_x;
  debug[54]=(unsigned)game.enemy11_hp;debug[55]=(unsigned)game.enemy11_x;
  debug[56]=(unsigned)game.enemy12_hp;debug[57]=(unsigned)game.enemy12_x;
  volatile unsigned *ldebug=(volatile unsigned*)0x0203F200;
  ldebug[0]=(unsigned)game.enemy6_hp;ldebug[1]=(unsigned)game.enemy6_x;ldebug[2]=game.ladder_ticks;
  ldebug[3]=(unsigned)game.climbing;ldebug[4]=(unsigned)game_ladder_base_feet(&game);ldebug[5]=(unsigned)game.attack;
  if(dirty)render();else wait_frame();
 }
}
