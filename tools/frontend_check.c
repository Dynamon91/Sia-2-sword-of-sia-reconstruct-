#include <mgba/core/core.h>
#include <mgba/core/blip_buf.h>
#include <mgba/core/log.h>
#include <errno.h>
#include <sys/stat.h>
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include "../src/game.h"
#include "../src/ladder.h"
#include "../src/alignment.h"
#include "../src/scenery.h"
#include "../src/crawl_sky.h"
#include "../src/view_camera.h"
#include "../src/loading.h"
#include "../assets/assets.h"
#include "../assets/ui.h"
/* Keep diagnostics, but do not bury PASS/error lines in per-DMA debug output. */
static void emulator_log(struct mLogger *logger,int category,enum mLogLevel level,const char *format,va_list args){
 (void)logger;
 if(level&(mLOG_FATAL|mLOG_ERROR|mLOG_WARN|mLOG_GAME_ERROR)){
  fprintf(stderr,"%s: ",mLogCategoryName(category));vfprintf(stderr,format,args);fputc('\n',stderr);
 }
}
static struct mLogger test_logger={.log=emulator_log,.filter=NULL};
static uint64_t energy;
static unsigned samples;
static FILE *audio_file;
static unsigned audio_frames;
static const char *sequence_dir;
static unsigned sequence_frame;
static void capture(struct mCore *c,const char *name);
static void tap(struct mCore *c,unsigned key);
static uint64_t scroll_portals;
static unsigned scroll_frames,scroll_updates,scroll_last_tick,scroll_last_area,scroll_last_lives;
static unsigned area_frames[VIEW_COUNT],area_updates[VIEW_COUNT];
static int scroll_last_x,scroll_last_y,scroll_ready,camera_last_world_x;
static unsigned camera_right_frames,camera_left_frames,camera_idle_frames;
static FILE *intro_reference;
static unsigned char intro_seen[INTRO_COUNT];
static unsigned intro_seen_count;
static void check_intro_frame(struct mCore *c,FILE *reference,unsigned frame);
static void run(struct mCore *c,unsigned count){
 for(unsigned i=0;i<count;i++){
  c->runFrame(c);
  unsigned display_state=c->busRead32(c,0x0203F100),tick=c->busRead32(c,0x0203F124),area=c->busRead32(c,0x0203F12C),lives=c->busRead32(c,0x0203F14C);
  if(intro_reference&&display_state==2){
   unsigned frame=c->busRead32(c,0x0203F15C);
   assert(frame<INTRO_COUNT);
   if(!intro_seen[frame]){
    check_intro_frame(c,intro_reference,frame);intro_seen[frame]=1;intro_seen_count++;
    if(frame==90)capture(c,"build/intro_moon_clean.ppm");
    if(frame==210)capture(c,"build/intro_chamber_clean.ppm");
    if(frame==390)capture(c,"build/intro_portrait_clean.ppm");
   }
  }
  int camera_x=(int)c->busRead32(c,0x0203F13C),camera_y=(int)c->busRead32(c,0x0203F140);
  if(display_state==7&&area>=1&&scroll_ready&&tick>=scroll_last_tick&&tick-scroll_last_tick<=1&&lives==scroll_last_lives){
   int estimated_island_join=scroll_last_area==20&&area==21;
   int recorded_scene_cut=scroll_last_area>=21&&area>=21&&scroll_last_area!=area;
   if(!estimated_island_join&&!recorded_scene_cut){
    if(abs(camera_x-scroll_last_x)>6*FP||abs(camera_y-scroll_last_y)>6*FP)
     fprintf(stderr,"Camera discontinuity: tick %u->%u area %u->%u camera (%d,%d)->(%d,%d) lives %u\n",scroll_last_tick,tick,scroll_last_area,area,scroll_last_x,scroll_last_y,camera_x,camera_y,lives);
    assert(abs(camera_x-scroll_last_x)<=6*FP&&abs(camera_y-scroll_last_y)<=6*FP);
   }
   if(!estimated_island_join&&!recorded_scene_cut&&tick==scroll_last_tick+1&&c->busRead32(c,0x0203F000)==7){
    int shown_x=(int)c->busRead32(c,0x0203F104),world_x=shown_x-(camera_x/FP)*FP;
    int movement=world_x-camera_last_world_x,center=shown_x+PLAYER_W*FP/2;
    if(movement==320&&abs(center-80*FP)<=FP)camera_right_frames++;
    if(movement==-320&&abs(center-128*FP)<=FP)camera_left_frames++;
    if(!movement&&!c->busRead32(c,0x0203F154)&&c->busRead32(c,0x0203F11C)!=CLIMB_LADDER&&center>=16*FP&&center<=224*FP){
     assert(camera_x==scroll_last_x);camera_idle_frames++;
    }
   }
   if(c->busRead32(c,0x0203F000)==7){scroll_frames++;area_frames[area]++;if(tick!=scroll_last_tick){scroll_updates++;area_updates[area]++;}}
   if(area!=scroll_last_area)scroll_portals|=(UINT64_C(1)<<area)|(UINT64_C(1)<<scroll_last_area);
  }
  camera_last_world_x=(int)c->busRead32(c,0x0203F104)-(camera_x/FP)*FP;
  scroll_ready=display_state==7&&area>=1;scroll_last_tick=tick;scroll_last_area=area;scroll_last_lives=lives;scroll_last_x=camera_x;scroll_last_y=camera_y;
  short left[2048],right[2048];
  int n=blip_read_samples(c->getAudioChannel(c,0),left,2048,0);
  int m=blip_read_samples(c->getAudioChannel(c,1),right,2048,0);
  assert(n==m);
  for(int j=0;j<n;j++){energy+=(uint64_t)abs(left[j]);samples++;}
  if(audio_file&&audio_frames<180){
   for(int j=0;j<n;j++){fwrite(&left[j],2,1,audio_file);fwrite(&right[j],2,1,audio_file);}
   audio_frames++;
  }
  if(sequence_dir){
   char path[128];snprintf(path,sizeof(path),"%s/frame_%03u.ppm",sequence_dir,sequence_frame++);capture(c,path);
  }
 }
}
static unsigned value(struct mCore *c,int offset){return c->busRead32(c,0x0203F000+offset*4);}
static unsigned shown(struct mCore *c,int offset){return c->busRead32(c,0x0203F100+offset*4);}
static unsigned ladder_value(struct mCore *c,int offset){return c->busRead32(c,0x0203F200+offset*4);}
static void state_at(struct mCore *c,unsigned expected,unsigned line){
 if(value(c,0)!=expected)fprintf(stderr,"Expected state %u, got %u at frame %u (test line %u)\n",expected,value(c,0),c->frameCounter(c),line);
 assert(value(c,0)==expected);
}
#define state(c,expected) state_at(c,expected,__LINE__)
static void await_arrival(struct mCore *c){
 if(value(c,0)==2){tap(c,8);state(c,11);}
 for(unsigned n=0;value(c,0)==11&&n<LOADING_TOTAL_FRAMES+30;n++)run(c,1);
 state(c,6);
}
static void check_loading(struct mCore *c){
 unsigned char asset[38912];FILE *f=fopen("assets/loading_screen.bin","rb");assert(f);
 assert(fread(asset,1,sizeof(asset),f)==sizeof(asset));fclose(f);
 c->setKeys(c,1);unsigned n=0;
 while(shown(c,0)!=11&&n++<8)run(c,1);
 assert(shown(c,0)==11&&shown(c,20)<=3);
 unsigned phases=0,tick=value(c,16),frames=0;
 c->setKeys(c,15);
 while(value(c,0)==11&&frames++<LOADING_TOTAL_FRAMES+10){
  unsigned age=shown(c,20),phase=age<LOADING_BLACK_BEFORE?0:loading_text_visible(age)?1:2;
  assert(value(c,16)==tick&&value(c,1)==0);
  if(!(phases&(1u<<phase))){
   unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
   for(unsigned j=0;j<38400;j++)assert(c->busRead8(c,base+j)==(phase==1?asset[512+j]:0));
   for(unsigned j=0;j<128;j++)assert(c->busRead16(c,0x07000000+j*8)&0x0200);
   if(phase==1){
    for(unsigned j=0;j<256;j++)assert(c->busRead16(c,0x05000000+j*2)==(unsigned)(asset[j*2]|asset[j*2+1]<<8));
    capture(c,"build/loading_original.ppm");
   }
   phases|=1u<<phase;
  }
  run(c,1);
 }
 assert(phases==7&&frames>=LOADING_TOTAL_FRAMES-3&&frames<=LOADING_TOTAL_FRAMES+3);
 state(c,6);assert(value(c,13)==0);c->setKeys(c,0);run(c,2);
 printf("PASS authentic loading integration: %u displayed frames; exact pixels/palette, three timed phases, hidden objects, frozen physics and held-input isolation\n",frames);
}
static void check_intro_frame(struct mCore *c,FILE *reference,unsigned frame){
 assert(frame<INTRO_COUNT);
 unsigned char expected[ASSET_FRAME_BYTES];
 long offset=(long)(INTRO_FIRST+frame)*ASSET_FRAME_BYTES;
 assert(!fseek(reference,offset,SEEK_SET));
 assert(fread(expected,1,sizeof(expected),reference)==sizeof(expected));
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 for(unsigned i=0;i<38400;i++){
  unsigned actual=c->busRead8(c,base+i);
  if(actual!=expected[512+i])fprintf(stderr,"Intro pixel mismatch: frame=%u byte=%u expected=%u actual=%u\\n",frame,i,expected[512+i],actual);
  assert(actual==expected[512+i]);
 }
 for(unsigned i=0;i<256;i++){
  unsigned expected_color=expected[i*2]|expected[i*2+1]<<8;
  unsigned actual_color=c->busRead16(c,0x05000000+i*2);
  if(actual_color!=expected_color)fprintf(stderr,"Intro palette mismatch: frame=%u color=%u expected=%u actual=%u\\n",frame,i,expected_color,actual_color);
  assert(actual_color==expected_color);
 }
}
static void check_intro(struct mCore *c){
 state(c,1);
 FILE *reference=fopen("assets/visuals.bin","rb");assert(reference);
 intro_reference=reference;intro_seen_count=0;
 for(unsigned i=0;i<INTRO_COUNT;i++)intro_seen[i]=0;
 /* Begin observing before PLAY; a normal 16-frame tap already reaches
    intro frame 1 and would miss the opening frame in this regression. */
 c->setKeys(c,1);
 for(unsigned wait=0;wait<120&&shown(c,0)!=2;wait++)run(c,1);
 assert(value(c,0)==2&&shown(c,0)==2);c->setKeys(c,0);
 unsigned first_frame=shown(c,23);
 assert(value(c,4)==1&&first_frame<INTRO_COUNT);
 check_intro_frame(c,reference,first_frame);
 assert(first_frame==0);
 /* The opening has a black background here: neither the gray banner nor
    the recording avatar may remain, even if the generated reference is bad. */
 unsigned intro_base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 for(unsigned y=0;y<60;y++)for(unsigned x=0;x<240;x++){
  unsigned index=c->busRead8(c,intro_base+y*240+x);
  assert((c->busRead16(c,0x05000000+index*2)&0x7FFF)==0);
 }
 capture(c,"build/intro_first_frame.ppm");
 run(c,180);unsigned frame=shown(c,23);assert(shown(c,0)==2&&frame>=10&&frame<=24);
 check_intro_frame(c,reference,frame);capture(c,"build/intro_v06.ppm");
 assert(c->busRead16(c,0x04000102)&0x80);
 tap(c,1);assert(value(c,5)==1);unsigned paused_frame=shown(c,23);
 run(c,120);assert(shown(c,23)==paused_frame&&value(c,1)>=paused_frame);
 check_intro_frame(c,reference,paused_frame);capture(c,"build/intro_pause.ppm");
 tap(c,1);assert(value(c,5)==0);run(c,120);
 frame=shown(c,23);assert(frame>paused_frame);
 check_intro_frame(c,reference,frame);
 unsigned frames=0;
 while(value(c,0)==2&&frames++<7000)run(c,1);
 state(c,11);assert(value(c,1)==0);
 assert(intro_seen_count==INTRO_COUNT);intro_reference=NULL;
 fclose(reference);
 puts("PASS intro graphics integration: opening background has no gray banner or avatar edge; moon, chamber and portrait captures come from the ROM");
 printf("PASS intro integration: all %u displayed frames checked pixel-exactly; audio, A pause/resume, 98-second end and loading handoff\n",intro_seen_count);
}
static void load_crawl_patch(const char *path,unsigned char *target){
 unsigned char data[65536];FILE *f=fopen(path,"rb");assert(f);
 size_t size=fread(data,1,sizeof(data),f);assert(!ferror(f)&&feof(f)&&size>=CRAWL_SKY_HEIGHT*2);fclose(f);
 for(int y=0;y<CRAWL_SKY_HEIGHT;y++){
  size_t off=data[y*2]|((unsigned)data[y*2+1]<<8);assert(off+2<=size);
  unsigned count=data[off];off+=2;
  for(unsigned i=0;i<count;i++){
   assert(off+2<=size);unsigned x=data[off++],n=data[off++];
   assert(n&&x+n<=CRAWL_SKY_WIDTH&&off+((n+1)&~1u)+((n+2)&~1u)<=size);
   for(unsigned j=0;j<n;j++)target[y*CRAWL_SKY_WIDTH+x+j]=data[off+j];
   off+=((n+1)&~1u)+((n+2)&~1u);
  }
 }
}
static unsigned check_crawl_pose(struct mCore *c){
 static unsigned char frames[64*36*2],world[810000],opened[810000],crawl_patch[CRAWL_SKY_WIDTH*CRAWL_SKY_HEIGHT];static int loaded;
 if(!loaded){
  FILE *f=fopen("assets/crawl_cycle.bin","rb");assert(f);assert(fread(frames,1,sizeof(frames),f)==sizeof(frames));fclose(f);
  f=fopen("assets/scroll_world.bin","rb");assert(f);assert(fread(world,1,sizeof(world),f)==sizeof(world));fclose(f);
  f=fopen("assets/scroll_world_open.bin","rb");assert(f);assert(fread(opened,1,sizeof(opened),f)==sizeof(opened));fclose(f);
  load_crawl_patch("assets/crawl_passage_sky_patch.bin",crawl_patch);
  load_crawl_patch("assets/crawl_passage_roof_patch.bin",crawl_patch);
  loaded=1;
 }
 assert(shown(c,0)==7&&shown(c,21)&&shown(c,8)&&(shown(c,11)==15||shown(c,11)==16));
 unsigned frame=shown(c,22);assert(frame<2);int flip=(int)shown(c,5)<0;
 int left=aligned_sprite_x((int)shown(c,1)/FP+PLAYER_W/2,64,32,flip),top=(int)shown(c,2)/FP-(int)shown(c,3)+PLAYER_H-36+CRAWL_FLOOR_BIAS;
 int cx=(int)shown(c,15)/FP,cy=(int)shown(c,16)/FP;
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 for(int y=0;y<36;y++)for(int x=0;x<64;x++){
  int sx=left+x,sy=top+y;if(sx<0||sx>=240||sy<0||sy>=160)continue;
  unsigned ink=frames[frame*64*36+y*64+(flip?63-x:x)];
  int world_x=sx-cx,world_y=380-cy+sy;
  int expected=(value(c,43)?opened:world)[world_y*1500+world_x];
  int patch_x=world_x+view_origin[16][0],patch_y=world_y-380+view_origin[16][1];
  if(value(c,43)&&(unsigned)patch_x<CRAWL_SKY_WIDTH&&(unsigned)patch_y<CRAWL_SKY_HEIGHT){
   unsigned p=crawl_patch[patch_y*CRAWL_SKY_WIDTH+patch_x];if(p&&patch_x>=crawl_patch_first_column(patch_y))expected=(int)p;
  }
  if(ink)expected=ink;
  assert(c->busRead8(c,base+sy*240+sx)==(unsigned)expected);
 }
 return 1u<<(frame+(flip?2:0));
}
static void check_world_background(struct mCore *c){
 static unsigned char world[810000],opened[810000],clouds[25600],sky[2][80][240],lever_patch[40*44],crawl_patch[CRAWL_SKY_WIDTH*CRAWL_SKY_HEIGHT],island[38912];static int loaded;
 if(!loaded){
  FILE *atlas=fopen("assets/scroll_world.bin","rb");assert(atlas);assert(fread(world,1,sizeof(world),atlas)==sizeof(world));fclose(atlas);
  atlas=fopen("assets/scroll_world_open.bin","rb");assert(atlas);assert(fread(opened,1,sizeof(opened),atlas)==sizeof(opened));fclose(atlas);
  FILE *f=fopen("assets/cloud_strip.bin","rb");assert(f);assert(fread(clouds,1,25600,f)==25600);fclose(f);
  f=fopen("assets/scroll_sky.bin","rb");assert(f);
  for(unsigned a=0;a<2;a++)for(unsigned y=0;y<80;y++){
   fseek(f,(a*80+y)*2,SEEK_SET);unsigned off=(unsigned)fgetc(f);off|=(unsigned)fgetc(f)<<8;fseek(f,(long)off,SEEK_SET);int count=fgetc(f);
   for(int i=0;i<count;i++){int x=fgetc(f),n=fgetc(f);while(n--)sky[a][y][x++]=1;}
  }fclose(f);f=fopen("assets/lever_lowered.bin","rb");assert(f);assert(fread(lever_patch,1,sizeof(lever_patch),f)==sizeof(lever_patch));fclose(f);
  f=fopen("assets/checkpoint_island_background.bin","rb");assert(f);assert(fread(island,1,sizeof(island),f)==sizeof(island));fclose(f);
  load_crawl_patch("assets/crawl_passage_sky_patch.bin",crawl_patch);load_crawl_patch("assets/crawl_passage_roof_patch.bin",crawl_patch);loaded=1;
 }
 int cx=(int)shown(c,15)/FP,cy=(int)shown(c,16)/FP,px=(int)shown(c,1)/FP,py=(int)shown(c,2)/FP-(int)shown(c,3);
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000,checked=0;
 for(int y=0;y<160;y++)for(int x=0;x<240;x++){
  if(x>px-42&&x<px+72&&y>py-65&&y<py+75)continue;
  int actor=0;
  for(unsigned i=0;i<GEM_COUNT;i++){
   int a=level_gems[i].area,gx=level_gems[i].x+cx-view_origin[a][0],gy=level_gems[i].y+cy-view_origin[a][1];
   if(x>=gx&&x<gx+16&&y>=gy&&y<gy+16)actor=1;
  }
  const int guards[5][5]={{3,140,210,88,25},{4,188,218,98,30},{6,85,145,104,38},{12,65,100,63,40},{17,38,70,55,47}};
  for(int i=0;i<5;i++)if(value(c,guards[i][4])){
   int gx=cx-view_origin[guards[i][0]][0],gy=cy-view_origin[guards[i][0]][1]+guards[i][3];
   if(x>=gx+guards[i][1]-22&&x<gx+guards[i][2]+45&&y>=gy-60&&y<gy+12)actor=1;
  }
  if(value(c,49)){
   int gx=cx-view_origin[21][0]+(int)value(c,50)/FP+9-15;
   int gy=cy-view_origin[21][1]+game_extension_floor(21,(int)value(c,50)/FP+2)-51;
   if(x>=gx&&x<gx+34&&y>=gy&&y<gy+55)actor=1;
  }
  if(!value(c,51)){
   int gx=cx-view_origin[21][0]+212,gy=cy-view_origin[21][1]+136;
   if(x>=gx&&x<gx+28&&y>=gy&&y<gy+24)actor=1;
  }
  /* The 199-second guard hides the lower right island edge; its repaired
     donor patch is approximate, so compare the rest of the captured view. */
  if(shown(c,11)==21&&x>=176&&y>=80)actor=1;
  if(ladder_value(c,0)){
   int gx=cx-view_origin[19][0],gy=cy-view_origin[19][1];
   if(x>=gx+62&&x<gx+145&&y>=gy+12&&y<gy+91)actor=1;
  }
  if(actor)continue;
  int expected=shown(c,11)==21?island[512+y*240+x]:(value(c,43)?opened:world)[(380-cy+y)*1500+x-cx];
  if(shown(c,11)!=21){
   for(unsigned a=0;a<VIEW_COUNT;a++){
    int sx=x-cx+view_origin[a][0],sy=y-cy+view_origin[a][1];
    if(sx<0||sx>=240||sy<0||sy>=160)continue;
    if(a<2&&sy<80&&sky[a][sy][sx])expected=clouds[sy*320+(shown(c,12)+(unsigned)sx)%320];
    break;
   }
   int lx=x-cx+view_origin[13][0],ly=y-cy+view_origin[13][1];
   if(value(c,42)&&lx>=64&&lx<104&&ly>=104&&ly<148){
    unsigned p=lever_patch[(ly-104)*40+lx-64];if(p)expected=(int)p;
   }
   int world_x=x-cx,world_y=380-cy+y;
   int patch_x=world_x+view_origin[16][0],patch_y=world_y-380+view_origin[16][1];
   if(value(c,43)&&(unsigned)patch_x<CRAWL_SKY_WIDTH&&(unsigned)patch_y<CRAWL_SKY_HEIGHT){
    unsigned p=crawl_patch[patch_y*CRAWL_SKY_WIDTH+patch_x];if(p&&patch_x>=crawl_patch_first_column(patch_y))expected=(int)p;
   }
  }
  unsigned actual=c->busRead8(c,base+(unsigned)y*240+(unsigned)x);
  if(actual!=(unsigned)expected)fprintf(stderr,"World pixel mismatch at %d,%d camera %d,%d: %u != %d\n",x,y,cx,cy,actual,expected);
  assert(actual==(unsigned)expected);checked++;
 }
 assert(checked>10000);
}
static void check_lowered_lever(struct mCore *c){
 unsigned char patch[40*44];FILE *f=fopen("assets/lever_lowered.bin","rb");assert(f);
 assert(fread(patch,1,sizeof(patch),f)==sizeof(patch));fclose(f);
 int dx=(int)shown(c,15)/FP-view_origin[13][0],dy=(int)shown(c,16)/FP-view_origin[13][1];
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000,checked=0;
 for(int y=0;y<44;y++)for(int x=0;x<40;x++){
  int sx=64+x+dx,sy=104+y+dy;unsigned p=patch[y*40+x];
  if(!p||sx<0||sx>=240||sy<0||sy>=160)continue;
  assert(c->busRead8(c,base+(unsigned)sy*240+(unsigned)sx)==p);checked++;
 }
 assert(checked>50);
}
static void tap(struct mCore *c,unsigned key){c->setKeys(c,key);run(c,8);c->setKeys(c,0);run(c,8);}
static void capture(struct mCore *c,const char *name){
 const void *pixels;size_t stride;c->getPixels(c,&pixels,&stride);
 FILE *f=fopen(name,"wb");assert(f);fprintf(f,"P6\n240 160\n255\n");
 for(int y=0;y<160;y++)for(int x=0;x<240;x++){
  color_t p=((const color_t*)pixels)[y*stride+x];
  unsigned char rgb[3]={p&255,(p>>8)&255,(p>>16)&255};fwrite(rgb,1,3,f);
 }fclose(f);
}
static void player(struct mCore *c,int *x,int *y){
 *x=(int)value(c,8)/256;*y=(int)value(c,9)/256;
}
static void move_to(struct mCore *c,unsigned key,int target){
 c->setKeys(c,key);
 for(int i=0;i<400;i++){
  int x=(int)value(c,8)/256;
  if((key==16&&x>=target)||(key==32&&x<=target))break;
  run(c,1);
 }
 c->setKeys(c,0);run(c,4);
}
/* Native VRAM checks cover alpha gaps as well as opaque pose pixels. */
static unsigned check_ladder_pose(struct mCore *c){
 static unsigned char climb[LADDER_POSES*40*64],attack[3*112*96],world[810000],patch[CRAWL_SKY_WIDTH*CRAWL_SKY_HEIGHT];static int loaded;
 if(!loaded){
  const char *paths[]={"assets/ladder_cycle.bin","assets/ladder_attack_cycle.bin","assets/scroll_world_open.bin"};
  unsigned char *targets[]={climb,attack,world};size_t sizes[]={sizeof(climb),sizeof(attack),sizeof(world)};
  for(unsigned i=0;i<3;i++){FILE *f=fopen(paths[i],"rb");assert(f);assert(fread(targets[i],1,sizes[i],f)==sizes[i]);fclose(f);}
  load_crawl_patch("assets/crawl_passage_sky_patch.bin",patch);load_crawl_patch("assets/crawl_passage_roof_patch.bin",patch);loaded=1;
 }
 assert(shown(c,0)==7&&shown(c,7)==CLIMB_LADDER&&value(c,43));
 unsigned phase=shown(c,25),frame=phase<3?phase:shown(c,24);int attacking=phase<3,flip=attacking&&(int)shown(c,5)>0;
 int w=attacking?112:40,h=attacking?96:64,anchor=attacking?64:20;
 assert(frame<(attacking?3:LADDER_POSES));
 int left=aligned_sprite_x((int)shown(c,1)/FP+PLAYER_W/2,w,anchor,flip);
 int top=(int)shown(c,2)/FP-(int)shown(c,3)+PLAYER_H-h;
 int cx=(int)shown(c,15)/FP,cy=(int)shown(c,16)/FP;unsigned opaque=0,transparent=0;
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
  int sx=left+x,sy=top+y;if(sx<0||sx>=240||sy<0||sy>=160)continue;
  unsigned ink=(attacking?attack:climb)[frame*w*h+y*w+(flip?w-1-x:x)];
  int wx=sx-cx,wy=380-cy+sy;assert(wx>=0&&wx<1500&&wy>=0&&wy<540);
  unsigned expected=world[wy*1500+wx];
  int px=wx+view_origin[16][0],py=wy-380+view_origin[16][1];
  if((unsigned)px<CRAWL_SKY_WIDTH&&(unsigned)py<CRAWL_SKY_HEIGHT&&px>=crawl_patch_first_column(py)&&patch[py*CRAWL_SKY_WIDTH+px])expected=patch[py*CRAWL_SKY_WIDTH+px];
  if(ink){expected=ink;opaque++;}
  else{
   if(shown(c,27)&&sx>=cx-view_origin[19][0]+62&&sx<cx-view_origin[19][0]+145&&sy>=cy-view_origin[19][1]+12&&sy<cy-view_origin[19][1]+91)continue;
   transparent++;
  }
  unsigned actual=c->busRead8(c,base+sy*240+sx);
  if(actual!=expected){fprintf(stderr,"Ladder pixel mismatch phase %u frame %u flip %d local %d,%d screen %d,%d ink %u actual %u expected %u\n",phase,frame,flip,x,y,sx,sy,ink,actual,expected);capture(c,"build/ladder_pixel_fail.ppm");}
  assert(actual==expected);
 }
 assert(opaque>200&&transparent>200);
 return 1u<<(frame+(attacking?(flip?7:4):0));
}
static void check_checkpoint_island_branch(struct mCore *c);
static void check_w1l1_tail_branch(struct mCore *c);
static void check_ladder_branch(struct mCore *c){
 void *saved=malloc(c->stateSize(c));assert(saved&&c->saveState(c,saved));
 const char *prior=sequence_dir;unsigned prior_frame=sequence_frame;
 sequence_dir="build/ladder_climb_sequence";sequence_frame=0;
 unsigned lives=value(c,31),falls=value(c,18),health=value(c,22),seen=0;
 move_to(c,16,153);assert(value(c,17)==18&&value(c,14));
 c->setKeys(c,64);
 for(unsigned i=0;i<80&&(i==0||(int)ladder_value(c,4)>68*FP);i++){
  run(c,1);if(shown(c,7)==CLIMB_LADDER)seen|=check_ladder_pose(c);
 }
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==19&&value(c,11)==CLIMB_LADDER&&ladder_value(c,0)==2);
 assert((int)ladder_value(c,4)==68*FP);capture(c,"build/ladder_climb_middle.ppm");check_world_background(c);
 int y=(int)value(c,9);unsigned pose=ladder_value(c,2);run(c,12);
 assert((int)value(c,9)==y&&ladder_value(c,2)==pose);
 tap(c,8);state(c,8);unsigned tick=value(c,16);run(c,20);
 assert(value(c,16)==tick&&ladder_value(c,2)==pose&&value(c,11)==CLIMB_LADDER);
 capture(c,"build/ladder_climb_pause.ppm");tap(c,1);state(c,7);
 for(unsigned swing=0;swing<2;swing++){
  c->setKeys(c,34);
  for(unsigned i=0;i<16;i++){
   run(c,1);if(shown(c,7)==CLIMB_LADDER)seen|=check_ladder_pose(c);
   if(shown(c,25)==1)capture(c,"build/ladder_mounted_attack.ppm");
  }
  c->setKeys(c,0);run(c,4);
  fprintf(stderr,"Mounted sword %u: hp %u defeated %u y %d expected %d state %u feet %d attack %u x %d guard %d\n",swing,ladder_value(c,0),value(c,26),(int)value(c,9),y,value(c,11),(int)ladder_value(c,4),ladder_value(c,5),(int)value(c,8),(int)ladder_value(c,1));
 }
 assert(!ladder_value(c,0)&&value(c,26)==6&&(int)value(c,9)==y);
 c->setKeys(c,18);
 for(unsigned i=0;i<16;i++){run(c,1);seen|=check_ladder_pose(c);}
 c->setKeys(c,0);run(c,4);
 c->setKeys(c,64);
 for(unsigned i=0;i<80&&value(c,11)==CLIMB_LADDER;i++){run(c,1);if(shown(c,7)==CLIMB_LADDER)seen|=check_ladder_pose(c);}
 c->setKeys(c,0);run(c,8);
 assert(value(c,17)==19&&value(c,14)&&!value(c,11)&&(int)value(c,9)==40*FP);
 check_world_background(c);capture(c,"build/ladder_upper_arrival.ppm");
 move_to(c,16,143);assert(value(c,17)==20&&value(c,14)&&!ladder_value(c,0));
 check_world_background(c);capture(c,"build/ladder_upper_exit.ppm");
 check_checkpoint_island_branch(c);
 check_w1l1_tail_branch(c);
 move_to(c,32,123);assert(value(c,17)==19&&value(c,14));
 c->setKeys(c,128);
 for(unsigned i=0;i<110&&(i==0||value(c,11)==CLIMB_LADDER);i++){
  run(c,1);if(shown(c,7)==CLIMB_LADDER)seen|=check_ladder_pose(c);
  if(shown(c,7)==CLIMB_LADDER&&shown(c,26)==84*FP)capture(c,"build/ladder_descent.ppm");
 }
 c->setKeys(c,0);run(c,8);
 assert(value(c,17)==18&&value(c,14)&&!value(c,11)&&(int)value(c,9)==72*FP);
 check_world_background(c);capture(c,"build/ladder_climb_return.ppm");
 c->setKeys(c,64);run(c,10);assert(value(c,11)==CLIMB_LADDER);
 c->setKeys(c,17);run(c,2);assert(!value(c,11)&&(int)value(c,36)<0);
 c->setKeys(c,0);for(unsigned i=0;i<120&&!value(c,14);i++)run(c,1);run(c,4);
 assert(value(c,17)==18&&value(c,14)&&value(c,31)==lives&&value(c,18)==falls&&value(c,22)==health);
 assert(value(c,10)==6&&value(c,26)==6&&!ladder_value(c,0)&&value(c,42)&&value(c,43));
 assert(seen==1023);
 FILE *f=fopen("build/ladder_climb_sequence/frame_count.txt","w");assert(f);fprintf(f,"%u\n",sequence_frame);fclose(f);
 sequence_dir=NULL;assert(c->loadState(c,saved));free(saved);scroll_ready=0;
 sequence_dir=prior;sequence_frame=prior_frame;
 puts("PASS ladder climb integration: controller-driven ascent/descent, four climb poses and three mounted sword phases in both directions pixel-checked with transparency; sixth guard, upper portals, pause, jump detach and persistent round trip without health/life loss");
}
static void check_checkpoint_island_branch(struct mCore *c){
 void *saved=malloc(c->stateSize(c));assert(saved&&c->saveState(c,saved));
 assert(value(c,17)==20&&value(c,14));
 c->setKeys(c,17);for(int i=0;i<24&&value(c,17)==20;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==21&&!value(c,14)&&(int)value(c,8)/FP==65);
 c->setKeys(c,0);run(c,65);assert(value(c,17)==21&&value(c,14));
 capture(c,"build/checkpoint_island_entry.ppm");check_world_background(c);
 /* Cross the recorded island gap with a normal jump and land beside the guard. */
 move_to(c,16,112);c->setKeys(c,17);run(c,50);c->setKeys(c,0);run(c,25);
 assert(value(c,17)==21&&(int)value(c,8)/FP>=171&&value(c,14));
 assert(value(c,49)==2&&value(c,31)>=1);
 check_world_background(c);capture(c,"build/checkpoint_island_guard.ppm");
 assert(c->loadState(c,saved));free(saved);scroll_ready=0;
 puts("PASS checkpoint island integration: upper-wall jump to the 199-second view, captured island background, input-driven gap crossing and recorded guard; provisional collision and 194-to-199 join");
}
static void check_tail_background(struct mCore *c,const char *asset,int area,const char *shot){
 unsigned char expected[240*160];FILE *f=fopen(asset,"rb");assert(f);
 assert(!fseek(f,512,SEEK_SET)&&fread(expected,1,sizeof(expected),f)==sizeof(expected));fclose(f);
 assert(value(c,17)==(unsigned)area&&shown(c,0)==7);
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 int px=(int)shown(c,1)/FP,py=(int)shown(c,2)/FP;
 int gem_x[GEM_COUNT],gem_y[GEM_COUNT];
 for(unsigned i=0;i<GEM_COUNT;i++){
  gem_x[i]=-100;gem_y[i]=-100;
  const Gem *gem=&level_gems[i];
  if(!(value(c,12)&(1u<<gem->id))){
   gem_x[i]=gem->x+view_origin[area][0]-view_origin[gem->area][0];
   gem_y[i]=gem->y+view_origin[area][1]-view_origin[gem->area][1];
  }
 }
 capture(c,shot);
 for(int y=0;y<160;y++)for(int x=0;x<240;x++){
  if(x>=px-48&&x<px+80&&y>=py-68&&y<py+72)continue;
  if(y<42&&value(c,19))continue;
  int on_gem=0;for(unsigned i=0;i<GEM_COUNT;i++)if(x>=gem_x[i]-2&&x<gem_x[i]+20&&y>=gem_y[i]-2&&y<gem_y[i]+20){on_gem=1;break;}
  if(on_gem)continue;
  if((area==22&&x>=140&&x<195&&y>=45&&y<110)||(area==27&&x>=8&&x<62&&y>=88))continue;
  unsigned char actual=c->busRead8(c,base+(unsigned)y*240+(unsigned)x);
  if(actual!=expected[y*240+x]){fprintf(stderr,"tail background pixel mismatch: area %d at %d,%d = %u expected %u player %d,%d\n",area,x,y,actual,expected[y*240+x],px,py);abort();}
 }
}
static void check_w1l2_background(struct mCore *c,const char *asset,int area,const char *shot){
 unsigned char expected[38912];FILE *f=fopen(asset,"rb");assert(f);
 assert(fread(expected,1,sizeof(expected),f)==sizeof(expected));fclose(f);
 assert(value(c,17)==(unsigned)area&&shown(c,0)==7);
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 int px=(int)shown(c,1)/FP,py=(int)shown(c,2)/FP-(int)shown(c,3);
 capture(c,shot);
 for(int y=0;y<160;y++)for(int x=0;x<240;x++){
  if(x>=px-48&&x<px+80&&y>=py-68&&y<py+76)continue;
  if(area==28&&x>=72&&x<158&&y>=80&&y<158)continue;
  if(area==31&&x>=116&&x<224&&y>=72&&y<158)continue;
  if(area==33&&x>=184&&x<240&&y>=69&&y<158)continue;
  if(area==35&&x>=42&&x<166&&y>=72&&y<158)continue;
  for(unsigned i=0;i<GEM_COUNT;i++)if(level_gems[i].area==area&&!(value(c,12)&(1u<<level_gems[i].id))&&
      x>=level_gems[i].x-2&&x<level_gems[i].x+20&&y>=level_gems[i].y-2&&y<level_gems[i].y+20)goto dynamic_pixel;
  if(value(c,19)&&y<42)continue;
  {unsigned char actual=c->busRead8(c,base+(unsigned)y*240+(unsigned)x);
   if(actual!=expected[512+y*240+x]){fprintf(stderr,"W1L2 background mismatch: area %d at %d,%d = %u expected %u\n",area,x,y,actual,expected[512+y*240+x]);abort();}}
  dynamic_pixel:;
 }
}
static void check_w1l1_tail_branch(struct mCore *c){
 void *saved=malloc(c->stateSize(c));assert(saved&&c->saveState(c,saved));
 assert(value(c,17)==20&&shown(c,0)==7);
 c->setKeys(c,17);for(int i=0;i<24&&value(c,17)==20;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==21);
 c->setKeys(c,0);run(c,65);assert(value(c,17)==21&&value(c,14));
 move_to(c,16,112);c->setKeys(c,17);run(c,1);c->setKeys(c,16);
 for(int i=0;i<100&&value(c,17)==21;i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 if(value(c,17)!=22)fprintf(stderr,"W1L1 tail did not leave island: area %u x %d y %d grounded %u lives %u falls %u\n",value(c,17),(int)value(c,8)/FP,(int)value(c,9)/FP,value(c,14),value(c,31),value(c,18));
 assert(value(c,17)==22);check_tail_background(c,"assets/tail_cave_background.bin",22,"build/w1l1_tail_cave.ppm");
 c->setKeys(c,32);for(int i=0;i<90&&value(c,17)==22;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==23);check_tail_background(c,"assets/tail_bridge_background.bin",23,"build/w1l1_tail_bridge.ppm");
 c->setKeys(c,16);for(int i=0;i<150&&value(c,17)==23;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==24);check_tail_background(c,"assets/tail_ledge_background.bin",24,"build/w1l1_tail_ledge.ppm");
 c->setKeys(c,16);for(int i=0;i<52&&value(c,17)==24;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==24);
 c->setKeys(c,64);for(int i=0;i<72&&value(c,17)==24;i++)run(c,1);c->setKeys(c,0);run(c,4);
 if(value(c,17)!=24||value(c,21)<7)fprintf(stderr,"W1L1 ladder gem: area %u x %d y %d grounded %u climbing %u gems %u collected %u\n",value(c,17),(int)value(c,8)/FP,(int)value(c,9)/FP,value(c,14),value(c,11),value(c,21),value(c,12));
 assert(value(c,17)==24&&value(c,21)>=7);
 c->setKeys(c,17);run(c,1);c->setKeys(c,16);
 for(int i=0;i<90&&value(c,17)==24;i++){run(c,1);}
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==25);check_tail_background(c,"assets/tail_float_background.bin",25,"build/w1l1_tail_float.ppm");
 c->setKeys(c,16);for(int i=0;i<16&&value(c,17)==25;i++)run(c,1);c->setKeys(c,17);run(c,1);c->setKeys(c,16);
 for(int i=0;i<90&&value(c,17)==25;i++){run(c,1);}
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==25);
 c->setKeys(c,16);for(int i=0;i<50&&value(c,17)==25;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==26);check_tail_background(c,"assets/tail_sacks_background.bin",26,"build/w1l1_tail_sacks.ppm");
 c->setKeys(c,16);for(int i=0;i<65&&value(c,17)==26;i++)run(c,1);
 c->setKeys(c,17);run(c,1);c->setKeys(c,16);for(int i=0;i<59&&value(c,17)==26;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==26);
 c->setKeys(c,17);run(c,1);c->setKeys(c,16);for(int i=0;i<90&&value(c,17)==26;i++)run(c,1);c->setKeys(c,0);run(c,4);
 if(value(c,17)!=27)fprintf(stderr,"W1L1 sacks exit: area %u x %d y %d grounded %u lives %u falls %u health %u\n",value(c,17),(int)value(c,8)/FP,(int)value(c,9)/FP,value(c,14),value(c,31),value(c,18),value(c,22));
 assert(value(c,17)==27);check_tail_background(c,"assets/tail_portal_background.bin",27,"build/w1l1_tail_portal.ppm");
 unsigned defeated_before=value(c,26);
 c->setKeys(c,33);for(int i=0;i<47&&value(c,17)==27;i++)run(c,1);c->setKeys(c,0);run(c,32);
 assert(value(c,17)==27&&value(c,14)&&(int)value(c,8)/FP==49);
 c->setKeys(c,2);run(c,5);c->setKeys(c,0);run(c,8);c->setKeys(c,2);run(c,5);c->setKeys(c,0);run(c,4);
 assert(value(c,26)==defeated_before+1);
 c->setKeys(c,81);run(c,1);c->setKeys(c,16);for(int i=0;i<130&&value(c,0)==7;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,0)==12&&value(c,17)==27&&value(c,26)==defeated_before+1);capture(c,"build/w1l1_level_clear.ppm");
 tap(c,1);assert(value(c,0)==7&&value(c,17)==28&&value(c,21)==0);
 if(value(c,3))assert(value(c,7)==1);
 tap(c,8);state(c,8);assert(value(c,7)==0);
 tap(c,8);state(c,7);if(value(c,3))assert(value(c,7)==1);
 check_w1l2_background(c,"assets/w1l2_forest_background.bin",28,"build/w1l2_forest_entry.ppm");
 move_to(c,16,55);
 for(unsigned swing=0;swing<2;swing++){
  c->setKeys(c,2);run(c,8);c->setKeys(c,0);run(c,8);
 }
 assert(value(c,26)==1&&value(c,22)==3);
 c->setKeys(c,16);for(int i=0;i<200&&value(c,17)==28;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==29&&value(c,21)>=1);
 check_w1l2_background(c,"assets/w1l2_platform_background.bin",29,"build/w1l2_platform_entry.ppm");
 move_to(c,16,113);c->setKeys(c,17);run(c,61);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==29&&value(c,14)&&(int)value(c,8)/FP>=182&&value(c,21)>=2);
 check_w1l2_background(c,"assets/w1l2_platform_background.bin",29,"build/w1l2_platform_jump.ppm");
 c->setKeys(c,16);for(int i=0;i<50&&value(c,17)==29;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==30&&value(c,14));
 check_w1l2_background(c,"assets/w1l2_rope_background.bin",30,"build/w1l2_rope_entry.ppm");
 c->setKeys(c,16);for(int i=0;i<190&&value(c,17)==30;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==31&&value(c,52)==3);check_w1l2_background(c,"assets/w1l2_swamp_background.bin",31,"build/w1l2_swamp_entry.ppm");
 move_to(c,16,130);
 for(int i=0;i<6&&value(c,52);i++){c->setKeys(c,2);run(c,8);c->setKeys(c,0);run(c,10);}
 assert(value(c,52)==0&&value(c,26)==2);
 c->setKeys(c,16);for(int i=0;i<190&&value(c,17)==31;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==32&&value(c,21)>=2);check_w1l2_background(c,"assets/w1l2_islands_background.bin",32,"build/w1l2_islands_entry.ppm");
 move_to(c,16,43);c->setKeys(c,17);run(c,48);c->setKeys(c,0);run(c,10);
 assert(value(c,17)==32&&value(c,14));
 move_to(c,16,140);c->setKeys(c,17);run(c,52);c->setKeys(c,0);run(c,12);
 assert(value(c,17)==32&&value(c,14)&&value(c,21)>=3);
 c->setKeys(c,16);for(int i=0;i<100&&value(c,17)==32;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==33&&value(c,54)==2);check_w1l2_background(c,"assets/w1l2_hut_background.bin",33,"build/w1l2_hut_entry.ppm");
 move_to(c,16,155);
 for(int i=0;i<5&&value(c,54);i++){c->setKeys(c,2);run(c,8);c->setKeys(c,0);run(c,10);}
 assert(value(c,54)==0&&value(c,26)==3);
 move_to(c,16,140);run(c,4);assert(value(c,21)>=4);
 c->setKeys(c,16);for(int i=0;i<100&&value(c,17)==33;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==34);check_w1l2_background(c,"assets/w1l2_pads_background.bin",34,"build/w1l2_pads_entry.ppm");
 move_to(c,16,58);c->setKeys(c,17);run(c,45);c->setKeys(c,0);run(c,16);
 assert(value(c,17)==34&&value(c,14));
 move_to(c,16,140);c->setKeys(c,17);run(c,50);c->setKeys(c,0);run(c,8);
 assert(value(c,17)==34&&value(c,14));
 c->setKeys(c,16);for(int i=0;i<120&&value(c,17)==34;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==35&&value(c,56)==2);check_w1l2_background(c,"assets/w1l2_boss_background.bin",35,"build/w1l2_boss_entry.ppm");
 move_to(c,16,82);
 for(int i=0;i<5&&value(c,56);i++){c->setKeys(c,2);run(c,8);c->setKeys(c,0);run(c,10);}
 assert(value(c,56)==0&&value(c,26)==4);
 c->setKeys(c,16);for(int i=0;i<120&&value(c,0)==7;i++)run(c,1);c->setKeys(c,0);run(c,4);
 assert(value(c,0)==12&&value(c,17)==35&&value(c,26)==4);capture(c,"build/w1l2_level_clear.ppm");
 puts("PASS W1L2 ROM integration: sampled route to clear, three enemy defeats, gems, island/water jumps, late backgrounds and W1L2 audio pause/resume");
 assert(c->loadState(c,saved));free(saved);scroll_ready=0;
 puts("PASS W1L1 tail integration: input-driven cave, bridge, gem platforms, hanging sacks, final guard/portal, six exact ROM backgrounds and estimated scene cuts");
}
static void catch_first_ledge(struct mCore *c){
 move_to(c,16,107);c->setKeys(c,1);run(c,4);c->setKeys(c,0);
 for(int i=0;i<200&&!value(c,11);i++)run(c,1);
 run(c,4);assert(value(c,11)==LEDGE_HANG&&(int)value(c,9)==98*FP);
}
static void ascend_first_ledge(struct mCore *c){
 catch_first_ledge(c);c->setKeys(c,64);run(c,70);c->setKeys(c,0);run(c,4);
 assert(!value(c,11)&&value(c,14)&&(int)value(c,9)==48*FP);
}
static void check_ledge_sprite(struct mCore *c,unsigned frame){
 FILE *f=fopen("assets/ledge_cycle.bin","rb");assert(f);
 assert(!fseek(f,(long)frame*48*104,SEEK_SET));
 int sx=(int)shown(c,1)/FP+PLAYER_W/2-24;
 int sy=(int)value(c,34)-44-(int)shown(c,3);
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 unsigned checked=0;
 for(int y=0;y<104;y++)for(int x=0;x<48;x++){
  int p=fgetc(f);assert(p>=0);
  if(p&&sx+x>=0&&sx+x<240&&sy+y>=0&&sy+y<160){
   unsigned actual=c->busRead8(c,base+(unsigned)(sy+y)*240+(unsigned)(sx+x));
   if(actual!=(unsigned)p){fprintf(stderr,"Ledge frame %u local %d,%d at %d,%d actual %u expected %d shown x %d cy %d offsets %d,%d state %u\n",frame,x,y,sx,sy,actual,p,(int)shown(c,1)/FP,(int)shown(c,3),(int)shown(c,13),(int)shown(c,14),shown(c,7));capture(c,"build/scroll_ledge_fail.ppm");}
   assert(actual==(unsigned)p);checked++;
  }
 }
 fclose(f);assert(checked>200);
}
static void scenery_reference(struct mCore *c,unsigned char *background){
 unsigned area=shown(c,11);assert(area<2);
 const char *name=area?"bridge":"room";char path[80];
 snprintf(path,sizeof(path),"assets/%s_backdrop.bin",name);FILE *f=fopen(path,"rb");assert(f);
 assert(!fseek(f,512,SEEK_SET));assert(fread(background,1,240*160,f)==240*160);fclose(f);
 unsigned char clouds[CLOUD_BANK_BYTES];f=fopen("assets/cloud_strip.bin","rb");assert(f);
 assert(fread(clouds,1,sizeof(clouds),f)==sizeof(clouds));fclose(f);
 unsigned phase=shown(c,12);assert(phase==cloud_phase(shown(c,9)));
 /* Independent slow compositor: direct modulo addressing of bank zero,
    unlike the ROM's pre-shifted odd bank and split DMA transfers. */
 for(unsigned y=0;y<CLOUD_HEIGHT;y++)for(unsigned x=0;x<240;x++)
  background[y*240+x]=clouds[y*CLOUD_WIDTH+(x+phase)%CLOUD_WIDTH];
 snprintf(path,sizeof(path),"assets/%s_spans.bin",name);f=fopen(path,"rb");assert(f);
 int shift=-(int)shown(c,3);
 for(int y=0;y<160;y++){
  int low=fgetc(f),high=fgetc(f);assert(low>=0&&high>=0);unsigned runs=(unsigned)(low|(high<<8));
  for(unsigned i=0;i<runs;i++){
   int x=fgetc(f),n=fgetc(f);assert(x>=0&&n>0&&x+n<=240);
   for(int j=0;j<n;j++){int p=fgetc(f);assert(p>=0);if(y+shift>=0&&y+shift<160)background[(y+shift)*240+x+j]=(unsigned char)p;}
   if(n&1)assert(fgetc(f)>=0);
  }
 }
 assert(fgetc(f)==EOF);fclose(f);
}
static void check_air_sprite(struct mCore *c,const char *path,unsigned frame,int width,int height,int anchor){
 FILE *f=fopen(path,"rb");assert(f);
 unsigned char pixels[80*64];assert(width*height<=(int)sizeof(pixels));
 assert(!fseek(f,(long)frame*width*height,SEEK_SET));
 assert(fread(pixels,1,(size_t)(width*height),f)==(size_t)(width*height));fclose(f);
 /* These input-driven jumps stay in the initial viewport, below camera scroll.
    Compare transparent pixels to the scenery too, catching trails/alpha leaks. */
 unsigned char background[240*160];scenery_reference(c,background);
 assert(shown(c,0)==7&&!shown(c,3)&&!shown(c,7));
 int flip=(int)shown(c,5)<0;
 int sx=aligned_sprite_x((int)shown(c,1)/FP+PLAYER_W/2,width,anchor,flip);
 int sy=(int)shown(c,2)/FP+PLAYER_H-height;
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 assert(!!(c->busRead16(c,0x04000000)&16)==shown(c,10));
 unsigned opaque=0;
 for(int y=0;y<height;y++)for(int x=0;x<width;x++){
  int px=sx+x,py=sy+y;
  if(px<0||px>=240||py<0||py>=160)continue;
  unsigned p=pixels[y*width+(flip?width-1-x:x)];
  unsigned expected=p?p:background[py*240+px];
  unsigned actual=c->busRead8(c,base+(unsigned)py*240+(unsigned)px);
  assert(actual==expected);
  if(p)opaque++;
 }
 assert(opaque>400);
}
static void check_air_jumps(struct mCore *c){
 sequence_dir="build/jump_sequence";sequence_frame=0;
 for(int direction=1;direction>=-1;direction-=2){
  move_to(c,direction>0?16:32,direction>0?45:40);
  run(c,12);
  c->setKeys(c,1);run(c,4);c->setKeys(c,0);
  unsigned seen=0,last=AIR_RISE;
  for(int i=0;i<160;i++){
   run(c,1);unsigned frame=shown(c,4);
   char path[96];
   if(frame<AIR_NONE){
    assert(frame>=last);last=frame;
    check_air_sprite(c,"assets/jump_cycle.bin",frame,56,56,28);
    if(!(seen&(1u<<frame))){
     snprintf(path,sizeof(path),"build/jump_%s_%u.ppm",direction>0?"right":"left",frame);capture(c,path);
     seen|=1u<<frame;
    }
   }else if(seen){assert(shown(c,8));break;}
  }
  assert(seen==7&&value(c,14)&&shown(c,8));run(c,12);
 }
 sequence_dir=NULL;
 FILE *count=fopen("build/jump_sequence/frame_count.txt","w");assert(count);fprintf(count,"%u\n",sequence_frame);fclose(count);
 /* An airborne pause freezes physics, and sword poses override all air poses. */
 tap(c,1);assert(!value(c,14));tap(c,8);state(c,8);
 unsigned tick=value(c,16),y=value(c,9),frame=value(c,35);
 run(c,30);assert(value(c,16)==tick&&value(c,9)==y&&value(c,35)==frame);
 capture(c,"build/jump_pause.ppm");tap(c,8);state(c,7);
 c->setKeys(c,2);run(c,3);c->setKeys(c,0);unsigned attacks=0,resumed=0;
 for(int i=0;i<100&&!shown(c,8);i++){
  run(c,1);unsigned attack=shown(c,6);
  if(attack<3){check_air_sprite(c,"assets/attack_cycle.bin",attack,80,64,39);attacks|=1u<<attack;}
  else if(attacks&&shown(c,4)<AIR_NONE){check_air_sprite(c,"assets/jump_cycle.bin",shown(c,4),56,56,28);resumed=1;}
 }
 assert(attacks==7&&resumed&&value(c,14));run(c,8);
 puts("PASS airborne integration: three velocity-driven poses, both facings pixel-checked including transparent scenery, landing, pause/resume and sword priority");
}
static void check_rest_background(struct mCore *c,const char *path,int gem_x,int gem_y){
 (void)path;
 unsigned char background[240*160];scenery_reference(c,background);
 int camera_y=(int)shown(c,3);gem_y-=camera_y;
 int sx=aligned_sprite_x((int)shown(c,1)/FP+PLAYER_W/2,48,SIA_ANCHOR_X,(int)shown(c,5)<0);
 int sy=(int)shown(c,2)/FP+PLAYER_H-SIA_ANCHOR_Y-camera_y;
 unsigned base=(c->busRead16(c,0x04000000)&16)?0x0600A000:0x06000000;
 for(int y=0;y<160;y++)for(int x=0;x<240;x++){
  int expected=background[y*240+x];
  if(x>=sx&&x<sx+48&&y>=sy&&y<sy+56)continue;
  if(x>=gem_x&&x<gem_x+16&&y>=gem_y&&y<gem_y+16)continue;
  assert(c->busRead8(c,base+(unsigned)y*240+(unsigned)x)==(unsigned)expected);
 }
}
static void check_cloud_animation(struct mCore *c){
 unsigned char seen[CLOUD_WIDTH]={0};unsigned total=0;int started=0;
 for(int i=0;i<650;i++){
  if(!started&&shown(c,12)==0){sequence_dir="build/scenery_sequence";sequence_frame=0;started=1;}
  run(c,1);unsigned phase=shown(c,12);
  if(!seen[phase]){check_rest_background(c,"assets/room.bin",109,62);seen[phase]=1;total++;}
  if(sequence_dir&&sequence_frame==180)sequence_dir=NULL;
 }
 assert(total==CLOUD_WIDTH&&started&&sequence_frame==180&&!sequence_dir);
 FILE *count=fopen("build/scenery_sequence/frame_count.txt","w");assert(count);fprintf(count,"%u\n",sequence_frame);fclose(count);
 capture(c,"build/scenery_clouds.ppm");
 tap(c,8);state(c,8);unsigned tick=value(c,16),phase=shown(c,12);run(c,60);
 assert(value(c,16)==tick&&shown(c,12)==phase);capture(c,"build/scenery_pause.ppm");
 tap(c,8);state(c,7);run(c,8);assert(value(c,16)>tick&&shown(c,12)!=phase);
 puts("PASS scenery integration: all 320 cloud phases including odd/even DMA and wrap match an independent compositor; foreground stays fixed; pause freezes and resumes the active clock");
}

static void check_menu_cursor_alignment(struct mCore *c){
 /* Native positions measured in the supplied menu capture (assets/ui_manifest.json).
    A former 240x148 stretch must not transform these 240x160 coordinates. */
 const unsigned rows[]={44,68,92};
 const char *pictures[]={"build/menu_v06.ppm","build/menu_options_selection.ppm","build/menu_credits_selection.ppm"};
 for(unsigned i=0;i<3;i++){
  state(c,1);
  unsigned attr0=c->busRead16(c,0x07000000),attr1=c->busRead16(c,0x07000002);
  assert((attr0&255)==rows[i]&&(attr0&0x2000));
  assert((attr1&511)==16&&(attr1>>14)==1);
  assert((c->busRead16(c,0x07000004)&1023)==UI_CURSOR_TILE);
  for(unsigned slot=1;slot<128;slot++)assert(c->busRead16(c,0x07000000+slot*8)&0x0200);
  capture(c,pictures[i]);tap(c,128);
 }
 assert((c->busRead16(c,0x07000000)&255)==44);
 tap(c,64);assert((c->busRead16(c,0x07000000)&255)==92);
 tap(c,128);assert((c->busRead16(c,0x07000000)&255)==44);
 puts("PASS menu cursor alignment: PLAY/OPTIONS/CREDITS use measured native positions (16,44/68/92), one cursor, correct tile and wrap in both directions");
}

int main(int argc,char **argv){
 setvbuf(stdout,NULL,_IOLBF,0);
 assert(!mkdir("build/ledge_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/jump_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/scenery_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/continuation_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/bridge_run_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/ramp_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/island_gap_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/lever_route_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/post_lever_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/lower_landing_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/crawl_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/ladder_approach_sequence",0777)||errno==EEXIST);
 assert(!mkdir("build/ladder_climb_sequence",0777)||errno==EEXIST);
 mLogSetDefaultLogger(&test_logger);
 assert(argc==2);struct mCore *c=mCoreFind(argv[1]);assert(c&&c->init(c));mCoreInitConfig(c,NULL);
 color_t *pixels=calloc(240*160,sizeof(color_t));assert(pixels);c->setVideoBuffer(c,pixels,240);
 blip_set_rates(c->getAudioChannel(c,0),c->frequency(c),32768);
 blip_set_rates(c->getAudioChannel(c,1),c->frequency(c),32768);
 assert(mCoreLoadFile(c,argv[1]));c->reset(c);run(c,90);state(c,0);
 FILE *tile_file=fopen("assets/ui_tiles.bin","rb");assert(tile_file);
 for(unsigned i=0;i<UI_TILE_BYTES;i++){
  int expected=fgetc(tile_file);assert(expected>=0);
  assert(c->busRead8(c,0x06014000+i)==(unsigned)expected);
 }
 assert(fgetc(tile_file)==EOF);fclose(tile_file);
 capture(c,"build/title_v06.ppm");assert(energy>10000&&samples>1000);
 /* Cancel wins over simultaneous confirm: never start a run while backing out. */
 const unsigned cancel_combos[]={3,10,6,66,130,18,34};
 for(unsigned i=0;i<sizeof(cancel_combos)/sizeof(cancel_combos[0]);i++){
  tap(c,8);state(c,1);
  assert((c->busRead16(c,0x07000000)&255)==44);
  tap(c,cancel_combos[i]);state(c,0);
 }
 tap(c,8);state(c,1);
 assert((c->busRead16(c,0x04000000)&0x1040)==0x1040);
 assert((c->busRead16(c,0x07000004)&1023)==UI_CURSOR_TILE);
 check_menu_cursor_alignment(c);
 tap(c,4);state(c,3);capture(c,"build/story_v06.ppm");
 for(int i=1;i<8;i++){tap(c,1);state(c,3);assert(value(c,2)==(unsigned)i);}
 tap(c,2);assert(value(c,2)==6);tap(c,8);state(c,1);
 tap(c,128);tap(c,1);state(c,4);tap(c,1);assert(value(c,3)==0);
 capture(c,"build/options_v06.ppm");
 tap(c,1);assert(value(c,3)==1);tap(c,128);assert(value(c,4)==1);tap(c,1);assert(value(c,4)==0);
 tap(c,2);state(c,1);tap(c,64);check_loading(c);
 capture(c,"build/arrival_v06.ppm");
 unsigned arrival_tick=value(c,16),arrival_cloud=shown(c,12);run(c,30);
 assert(value(c,16)==arrival_tick&&shown(c,12)==arrival_cloud);
 assert((c->busRead16(c,0x07000004)&1023)==UI_PORTRAIT_TILE);
 assert((c->busRead16(c,0x07000000)&255)==102);
 tap(c,1);state(c,6);assert(value(c,13)==1);
 capture(c,"build/arrival2_v06.ppm");tap(c,1);state(c,7);
 int x,y;player(c,&x,&y);assert(x==40&&y==118);
 capture(c,"build/room_idle_v06.ppm");
 check_rest_background(c,"assets/room.bin",109,62);
 audio_file=fopen("build/level_emulated_s16le.pcm","wb");assert(audio_file);audio_frames=0;
 unsigned logic_start=value(c,16);run(c,180);
 fprintf(stderr,"Level performance: %u logic updates in 180 emulated display frames\n",value(c,16)-logic_start);
 fclose(audio_file);audio_file=NULL;
 check_cloud_animation(c);
 check_air_jumps(c);
 c->setKeys(c,16);run(c,20);c->setKeys(c,1);run(c,8);c->setKeys(c,0);
 player(c,&x,&y);assert(x>40&&y<118);capture(c,"build/room_jump_v06.ppm");run(c,160);
 player(c,&x,&y);assert(y+40==game_floor(x+7));
 catch_first_ledge(c);
 check_ledge_sprite(c,0);capture(c,"build/ledge_hang.ppm");capture(c,"build/room_climb_v06.ppm");
 run(c,3);assert(value(c,19)>0);
 assert((c->busRead16(c,0x07000004)&1023)==UI_GEM_TILE);
 assert((c->busRead16(c,0x0700000c)&1023)==UI_DIGIT1_TILE);
 capture(c,"build/pickup_hud_v06.ppm");

 int held_x=(int)value(c,8),held_y=(int)value(c,9);run(c,40);
 assert((int)value(c,8)==held_x&&(int)value(c,9)==held_y&&value(c,32)==0);
 tap(c,8);state(c,8);unsigned hang_paused=value(c,16);run(c,30);assert(value(c,16)==hang_paused);
 capture(c,"build/ledge_pause.ppm");tap(c,8);state(c,7);assert(value(c,11)==LEDGE_HANG);
 c->setKeys(c,128);run(c,8);c->setKeys(c,0);run(c,140);
 assert(!value(c,11)&&value(c,14)&&(int)value(c,9)>98*FP);
 capture(c,"build/ledge_release.ppm");
 catch_first_ledge(c);
 unsigned clip_frame=0;
 for(int i=0;i<24;i++){char path[96];run(c,1);snprintf(path,sizeof(path),"build/ledge_sequence/frame_%03u.ppm",clip_frame++);capture(c,path);}
 c->setKeys(c,64);
 unsigned ledge_seen=0,last_ledge_frame=99;
 for(int i=0;i<100&&value(c,11);i++){
  run(c,1);unsigned f=shown(c,17);
  if(shown(c,7)==LEDGE_PULL&&f==last_ledge_frame&&!(ledge_seen&(1u<<f))){
   char path[64];check_ledge_sprite(c,f);snprintf(path,sizeof(path),"build/ledge_pull_%u.ppm",f);capture(c,path);ledge_seen|=1u<<f;
  }
  last_ledge_frame=f;
  char clip_path[96];snprintf(clip_path,sizeof(clip_path),"build/ledge_sequence/frame_%03u.ppm",clip_frame++);capture(c,clip_path);
 }
 assert(ledge_seen==14&&!value(c,11)&&value(c,14)&&(int)value(c,9)==48*FP);
 c->setKeys(c,0);
 for(int i=0;i<24;i++){char path[96];run(c,1);snprintf(path,sizeof(path),"build/ledge_sequence/frame_%03u.ppm",clip_frame++);capture(c,path);}
 capture(c,"build/ledge_complete.ppm");
 FILE *ledge_count=fopen("build/ledge_sequence/frame_count.txt","w");assert(ledge_count);fprintf(ledge_count,"%u\n",clip_frame);fclose(ledge_count);
 puts("PASS ledge integration: input-driven jump/catch, stable hang, pause/resume, release, all three pull-up poses pixel-checked in native framebuffer, top landing");
 run(c,200);c->setKeys(c,0);run(c,4);
 assert(value(c,19)==0&&(c->busRead16(c,0x07000000)&0x200));
 assert(value(c,10)==1&&value(c,12)==1&&value(c,11)==0);player(c,&x,&y);assert(y==48);
 capture(c,"build/room_gem_v06.ppm");
 move_to(c,16,139);c->setKeys(c,17);run(c,10);
 for(int i=0;i<100;i++){
  if(value(c,14)==1&&(int)value(c,9)==0)break;
  run(c,1);
 }
 c->setKeys(c,0);run(c,10);
 player(c,&x,&y);assert(y==0&&value(c,14)==1);assert((int)value(c,15)==-40);
 capture(c,"build/room_upper_v06.ppm");
 check_world_background(c);
 c->setKeys(c,16);
 for(int i=0;i<200&&value(c,17)==0;i++){
  int before_x=(int)value(c,8),before_y=(int)value(c,9);
  run(c,1);
  if(value(c,17)==1){
   assert((int)value(c,8)+AREA_OFFSET_X*256-before_x==320);
   assert((int)value(c,9)-AREA_OFFSET_Y*256==before_y);
  }
 }
 c->setKeys(c,0);run(c,5);assert(value(c,17)==1);state(c,7);
 capture(c,"build/bridge_entry_v06.ppm");
 check_world_background(c);
 c->setKeys(c,33);for(int i=0;i<300&&value(c,18)==0;i++)run(c,1);
 c->setKeys(c,0);run(c,5);assert(value(c,17)==1&&value(c,18)==1&&value(c,10)==1);
 capture(c,"build/bridge_respawn_v06.ppm");
 move_to(c,16,141);assert(value(c,10)==2&&value(c,12)==3);
 capture(c,"build/bridge_gem_v06.ppm");
 assert(value(c,19)>0&&(c->busRead16(c,0x0700000c)&1023)==UI_DIGIT2_TILE);
 c->setKeys(c,16);run(c,1);
 for(int i=0;i<16&&!((value(c,16)>>3)&1);i++)run(c,1);
 capture(c,"build/bridge_walk_v06.ppm");c->setKeys(c,0);run(c,4);
 c->setKeys(c,1);run(c,12);c->setKeys(c,0);run(c,2);
 capture(c,"build/bridge_jump_v06.ppm");run(c,100);
 c->setKeys(c,16);
 for(int i=0;i<180&&value(c,17)==1;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==2);
 capture(c,"build/cliff_entry.ppm");
 c->setKeys(c,16);run(c,5);c->setKeys(c,17);run(c,90);c->setKeys(c,0);run(c,60);
 assert(value(c,17)==2&&value(c,14)==1&&(int)value(c,9)==75*256);
 capture(c,"build/cliff_landing.ppm");
 unsigned old_falls=value(c,18);c->setKeys(c,32);
 for(int i=0;i<300&&value(c,18)==old_falls;i++)run(c,1);
 assert(value(c,18)==old_falls+1);c->setKeys(c,0);run(c,4);
 c->setKeys(c,32);for(int i=0;i<60&&value(c,17)==2;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==1&&value(c,10)==2);
 c->setKeys(c,32);
 for(int i=0;i<200&&value(c,17)==1;i++){
  int before_x=(int)value(c,8)+AREA_OFFSET_X*256,before_y=(int)value(c,9)-AREA_OFFSET_Y*256;
  run(c,1);
  if(value(c,17)==0){assert((int)value(c,8)-before_x==-320);assert((int)value(c,9)==before_y);}
 }
 c->setKeys(c,0);run(c,5);assert(value(c,17)==0&&value(c,10)==2);
 assert(value(c,21)==2&&value(c,20)==value(c,16));
 capture(c,"build/return_ridge_v06.ppm");
 tap(c,8);state(c,8);unsigned ticks=value(c,6);run(c,60);assert(value(c,6)==ticks);
 unsigned run_ticks=value(c,20);run(c,60);assert(value(c,20)==run_ticks);
 capture(c,"build/pause_v06.ppm");tap(c,1);state(c,7);
 tap(c,256);state(c,7);assert(value(c,10)==0);player(c,&x,&y);assert(x==40&&y==118);
 run(c,15200);state(c,7);assert(value(c,7)==0);
 move_to(c,16,166);tap(c,128);state(c,9);capture(c,"build/sign_v06.ppm");tap(c,1);state(c,7);
 tap(c,4);state(c,1);assert(value(c,7)==0);
 tap(c,64);tap(c,1);state(c,5);capture(c,"build/credits_v06.ppm");tap(c,2);state(c,1);
 tap(c,64);tap(c,1);state(c,4);assert(value(c,4)==0);
 tap(c,128);tap(c,1);assert(value(c,4)==1);
 tap(c,2);state(c,1);tap(c,64);
 check_intro(c);check_loading(c);
 tap(c,2);state(c,1);tap(c,1);state(c,2);tap(c,8);await_arrival(c);
 printf("PASS frontend restored intro: linked areas, camera, pickups, pause, intro playback and loading integration\n");
 /* Exercise settings through the actual menu before resetting the CPU. */
 tap(c,2);state(c,1);tap(c,128);tap(c,1);state(c,4);
 /* Entering OPTIONS always selects SOUND. */
 tap(c,1);assert(value(c,3)==0);
 tap(c,128);tap(c,1);assert(value(c,4)==0);
 assert(c->busRead8(c,0x0E000000)=='L');
 assert(c->busRead8(c,0x0E000004)==2);
 assert(c->busRead8(c,0x0E000005)==0);
 c->setKeys(c,0);c->reset(c);run(c,90);state(c,0);
 assert(value(c,3)==0&&value(c,4)==0&&value(c,7)==0);
 tap(c,8);tap(c,128);tap(c,1);state(c,4);
 capture(c,"build/options_saved.ppm");
 /* B+A must leave OPTIONS without changing SOUND or re-entering another screen. */
 for(unsigned i=0;i<sizeof(cancel_combos)/sizeof(cancel_combos[0]);i++){
  tap(c,cancel_combos[i]);state(c,1);assert(value(c,3)==0);
  assert(c->busRead8(c,0x0E000005)==0);
  if(i+1<sizeof(cancel_combos)/sizeof(cancel_combos[0])){tap(c,1);state(c,4);}
 }
 capture(c,"build/options_cancel.ppm");
 puts("PASS menu cancel integration: B wins over A/START/SELECT/directions in MENU and OPTIONS; selection, SOUND and SRAM remain unchanged");
 /* A damaged checksum must select documented defaults on the next boot. */
 c->busWrite8(c,0x0E000006,c->busRead8(c,0x0E000006)^1);
 c->setKeys(c,0);c->reset(c);run(c,90);state(c,0);
 assert(value(c,3)==1&&value(c,4)==1);
 puts("PASS settings integration: menu writes SOUND/INTRO v2 SRAM, soft-reset reload, corrupt-record defaults. Disk persistence is checked separately; real hardware is not tested.");
 /* Verify actual fall damage, Game Over, frozen state and retry. */
 tap(c,8);tap(c,128);tap(c,1);state(c,4);
 tap(c,2);tap(c,64);tap(c,1);await_arrival(c);
 tap(c,1);tap(c,1);state(c,7);assert(value(c,22)==3);
 ascend_first_ledge(c);
 move_to(c,16,139);c->setKeys(c,17);run(c,45);c->setKeys(c,0);run(c,40);
 c->setKeys(c,16);for(int i=0;i<160&&value(c,17)==0;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==1);
 for(unsigned death=0;death<3;death++){
  c->setKeys(c,33);for(int i=0;i<300&&value(c,18)==death;i++)run(c,1);
  c->setKeys(c,0);run(c,4);assert(value(c,18)==death+1&&value(c,31)==2-death&&value(c,22)==(death==2?0u:3u));
 }
 state(c,10);assert(value(c,23)==1&&value(c,7)==0);
 capture(c,"build/game_over.ppm");unsigned stopped=value(c,16);run(c,90);assert(value(c,16)==stopped);
 tap(c,1);state(c,7);assert(value(c,22)==3&&value(c,31)==3&&value(c,18)==0&&value(c,10)==0);
 capture(c,"build/retry_after_game_over.ppm");
 puts("PASS defeat integration: three life-consuming falls, restored HP, Game Over, frozen simulation, retry resets run");
 /* Reach the new native guard area and exercise contact and sword damage. */
 ascend_first_ledge(c);
 move_to(c,16,139);c->setKeys(c,17);run(c,45);c->setKeys(c,0);run(c,40);
 c->setKeys(c,16);for(int i=0;i<160&&value(c,17)==0;i++)run(c,1);
 for(int i=0;i<180&&value(c,17)==1;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==2);
 c->setKeys(c,16);run(c,5);c->setKeys(c,17);run(c,90);c->setKeys(c,0);run(c,60);
 c->setKeys(c,16);for(int i=0;i<160&&value(c,17)==2;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==3);
 capture(c,"build/guard_entry.ppm");
 move_to(c,16,160);for(int i=0;i<240&&value(c,22)==3;i++)run(c,1);
 assert(value(c,22)==2&&value(c,24)>0);capture(c,"build/guard_contact.ppm");
 /* Keep contact until a lethal enemy hit; respawn must preserve the run. */
 unsigned lives_before_combat=value(c,31),gems_before_combat=value(c,10);
 c->setKeys(c,0);
 for(int i=0;i<1400&&value(c,31)==lives_before_combat;i++)run(c,1);
 assert(value(c,31)==lives_before_combat-1&&value(c,22)==3&&value(c,24)>0);
 assert(value(c,17)==3&&value(c,10)==gems_before_combat&&value(c,25)==2);state(c,7);
 capture(c,"build/combat_respawn.ppm");
 puts("PASS lethal combat integration: one life consumed, HP restored, same area and gems preserved");
 move_to(c,16,120);c->setKeys(c,16);run(c,1);c->setKeys(c,0);run(c,1);
 for(int i=0;i<40&&value(c,25)>0;i++){tap(c,2);run(c,8);}
 assert(value(c,25)==0&&value(c,26)==1);state(c,7);
 capture(c,"build/guard_defeated.ppm");
 puts("PASS combat integration: guard area, contact damage, sword defeat and persistent defeat counter");
 /* Actual-ROM validation of recorded animation, new gap, pickups and UI. */
 unsigned motion_seen=0,previous_motion=3;
 c->setKeys(c,16);
 for(int i=0;i<24;i++){
  run(c,1);unsigned f=value(c,28);
  if(previous_motion==f&&!(motion_seen&(1u<<f))){char path[64];snprintf(path,sizeof(path),"build/walk_frame_%u.ppm",f);capture(c,path);}
  if(previous_motion==f)motion_seen|=1u<<f;
  previous_motion=f;
 }
 c->setKeys(c,0);run(c,4);assert(motion_seen==7);
 assert(value(c,10)==3&&(c->busRead16(c,0x0700000c)&1023)==704);
 capture(c,"build/pickup_three.ppm");
 c->setKeys(c,2);run(c,2);assert(value(c,29)==0);capture(c,"build/sword_windup.ppm");
 run(c,4);assert(value(c,29)==1);capture(c,"build/sword_active.ppm");
 run(c,5);assert(value(c,29)==2);capture(c,"build/sword_recovery.ppm");
 c->setKeys(c,0);run(c,8);
 c->setKeys(c,16);
 for(int i=0;i<180&&value(c,17)==3;i++){
  int bx=(int)value(c,8),by=(int)value(c,9);run(c,1);
  if(value(c,17)==4){assert((int)value(c,8)+158*256-bx==320);assert((int)value(c,9)-18*256==by);}
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==4);capture(c,"build/gap_entry.ppm");
 move_to(c,16,94);c->setKeys(c,17);run(c,60);c->setKeys(c,0);run(c,4);
 assert(value(c,17)==4&&value(c,14)==1&&(int)value(c,9)==58*256);
 assert(value(c,10)==4&&value(c,12)==15);
 assert((c->busRead16(c,0x0700000c)&1023)==712);capture(c,"build/gap_pickup_four.ppm");
 /* Branch from a complete emulator snapshot; exercise death through input only. */
 assert(value(c,19)>0);
 size_t pickup_state_size=c->stateSize(c);void *pickup_state=malloc(pickup_state_size);
 assert(pickup_state&&c->saveState(c,pickup_state));
 unsigned pickup_lives=value(c,31),pickup_falls=value(c,18),pickup_defeats=value(c,26);
 c->setKeys(c,32);
 for(int i=0;i<150&&value(c,18)==pickup_falls;i++){
  assert(value(c,19)>0);run(c,1);
 }
 c->setKeys(c,0);run(c,4);state(c,7);
 assert(value(c,18)==pickup_falls+1&&value(c,31)==pickup_lives-1);
 assert(value(c,19)==0&&value(c,10)==4&&value(c,21)==4&&value(c,12)==15);
 assert(value(c,26)==pickup_defeats&&value(c,22)==3);
 assert((c->busRead16(c,0x07000000)&0x0300)==0x0200);
 assert((c->busRead16(c,0x07000008)&0x0300)==0x0200);
 capture(c,"build/pickup_death_respawn.ppm");
 assert(c->loadState(c,pickup_state));free(pickup_state);c->setKeys(c,0);
 assert(value(c,19)>0&&value(c,31)==pickup_lives&&value(c,18)==pickup_falls);
 puts("PASS pickup death integration: input-only fall during active notification, hidden gem and digit OBJ on respawn, four gems and defeated enemies preserved; snapshot restored for route regression");
 for(int i=0;i<15&&value(c,30);i++){tap(c,2);run(c,8);}
 assert(value(c,30)==0&&value(c,26)==2);capture(c,"build/gap_guard_defeated.ppm");
 /* Enter the new viewport through its registered portal using only input. */
 c->setKeys(c,16);
 for(int i=0;i<120&&value(c,17)==4;i++){
  int before_x=(int)value(c,8),before_y=(int)value(c,9);run(c,1);
  if(value(c,17)==5){assert((int)value(c,8)+188*FP-before_x==320);assert((int)value(c,9)-25*FP==before_y);}
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==5&&value(c,14)&&value(c,10)==4&&value(c,26)==2);
 capture(c,"build/continuation_entry.ppm");
 check_world_background(c);
 move_to(c,16,125);assert(value(c,17)==5&&value(c,14)&&(int)value(c,9)==61*FP);
 capture(c,"build/continuation_slope.ppm");
 sequence_dir="build/continuation_sequence";sequence_frame=0;
 c->setKeys(c,17);run(c,70);c->setKeys(c,0);run(c,5);
 assert(value(c,17)==5&&value(c,14)&&(int)value(c,9)==55*FP);
 capture(c,"build/continuation_bridge.ppm");
 move_to(c,32,200);
 c->setKeys(c,33);run(c,70);c->setKeys(c,0);run(c,5);
 assert(value(c,17)==5&&value(c,14)&&(int)value(c,9)==61*FP);
 sequence_dir=NULL;
 FILE *continuation_count=fopen("build/continuation_sequence/frame_count.txt","w");assert(continuation_count);
 fprintf(continuation_count,"%u\n",sequence_frame);fclose(continuation_count);
 tap(c,8);state(c,8);unsigned continuation_ticks=value(c,16);run(c,30);assert(value(c,16)==continuation_ticks);
 capture(c,"build/continuation_pause.ppm");tap(c,1);state(c,7);
 /* Continue through two more viewports; no gameplay state is injected. */
 move_to(c,16,125);c->setKeys(c,17);run(c,70);c->setKeys(c,0);run(c,5);
 c->setKeys(c,16);
 for(int i=0;i<100&&value(c,17)==5;i++){
  int bx=(int)value(c,8),by=(int)value(c,9);run(c,1);
  if(value(c,17)==6){assert((int)value(c,8)+170*FP-bx==320);assert((int)value(c,9)-9*FP==by);}
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==6&&value(c,14)&&value(c,38)==2);
 capture(c,"build/bridge_run_entry.ppm");
 sequence_dir="build/bridge_run_sequence";sequence_frame=0;
 move_to(c,16,82);
 for(int i=0;i<8&&value(c,38);i++){tap(c,2);run(c,4);}
 assert(value(c,38)==0&&value(c,26)==3&&value(c,10)==4);
 capture(c,"build/bridge_guard_defeated.ppm");
 c->setKeys(c,16);
 for(int i=0;i<150&&value(c,17)==6;i++){
  int bx=(int)value(c,8),by=(int)value(c,9);run(c,1);
  if(value(c,17)==7){assert((int)value(c,8)+168*FP-bx==320);assert((int)value(c,9)-7*FP==by);}
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==7&&value(c,14)&&value(c,38)==0);
 capture(c,"build/riser_entry.ppm");
 check_world_background(c);
 move_to(c,16,119);c->setKeys(c,16);run(c,30);
 assert(value(c,8)==119*FP&&value(c,14)&&value(c,28)==0);capture(c,"build/riser_wall.ppm");
 c->setKeys(c,0);run(c,4);tap(c,8);state(c,8);unsigned riser_ticks=value(c,16);run(c,30);assert(value(c,16)==riser_ticks);
 tap(c,1);state(c,7);
 /* Prototype upper route: high jump, fifth pickup, camera descent, no life loss. */
 move_to(c,32,92);c->setKeys(c,0);run(c,2);
 unsigned upper_lives=value(c,31),upper_falls=value(c,18);
 c->setKeys(c,97);run(c,60);c->setKeys(c,0);run(c,8);
 assert(value(c,17)==8&&value(c,14));capture(c,"build/upper_entry.ppm");
 check_world_background(c);
 move_to(c,16,58);c->setKeys(c,17);run(c,40);c->setKeys(c,0);
 assert(value(c,10)==5);
 assert((c->busRead16(c,0x0700000C)&1023)==720);
 FILE *five_file=fopen("assets/ui_digit5_tiles.bin","rb");assert(five_file);
 for(unsigned i=0;i<256;i++)assert(c->busRead8(c,0x06010000+720*32+i)==(unsigned)fgetc(five_file));
 fclose(five_file);check_world_background(c);capture(c,"build/upper_gem5.ppm");
 for(int i=0;i<160&&(value(c,17)!=7||!value(c,14));i++)run(c,1);
 assert(value(c,17)==7&&value(c,14)&&value(c,10)==5&&value(c,31)==upper_lives&&value(c,18)==upper_falls);
 check_world_background(c);capture(c,"build/upper_return.ppm");
 puts("PASS upper wall graphics integration: native framebuffer matches the corrected world during upper jump and descent, including the formerly blank top/right corners");
 puts("PASS upper route integration: ninth viewport reached through UP+A, fifth gem and HUD, safe descending camera return; lives and defeats preserved");
 /* Revisit through real controls: no duplicate gem, guard respawn or life cost. */
 move_to(c,16,92);c->setKeys(c,0);run(c,2);
 c->setKeys(c,97);run(c,60);c->setKeys(c,0);run(c,8);
 assert(value(c,17)==8&&value(c,14));
 move_to(c,16,58);c->setKeys(c,17);run(c,40);c->setKeys(c,0);
 assert(value(c,10)==5&&value(c,21)==5);
 assert((c->busRead16(c,0x0700000C)&1023)==720);
 capture(c,"build/upper_revisit.ppm");
 for(int i=0;i<160&&(value(c,17)!=7||!value(c,14));i++)run(c,1);
 assert(value(c,17)==7&&value(c,14)&&value(c,10)==5&&value(c,21)==5);
 assert(value(c,31)==upper_lives&&value(c,18)==upper_falls&&value(c,26)==3&&value(c,38)==0);
 puts("PASS upper revisit integration: second input-only ascent and descent, five gems and HUD retained, no duplicate pickup, defeated guard retained, no life loss");
 /* Climb the two new ramp views and return using only controller input. */
 unsigned previous_frame=sequence_frame;sequence_dir=NULL;
 move_to(c,16,92);c->setKeys(c,0);run(c,2);c->setKeys(c,97);run(c,60);c->setKeys(c,0);run(c,8);
 assert(value(c,17)==8&&value(c,14));
 sequence_dir="build/ramp_sequence";sequence_frame=0;
 c->setKeys(c,32);unsigned ramp_crossed=0,ramp_captured=0;
 for(int i=0;i<180&&value(c,17)!=10;i++){
  unsigned area=value(c,17);int x=(int)value(c,8);run(c,1);
  if(value(c,17)!=area){
   assert((int)value(c,8)-x==(area==8?58:108)*FP-320);
   assert(value(c,14));ramp_crossed++;
  }
  if(shown(c,11)==9&&!ramp_captured){capture(c,"build/ramp_lower_entry.ppm");ramp_captured=1;}
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==10&&ramp_crossed==2&&ramp_captured);
 move_to(c,32,85);assert(value(c,14)&&(int)value(c,9)==60*FP);
 capture(c,"build/ramp_upper_landing.ppm");
 /* Explore the next gap with controller input; keep its film separate. */
 const char *before_gap_sequence=sequence_dir;unsigned before_gap_frame=sequence_frame;
 sequence_dir="build/island_gap_sequence";sequence_frame=0;
 c->setKeys(c,32);
 for(int i=0;i<30&&value(c,17)==10;i++){
  int x=(int)value(c,8),y=(int)value(c,9);run(c,1);
  if(value(c,17)==11){assert((int)value(c,8)-x==76*FP-320);assert((int)value(c,9)-y==44*FP);}
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==11&&value(c,14));
 capture(c,"build/island_gap_entry.ppm");
 move_to(c,32,140);c->setKeys(c,33);run(c,58);c->setKeys(c,0);run(c,6);
 assert(value(c,17)==11&&value(c,14)&&(int)value(c,8)<84*FP&&(int)value(c,9)==104*FP);
 capture(c,"build/island_gap_left_landing.ppm");
 c->setKeys(c,97);run(c,30);c->setKeys(c,0);run(c,64);
 assert(value(c,14)&&(int)value(c,9)==20*FP);capture(c,"build/island_gap_high_ledge.ppm");
 /* Branch from the high ledge, explore the lever area and restore the old regression route. */
 void *lever_before=malloc(c->stateSize(c));assert(lever_before&&c->saveState(c,lever_before));
 const char *lever_previous_sequence=sequence_dir;unsigned lever_previous_frame=sequence_frame;
 sequence_dir="build/lever_route_sequence";sequence_frame=0;
 c->setKeys(c,32);unsigned lever_crossed=0;
 for(int i=0;i<60&&value(c,17)!=13;i++){
  unsigned area=value(c,17);int x=(int)value(c,8),y=(int)value(c,9);run(c,1);
  if(value(c,17)!=area){
   assert((int)value(c,8)-x==(area==11?118:44)*FP-320);
   assert((int)value(c,9)-y==(area==11?3:86)*FP);lever_crossed++;
   if(value(c,17)==12)capture(c,"build/lever_entry.ppm");
  }
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==13&&lever_crossed==2&&value(c,14));
 capture(c,"build/lever_room.ppm");
 move_to(c,32,150);
 for(int i=0;i<240&&value(c,40);i++){c->setKeys(c,i%16==0?2:0);run(c,1);}
 c->setKeys(c,0);run(c,4);
 assert(!value(c,40)&&value(c,26)==4&&value(c,10)==6&&value(c,31)==upper_lives);
 capture(c,"build/lever_guard_defeated.ppm");
 assert(!value(c,42)&&!value(c,43));
 move_to(c,32,80);c->setKeys(c,0);run(c,2);tap(c,1);
 assert(value(c,17)==13&&value(c,42)&&value(c,43));
 capture(c,"build/lever_activated.ppm");
 /* Preserve the existing return-route timing after checking the actual switch. */
 move_to(c,16,150);c->setKeys(c,0);run(c,2);
 check_lowered_lever(c);capture(c,"build/lever_lowered.ppm");
 puts("PASS lever visual integration: observed lowered handle matches ROM framebuffer after A interaction and shared-world projection");
 void *edge_before=malloc(c->stateSize(c));assert(edge_before&&c->saveState(c,edge_before));
 const char *edge_previous_sequence=sequence_dir;unsigned edge_previous_frame=sequence_frame;
 sequence_dir="build/post_lever_sequence";sequence_frame=0;
 move_to(c,16,170);c->setKeys(c,0);run(c,2);
 c->setKeys(c,17);for(int i=0;i<80&&value(c,17)!=14;i++)run(c,1);
 assert(value(c,17)==14);c->setKeys(c,0);run(c,100);
 assert(value(c,17)==14&&value(c,14)&&(int)value(c,9)==(game_extension_floor(14,(int)value(c,8)/FP)-PLAYER_H)*FP);
 assert(value(c,31)==upper_lives&&value(c,18)==upper_falls&&value(c,42));
 check_world_background(c);capture(c,"build/post_lever_entry.ppm");
 /* Isolate the one-way lower drop; restoring this host snapshot is not a game portal. */
 void *lower_before=malloc(c->stateSize(c));assert(lower_before&&c->saveState(c,lower_before));
 const char *lower_previous_sequence=sequence_dir;unsigned lower_previous_frame=sequence_frame;
 sequence_dir="build/lower_landing_sequence";sequence_frame=0;
 move_to(c,16,90);c->setKeys(c,0);unsigned lower_crossed=0;
 for(int i=0;i<120&&(value(c,17)!=15||!value(c,14));i++){
  unsigned area=value(c,17);int ox=(int)value(c,8),oy=(int)value(c,9);run(c,1);
  if(area==14&&value(c,17)==15){
   assert((int)value(c,8)==ox+90*FP);
   assert((int)value(c,9)-oy==-105*FP+(int)value(c,36));lower_crossed++;
  }
 }
 assert(value(c,17)==15&&value(c,14)&&lower_crossed==1&&(int)value(c,9)==78*FP);
 assert(value(c,31)==upper_lives&&value(c,18)==upper_falls&&value(c,42)&&value(c,43));
 c->setKeys(c,0);run(c,24);assert(shown(c,8)&&shown(c,11)==15);
 check_world_background(c);capture(c,"build/lower_landing_entry.ppm");
 move_to(c,32,167);c->setKeys(c,32);run(c,12);
 assert((int)value(c,8)==164*FP&&value(c,14));
 c->setKeys(c,0);run(c,16);check_world_background(c);
 capture(c,"build/lower_landing_walk.ppm");
 /* Crawl branch is isolated from the existing landing/pit regression. */
 void *crawl_before=malloc(c->stateSize(c));assert(crawl_before&&c->saveState(c,crawl_before));
 const char *crawl_previous_sequence=sequence_dir;unsigned crawl_previous_frame=sequence_frame;
 sequence_dir="build/crawl_sequence";sequence_frame=0;
 c->setKeys(c,128);run(c,4);assert(value(c,44)&&value(c,14));unsigned crawl_seen=check_crawl_pose(c);
 capture(c,"build/crawl_idle.ppm");
 c->setKeys(c,160);
 for(int i=0;i<120&&(int)value(c,8)>112*FP;i++){run(c,1);crawl_seen|=check_crawl_pose(c);}
 assert((int)value(c,8)<114*FP&&value(c,17)==15&&value(c,44)&&value(c,14)&&(int)value(c,9)==78*FP);
 c->setKeys(c,32);run(c,16);assert(value(c,44)&&value(c,14));crawl_seen|=check_crawl_pose(c);
 check_world_background(c);capture(c,"build/crawl_under_roof.ppm");
 c->setKeys(c,3);run(c,8);c->setKeys(c,0);run(c,8);
 assert(value(c,44)&&value(c,14)&&!value(c,36)&&value(c,29)==3);crawl_seen|=check_crawl_pose(c);
 tap(c,8);state(c,8);unsigned crawl_tick=value(c,16),crawl_phase=value(c,45);run(c,20);
 assert(value(c,16)==crawl_tick&&value(c,45)==crawl_phase&&value(c,44));
 capture(c,"build/crawl_pause.ppm");tap(c,1);state(c,7);
 c->setKeys(c,32);unsigned crawl_portals=0;
 for(int i=0;i<300&&(value(c,17)!=16||(int)value(c,8)>55*FP);i++){
  unsigned area=value(c,17);int wx=(int)value(c,8),wy=(int)value(c,9);run(c,1);
  if(area==15&&value(c,17)==16){assert((int)value(c,8)==wx+83*FP-CRAWL_SPEED&&(int)value(c,9)==wy-63*FP);crawl_portals++;}
  if(shown(c,21))crawl_seen|=check_crawl_pose(c);
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==16&&!value(c,44)&&value(c,14)&&(int)value(c,9)==15*FP&&crawl_portals==1);
 check_world_background(c);capture(c,"build/crawl_far_exit.ppm");
 /* Continue from the controller-reached tunnel exit; isolate the branch so
    the original return/death regressions retain their established run state. */
 void *ladder_before=malloc(c->stateSize(c));assert(ladder_before&&c->saveState(c,ladder_before));
 const char *ladder_previous_sequence=sequence_dir;unsigned ladder_previous_frame=sequence_frame;
 sequence_dir="build/ladder_approach_sequence";sequence_frame=0;
 c->setKeys(c,32);unsigned ladder_portals=0;
 for(int i=0;i<150&&value(c,17)!=18;i++){
  unsigned area=value(c,17);int wx=(int)value(c,8)-view_origin[area][0]*FP;
  int wy=(int)value(c,9)-view_origin[area][1]*FP;run(c,1);
  unsigned next=value(c,17);
  assert((int)value(c,8)-view_origin[next][0]*FP==wx-320);
  assert((int)value(c,9)-view_origin[next][1]*FP==wy&&value(c,14));
  if(next!=area){
   ladder_portals++;
   if(next==17)capture(c,"build/ladder_hall_entry.ppm");
  }
 }
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==18&&ladder_portals==2&&(int)value(c,9)==72*FP&&value(c,47)==2);
 check_world_background(c);capture(c,"build/ladder_guard.ppm");
 for(int i=0;i<4&&value(c,47);i++)tap(c,2);
 assert(!value(c,47)&&value(c,26)==5&&value(c,31)==upper_lives&&value(c,10)==6);
 c->setKeys(c,32);run(c,100);c->setKeys(c,0);run(c,8);
 assert(value(c,17)==18&&(int)value(c,8)==132*FP&&value(c,14));
 check_world_background(c);capture(c,"build/ladder_foot_reached.ppm");
 check_ladder_branch(c);
 tap(c,8);state(c,8);unsigned ladder_tick=value(c,16);run(c,20);assert(value(c,16)==ladder_tick);
 capture(c,"build/ladder_approach_pause.ppm");tap(c,1);state(c,7);
 c->setKeys(c,16);
 for(int i=0;i<220&&(value(c,17)!=16||(int)value(c,8)<55*FP);i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==16&&value(c,14)&&!value(c,47)&&value(c,26)==5&&value(c,42)&&value(c,43)&&value(c,10)==6);
 capture(c,"build/ladder_approach_return.ppm");
 c->setKeys(c,32);for(int i=0;i<180&&value(c,17)!=18;i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==18&&!value(c,47)&&value(c,26)==5&&value(c,31)==upper_lives);
 check_world_background(c);capture(c,"build/ladder_approach_revisit.ppm");
 FILE *ladder_count=fopen("build/ladder_approach_sequence/frame_count.txt","w");assert(ladder_count);
 fprintf(ladder_count,"%u\n",sequence_frame);fclose(ladder_count);
 sequence_dir=NULL;assert(c->loadState(c,ladder_before));free(ladder_before);
 sequence_dir=ladder_previous_sequence;sequence_frame=ladder_previous_frame;
 puts("PASS ladder approach integration: nineteen views; controller-driven two-way portals, fifth guard defeated persistently, ground/wall, pause, return/revisit and native world-pixel checks; climb tested separately");
 c->setKeys(c,144);
 for(int i=0;i<360&&(value(c,17)!=15||(int)value(c,8)<167*FP);i++){
  run(c,1);if(shown(c,21))crawl_seen|=check_crawl_pose(c);
 }
 c->setKeys(c,16);run(c,3);
 for(int i=0;i<240&&(int)value(c,8)<167*FP;i++){
  run(c,1);if(shown(c,21))crawl_seen|=check_crawl_pose(c);
 }
 c->setKeys(c,0);run(c,4);
 assert(crawl_seen==15&&!value(c,44)&&!shown(c,21)&&value(c,14)&&(int)value(c,8)>=164*FP);
 assert(value(c,31)==upper_lives&&value(c,18)==upper_falls&&value(c,10)==6&&!value(c,40)&&value(c,42)&&value(c,43));
 capture(c,"build/crawl_exit.ppm");
 FILE *crawl_count=fopen("build/crawl_sequence/frame_count.txt","w");assert(crawl_count);fprintf(crawl_count,"%u\n",sequence_frame);fclose(crawl_count);
 sequence_dir=NULL;assert(c->loadState(c,crawl_before));free(crawl_before);
 sequence_dir=crawl_previous_sequence;sequence_frame=crawl_previous_frame;
 puts("PASS crawl integration: controller-driven low passage and return, both poses/facings pixel-checked including transparency, fixed feet, forced low stance, no jump/attack, pause and safe stand-up; run state preserved");
 puts("PASS crawl sky integration: sparse repair and untouched world pixels match the native framebuffer beneath the roof and at the far exit");
 puts("PASS crawl roof integration: recovered header foreground and remaining world pixels match native VRAM at both crawl captures");
 tap(c,8);state(c,8);unsigned lower_tick_again=value(c,16);run(c,20);assert(value(c,16)==lower_tick_again);
 capture(c,"build/lower_landing_pause.ppm");tap(c,1);state(c,7);
 c->setKeys(c,16);for(int i=0;i<180&&value(c,18)==upper_falls;i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==15&&value(c,31)==upper_lives-1&&value(c,18)==upper_falls+1);
 assert(value(c,14)&&(int)value(c,9)==78*FP&&value(c,42)&&value(c,43)&&value(c,10)==6&&!value(c,40)&&value(c,26)==4);
 capture(c,"build/lower_landing_respawn.ppm");
 FILE *lower_count=fopen("build/lower_landing_sequence/frame_count.txt","w");assert(lower_count);
 fprintf(lower_count,"%u\n",sequence_frame);fclose(lower_count);
 sequence_dir=NULL;assert(c->loadState(c,lower_before));free(lower_before);
 sequence_dir=lower_previous_sequence;sequence_frame=lower_previous_frame;
 puts("PASS lower landing integration: input-only registered drop, world-pixel checks, walk, pause, pit and local respawn; lever/gems/defeats persist; thorn mechanics remain unfinished");
 tap(c,8);state(c,8);unsigned lower_tick=value(c,16);run(c,20);assert(value(c,16)==lower_tick);
 capture(c,"build/lower_landing_pause.ppm");tap(c,1);state(c,7);
 /* Walking left during the fall must miss the lower rock instead of entering it. */
 move_to(c,16,90);c->setKeys(c,32);run(c,14);c->setKeys(c,0);
 assert(value(c,17)==14&&(int)value(c,8)<74*FP);
 for(int i=0;i<160&&value(c,18)==upper_falls;i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==14&&value(c,31)==upper_lives-1&&value(c,18)==upper_falls+1);
 assert(value(c,42)&&value(c,43)&&value(c,10)==6&&!value(c,40)&&value(c,26)==4);
 capture(c,"build/post_lever_respawn.ppm");
 puts("PASS lower drop safety integration: controller-driven leftward miss remains outside lower rock, loses one life and respawns on the upper edge");
 c->setKeys(c,32);for(int i=0;i<80&&value(c,17)!=13;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==13&&value(c,14)&&value(c,42));
 capture(c,"build/post_lever_return.ppm");
 FILE *edge_count=fopen("build/post_lever_sequence/frame_count.txt","w");assert(edge_count);
 fprintf(edge_count,"%u\n",sequence_frame);fclose(edge_count);
 sequence_dir=NULL;assert(c->loadState(c,edge_before));free(edge_before);
 sequence_dir=edge_previous_sequence;sequence_frame=edge_previous_frame;
 puts("PASS post-lever edge integration: fifteenth partial view reached by jumping, world-pixel check, pause, input-only pit respawn, return and persistent switch/gems/defeats");
 tap(c,8);state(c,8);unsigned lever_tick=value(c,16);run(c,30);assert(value(c,16)==lever_tick);
 capture(c,"build/lever_pause.ppm");tap(c,1);state(c,7);
 c->setKeys(c,16);
 for(int i=0;i<100&&value(c,17)!=11;i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==11&&value(c,14)&&!value(c,40)&&value(c,26)==4&&value(c,10)==6);
 assert(value(c,31)==upper_lives&&value(c,18)==upper_falls);capture(c,"build/lever_return.ppm");
 c->setKeys(c,32);for(int i=0;i<80&&value(c,17)!=13;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==13&&!value(c,40)&&value(c,26)==4);
 assert(value(c,42)&&value(c,43));capture(c,"build/lever_revisit.ppm");
 FILE *lever_count=fopen("build/lever_route_sequence/frame_count.txt","w");assert(lever_count);
 fprintf(lever_count,"%u\n",sequence_frame);fclose(lever_count);
 sequence_dir=NULL;
 assert(c->loadState(c,lever_before));free(lever_before);
 sequence_dir=lever_previous_sequence;sequence_frame=lever_previous_frame;
 puts("PASS lever route integration: two new registered views, input-only fourth guard combat, persistent defeat and gems across return/revisit, pause and no life loss; isolated branch restored before existing regression");
 move_to(c,16,65);c->setKeys(c,0);run(c,100);
 assert(value(c,14)&&(int)value(c,9)==104*FP);
 /* The recorded 175 s collectible hangs on this scripted jump path and is
    gathered mid-air, exactly as in the reference exposure. */
 c->setKeys(c,17);
 for(int i=0;i<120&&value(c,17)==11;i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==10&&value(c,14)&&value(c,31)==upper_lives&&value(c,18)==upper_falls);
 assert(value(c,10)==6&&value(c,26)==3);capture(c,"build/island_gap_return.ppm");
 FILE *gap_count=fopen("build/island_gap_sequence/frame_count.txt","w");assert(gap_count);
 fprintf(gap_count,"%u\n",sequence_frame);fclose(gap_count);
 sequence_dir=before_gap_sequence;sequence_frame=before_gap_frame;
 puts("PASS island gap integration: twelfth view, registered portal, gap jumps both ways, high ledge and return using controller input; six gems including the recorded gap collectible, three defeats and lives preserved");
 tap(c,8);state(c,8);unsigned ramp_tick=value(c,16);run(c,30);assert(value(c,16)==ramp_tick);
 capture(c,"build/ramp_pause.ppm");tap(c,1);state(c,7);
 /* Isolated fall branch restores a complete emulator state before the return. */
 void *ramp_state=malloc(c->stateSize(c));assert(ramp_state&&c->saveState(c,ramp_state));
 const char *ramp_sequence=sequence_dir;sequence_dir=NULL;
 c->setKeys(c,32);for(int i=0;i<220&&value(c,18)==upper_falls;i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 assert(value(c,17)==11&&value(c,18)==upper_falls+1&&value(c,31)==upper_lives-1);
 assert(value(c,10)==6&&value(c,26)==3&&value(c,22)==3&&value(c,14));
 capture(c,"build/ramp_upper_respawn.ppm");
 assert(c->loadState(c,ramp_state));free(ramp_state);sequence_dir=ramp_sequence;
 c->setKeys(c,16);
 for(int i=0;i<200&&value(c,17)!=8;i++){
  unsigned area=value(c,17);int x=(int)value(c,8);run(c,1);
  if(value(c,17)!=area)assert((int)value(c,8)-x==320-(area==10?108:58)*FP);
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==8&&value(c,14));capture(c,"build/ramp_return.ppm");
 move_to(c,16,58);c->setKeys(c,17);run(c,40);c->setKeys(c,0);
 for(int i=0;i<160&&(value(c,17)!=7||!value(c,14));i++)run(c,1);
 assert(value(c,17)==7&&value(c,14)&&value(c,31)==upper_lives&&value(c,18)==upper_falls&&value(c,10)==6&&value(c,26)==3);
 sequence_dir=NULL;FILE *ramp_count=fopen("build/ramp_sequence/frame_count.txt","w");assert(ramp_count);
 fprintf(ramp_count,"%u\n",sequence_frame);fclose(ramp_count);
 sequence_dir=NULL;sequence_frame=previous_frame;
 puts("PASS ramp route integration: eleven connected views, two measured portals each way, upper island landing, pause, input-only pit respawn and persistent six gems/three defeats; return to lower route without life loss");
 c->setKeys(c,32);
 for(int i=0;i<100&&value(c,17)==7;i++){
  int bx=(int)value(c,8),by=(int)value(c,9);run(c,1);
  if(value(c,17)==6){assert((int)value(c,8)-168*FP-bx==-320);assert(abs((int)value(c,9)+7*FP-by)<=FP);
   assert((int)value(c,9)==(game_extension_floor(7,(int)value(c,8)/FP-168)-PLAYER_H-7)*FP);}
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==6&&value(c,38)==0&&value(c,26)==3);
 capture(c,"build/bridge_run_return.ppm");
 c->setKeys(c,32);
 for(int i=0;i<160&&value(c,17)==6;i++){
  int bx=(int)value(c,8),by=(int)value(c,9);run(c,1);
  if(value(c,17)==5){assert((int)value(c,8)-170*FP-bx==-320);assert((int)value(c,9)+9*FP==by);}
 }
 c->setKeys(c,0);run(c,4);assert(value(c,17)==5&&value(c,26)==3&&value(c,10)==6);
 sequence_dir=NULL;
 FILE *bridge_count=fopen("build/bridge_run_sequence/frame_count.txt","w");assert(bridge_count);
 fprintf(bridge_count,"%u\n",sequence_frame);fclose(bridge_count);
 move_to(c,32,200);c->setKeys(c,33);run(c,70);c->setKeys(c,0);run(c,5);
 assert(value(c,17)==5&&value(c,14)&&(int)value(c,9)==61*FP);
 puts("PASS bridge run integration: nine linked viewports, third guard defeated through input, two registered portals in both directions, native riser pixels, solid wall and pause; gems and defeats persist");

 c->setKeys(c,32);for(int i=0;i<100&&value(c,17)==5;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==4&&value(c,10)==6&&value(c,26)==3);
 puts("PASS continuation integration: input-driven sixth viewport, registered portal, slope, native background pixels, bridge jump both directions, pause and persistent round trip");
 unsigned falls_before=value(c,18),lives_before=value(c,31);
 c->setKeys(c,32);for(int i=0;i<240&&value(c,18)==falls_before;i++)run(c,1);
 c->setKeys(c,0);run(c,4);
 assert(value(c,18)==falls_before+1&&value(c,31)==lives_before-1&&value(c,22)==3&&value(c,10)==6&&value(c,17)==4);
 capture(c,"build/gap_respawn.ppm");
 c->setKeys(c,32);for(int i=0;i<100&&value(c,17)==4;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==3&&value(c,10)==6&&value(c,26)==3);
 puts("PASS motion/gap integration: three recorded walk frames, three attack phases, registered fifth viewport, gap jump and fall, six persistent gems, OBJ digits 3/4/5, second guard defeat, return persistence");
 /* Check wall animation in the compiled ROM, after a fresh run. */
 tap(c,256); /* R is the development run reset. */
 c->setKeys(c,32);run(c,160);c->setKeys(c,0);run(c,4);
 assert(value(c,8)==0&&value(c,28)==0);
 c->setKeys(c,32);run(c,90);assert(value(c,8)==0&&value(c,28)==0);
 c->setKeys(c,0);run(c,4);capture(c,"build/wall_idle.ppm");
 puts("PASS wall animation: native ROM stops running at blocked left boundary");
 fprintf(stderr,"Beginning final collision route at frame %u\n",c->frameCounter(c));
 /* Deliberately miss the third-area jump using normal controller inputs. */
 ascend_first_ledge(c);
 move_to(c,16,139);c->setKeys(c,17);run(c,45);c->setKeys(c,0);run(c,40);
 c->setKeys(c,16);for(int i=0;i<160&&value(c,17)==0;i++)run(c,1);
 for(int i=0;i<180&&value(c,17)==1;i++)run(c,1);
 c->setKeys(c,0);run(c,4);assert(value(c,17)==2);
 unsigned collision_gems=value(c,10),collision_falls=value(c,18),collision_lives=value(c,31);
 int touched_wall=0;c->setKeys(c,16);
 for(int i=0;i<250&&value(c,18)==collision_falls;i++){
  run(c,1);int px=(int)value(c,8),py=(int)value(c,9);
  if(px==82*FP&&py>75*FP&&py<155*FP){
   if(!touched_wall)capture(c,"build/cliff_side_collision.ppm");
   touched_wall=1;assert(!value(c,14));
  }
  if(py>75*FP&&py<160*FP)assert(px<=82*FP);
 }
 c->setKeys(c,0);run(c,4);
 assert(touched_wall&&value(c,18)==collision_falls+1&&value(c,31)==collision_lives-1);
 assert(value(c,17)==2&&value(c,10)==collision_gems);capture(c,"build/cliff_collision_respawn.ppm");
 fprintf(stderr,"Completed final collision route at frame %u\n",c->frameCounter(c));
 puts("PASS cliff collision integration: missed jump hits solid side, falls, loses one life and preserves gems on respawn");
 /* Reset while A/B are held must not synthesize actions on the new run. */
 c->setKeys(c,259);run(c,20);state(c,7);
 assert(value(c,8)==40*FP&&value(c,9)==118*FP&&value(c,14)&&value(c,29)==3&&value(c,31)==3);
 capture(c,"build/reset_held_actions.ppm");
 c->setKeys(c,0);run(c,4);c->setKeys(c,1);run(c,2);
 assert(!value(c,14)&&(int)value(c,36)<0);c->setKeys(c,0);run(c,70);
 c->setKeys(c,2);run(c,2);assert(value(c,29)==0);
 c->setKeys(c,0);run(c,20);
 puts("PASS reset input integration: held A/B across R reset remain idle; release and fresh press restore jump and attack");
 assert((scroll_portals&0x1FF80u)==0x1FF80u);
 fprintf(stderr,"Scrolling performance: %u displayed updates in %u active scrolling frames\n",scroll_updates,scroll_frames);
 for(unsigned a=1;a<VIEW_COUNT;a++){
  assert(area_frames[a]>0);
  fprintf(stderr,"Area %u performance: %u updates in %u active frames\n",a,area_updates[a],area_frames[a]);
  assert(area_updates[a]*100u>=area_frames[a]*90u);
 }
 assert(scroll_updates*100u>=scroll_frames*90u);
 assert(camera_right_frames>30&&camera_left_frames>30&&camera_idle_frames>30);
 fprintf(stderr,"Directional framing: %u right-anchor, %u left-anchor, %u idle frames\n",camera_right_frames,camera_left_frames,camera_idle_frames);
 puts("PASS directional camera integration: native right/left framing, idle horizontal hold and bounded continuous following");
 puts("PASS continuous camera integration: bounded six-pixel camera steps across areas 1-14, world-aligned background checks, live controls and pause; no portal-driven camera reset");
 c->deinit(c);free(pixels);
}
