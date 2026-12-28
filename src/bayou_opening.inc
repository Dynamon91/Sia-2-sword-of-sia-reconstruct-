/* Level 2 scrolling opening and first source swamp plank encounters.
 * Independent slot journal retains the completed Level 1 result unchanged.
 * The first source screen is genuine footage-derived scenery, not a movie.
 * First three gems, source swamp terrain and two animated encounters.
 */
#include "bayou_scroll.inc"
#include "bayou_hurt_assets.h"
#include "bayou_blue_assets.h"
#include "bayou_retry_portrait.h"
#include "bayou_hud43.inc"
#include "bayou_digits44.inc"
#include "bayou_results45.inc"
#include "bayou_grab45.inc"
extern const u16 bayou_palette[],bayou_dialogue[],bayou_loading[];
extern const u32 bayou_screen[];
#define BAYOU_SRAM ((volatile u8*)0x0E000400)
#define BAYOU_SAVE_V2 0x42594F32u
#define BAYOU_SAVE_V3 0x42594F33u
#define BAYOU_SAVE_V4 0x42594F34u
#define BAYOU_SAVE_V5 0x42594F35u
#define BAYOU_SAVE_V6 0x42594F36u
#define BAYOU_SRAM_V6 ((volatile u8*)0x0E000800)
#define BAYOU_META_CLEAR 1u
#define BAYOU_META_PARTIAL 2u
#define BAYOU_SRAM_V5 ((volatile u8*)0x0E000600)
#define BAYOU_EXTRA_OGRE_DEAD 1u
#define BAYOU_EXTRA_TENTACLE_DEAD 2u
#define BAYOU_EXTRA_HEART_PICKED 4u
#define BAYOU_EXTRA_OGRE_POS (63u<<3)
#define BAYOU_EXTRA_STATUE_RETRY (1u<<9)
#define BAYOU_EXTRA_SKULL4 (1u<<10)
#define BAYOU_EXTRA_BLUE2 (1u<<11)
#define BAYOU_EXTRA_OGRE5 (1u<<12)
#define BAYOU_EXTRA_OGRE5_POS (63u<<13)
#define BAYOU_EXTRA_WHIP5 (1u<<19)
#define BAYOU_EXTRA_REWARD20 (1u<<20)
#define BAYOU_EXTRA_HEART2 (1u<<21)
#define BAYOU_EXTRA_OPTIONAL (1u<<22)
#define BAYOU_EXTRA_UPPER6 (1u<<23)
#define BAYOU_EXTRA_LOWER6 (1u<<24)
#define BAYOU_EXTRA_FINAL_OGRE (1u<<25)
#define BAYOU_EXTRA_UPPERPOS (7u<<26)
#define BAYOU_EXTRA_LOWERPOS (7u<<29)
#define BAYOU_EXTRA_FLAGS (BAYOU_EXTRA_OGRE_DEAD|BAYOU_EXTRA_TENTACLE_DEAD|BAYOU_EXTRA_HEART_PICKED|BAYOU_EXTRA_OGRE_POS|BAYOU_EXTRA_STATUE_RETRY|BAYOU_EXTRA_SKULL4|BAYOU_EXTRA_BLUE2|BAYOU_EXTRA_OGRE5|BAYOU_EXTRA_OGRE5_POS|BAYOU_EXTRA_WHIP5|BAYOU_EXTRA_REWARD20|BAYOU_EXTRA_HEART2|BAYOU_EXTRA_OPTIONAL|BAYOU_EXTRA_UPPER6|BAYOU_EXTRA_LOWER6|BAYOU_EXTRA_FINAL_OGRE|BAYOU_EXTRA_UPPERPOS|BAYOU_EXTRA_LOWERPOS)
// The v4 record preserves 24 gem bits; high bits are reserved for new
// source-supported encounter and central magic-bead state.
#define BAYOU_FLY2_RETREATED (1u<<30)
#define BAYOU_MAGIC_SPENT (1u<<31)
#define BAYOU_STATUE_ACTIVE (1u<<24)
#define BAYOU_LATE_GUARD_DEAD (1u<<25)
#define BAYOU_LOWER_SKULL_DEAD (1u<<26)
#define BAYOU_LATE_GREEN_DEAD (1u<<27)
#define BAYOU_LATE_GREEN_POS (3u<<28)
#define BAYOU_V4_FLAGS (BAYOU_FLY2_RETREATED|BAYOU_MAGIC_SPENT|BAYOU_STATUE_ACTIVE|BAYOU_LATE_GUARD_DEAD|BAYOU_LOWER_SKULL_DEAD|BAYOU_LATE_GREEN_DEAD|BAYOU_LATE_GREEN_POS)
#define BAYOU_PENDING 8u
#define BAYOU_GAMEOVER 16u
#define BAYOU_HIGH_GUARD_DEAD 32u
#define BAYOU_HIGH_HEART_PICKED 64u
#define BAYOU_GEM_COUNT 24u
#define BAYOU_WALK_BOARD 20
#define BAYOU_BOAT1 21
#define BAYOU_BOAT2 22
#define BAYOU_RAFT3 23
#define BAYOU_LILY4 24
#define BAYOU_PLANK5 25
#define BAYOU_HUT_BANK 26
#define BAYOU_LILY5 27
#define BAYOU_LILY6 28
#define BAYOU_LILY7 29
#define BAYOU_RAFT4 30
#define BAYOU_LILY8 31
#define BAYOU_LILY9 32
#define BAYOU_WALK_OGRE_X 2787
#define BAYOU_WALK_TENTACLE_X 2844
#define BAYOU_HIGH4_X 2998
#define BAYOU_SLOPE_BOARD 17
#define BAYOU_LOWER_PERCH 18
#define BAYOU_LATE_GROUND 19
#define BAYOU_STATUE_X 2378
#define BAYOU_LATE_GUARD_X 2478
#define BAYOU_LOWER_SKULL_X 2502
#define BAYOU_LATE_GREEN_X 2639
#define BAYOU_ROPE2_LEFT 2048
#define BAYOU_ROPE2_RIGHT 2280
#define BAYOU_ROPE2_FEET (-1)
#define BAYOU_LONG_BOARD 16
#define BAYOU_ROPE_LEFT 1731
#define BAYOU_ROPE_RIGHT 2027
#define BAYOU_ROPE_FEET (-11)
#define BAYOU_BRANCH 15
#define BAYOU_SKULL_DEAD 128u
#include "rope_v38.inc"
#include "charge_v39.inc"
#include "checkpoint_v40.inc"
#include "lower_skull_v40.inc"
#define BAYOU_GEM_MASK ((1u<<BAYOU_GEM_COUNT)-1u)
#define BAYOU_PLATFORM_COUNT 38u
#define BAYOU_OPTIONAL_BOARD 33
#define BAYOU_FINAL_LEDGE 34
#define BAYOU_GREEN_BANK 35
#define BAYOU_FINAL_PLANK 36
#define BAYOU_FINAL_BANK 37
#define BAYOU_LADDER_X 1700
#define BAYOU_LADDER_TOP 51
#define BAYOU_LADDER_BOTTOM 122
#define BAYOU_UPPER_PLANK 13
#define BAYOU_SECOND_PLANK 14
#define BAYOU_MOVING_RAFT 12
#define BAYOU_CAM_MAX 4624
#define BAYOU_X_MAX 4860
#define BAYOU_BAT_DEFEATED (1u<<24)
#define BAYOU_OGRE3_DEFEATED (1u<<25)
#define BAYOU_OGRE3_POS_MASK (63u<<26)
#define BAYOU_ENERGY_PICKED (1u<<31)
typedef struct {u32 magic,source_seq,seq,platform,gems,dialogue,lifecycle,crc;} BayouLegacy;
typedef struct {u32 magic,source_seq,seq,platform,gems,dialogue,lifecycle,extra,crc;} BayouV5;
typedef struct {u32 magic,source_seq,seq,platform,gems,dialogue,lifecycle,extra,active_frames,meta,crc;} BayouSave;
static u32 bayou_hash(const void*addr,unsigned n){const u8*p=(const u8*)addr;u32 h=2166136261u;for(unsigned i=0;i<n;i++)h=(h^(u32)p[i])*16777619u;return h;}
static u32 bayou_crc(const BayouSave*r){return bayou_hash(r,sizeof(*r)-4);}
static void by_migrate(BayouSave*r,u32 parent,u32 seq,u32 platform,u32 gems,u32 dialogue,u32 lifecycle,u32 extra){
 // Historical fixtures do not contain elapsed playtime. A migrated run
 // starts a genuine tracked segment; never fabricate the elapsed past.
 *r=(BayouSave){BAYOU_SAVE_V6,parent,seq,platform,gems,dialogue,lifecycle,extra,0,BAYOU_META_PARTIAL,0};r->crc=bayou_crc(r);
}
static int bayou_read_legacy(int slot,int bank,u32 parent,BayouSave*r){
 BayouLegacy a;volatile const u8*p=BAYOU_SRAM+slot*64+bank*32;u8*q=(u8*)&a;for(unsigned i=0;i<sizeof(a);i++)q[i]=p[i];
 if(a.source_seq!=parent||a.platform>=BAYOU_PLATFORM_COUNT||(a.gems&~(BAYOU_GEM_MASK|(a.magic==BAYOU_SAVE_V4?BAYOU_V4_FLAGS:0u))))return 0;
 if(a.magic==BAYOU_SAVE_V2){
  if(a.platform>6||a.gems>31||a.dialogue>=128||a.lifecycle!=bayou_hash(&a,24))return 0;
  a.lifecycle=3;
 }else if(!((a.magic==BAYOU_SAVE_V3||a.magic==BAYOU_SAVE_V4)&&((a.dialogue>>4)&7)<=6&&(a.lifecycle&7)<=3&&a.crc==bayou_hash(&a,sizeof(a)-4)))return 0;
 by_migrate(r,a.source_seq,a.seq,a.platform,a.gems,a.dialogue,a.lifecycle,0);return 1;
}
static int bayou_read_v5(int slot,int bank,u32 parent,BayouSave*r){
 BayouV5 a;volatile const u8*p=BAYOU_SRAM_V5+slot*80+bank*40;u8*q=(u8*)&a;for(unsigned i=0;i<sizeof(a);i++)q[i]=p[i];
 if(a.magic!=BAYOU_SAVE_V5||a.source_seq!=parent||a.platform>=BAYOU_PLATFORM_COUNT||(a.gems&~(BAYOU_GEM_MASK|BAYOU_V4_FLAGS))||((a.dialogue>>4)&7)>6||(a.lifecycle&7)>3||a.crc!=bayou_hash(&a,sizeof(a)-4))return 0;
 by_migrate(r,a.source_seq,a.seq,a.platform,a.gems,a.dialogue,a.lifecycle,a.extra);return 1;
}
static int bayou_read_bank(int slot,int bank,u32 parent,BayouSave*r){
 volatile const u8*p=BAYOU_SRAM_V6+slot*112+bank*56;u8*q=(u8*)r;for(unsigned i=0;i<sizeof(*r);i++)q[i]=p[i];
 if(r->magic!=BAYOU_SAVE_V6||r->source_seq!=parent||r->platform>=BAYOU_PLATFORM_COUNT||(r->gems&~(BAYOU_GEM_MASK|BAYOU_V4_FLAGS))||(r->extra&~BAYOU_EXTRA_FLAGS)||((r->dialogue>>4)&7)>6||(r->lifecycle&7)>3||(r->meta&~(BAYOU_META_CLEAR|BAYOU_META_PARTIAL))||r->crc!=bayou_crc(r))return 0;
 if((r->meta&BAYOU_META_CLEAR)&&(!(r->extra&BAYOU_EXTRA_FINAL_OGRE)||r->platform!=BAYOU_FINAL_BANK||(r->lifecycle&BAYOU_PENDING)||!(r->lifecycle&7)))return 0;
 return 1;
}
static int bayou_load(int slot,u32 parent,BayouSave*r){
 BayouSave a;int best=-1;
 for(int bank=0;bank<6;bank++){
  if((bank==2||bank==4)&&best>=0)break;
  int valid=bank<2?bayou_read_bank(slot,bank,parent,&a):bank<4?bayou_read_v5(slot,bank-2,parent,&a):bayou_read_legacy(slot,bank-4,parent,&a);
  if(valid&&(best<0||(int)(a.seq-r->seq)>0)){*r=a;best=bank;}
 }
 if(best<0)*r=(BayouSave){BAYOU_SAVE_V6,parent,0,0,0,0,3,0,0,0,0};
 return best;
}
static int bayou_active_slot=-1,bayou_active_bank=-1;static u32 bayou_active_parent=0;
static void bayou_save(int slot,BayouSave*r){
 // Separate two-bank v6 journal; all previous v2-v5 records remain
 // recoverable. Magic is committed last, including timer and clear.
 int bank=bayou_active_bank;
 if(bayou_active_slot!=slot||bayou_active_parent!=r->source_seq){BayouSave prev;bank=bayou_load(slot,r->source_seq,&prev);r->seq=bank<0?0:prev.seq;}
 if(r->platform!=BAYOU_SLOPE_BOARD)r->extra&=~BAYOU_EXTRA_STATUE_RETRY;
 int target=(bank<0||bank>=2)?0:bank^1;r->magic=BAYOU_SAVE_V6;r->seq++;r->crc=bayou_crc(r);
 volatile u8*p=BAYOU_SRAM_V6+slot*112+target*56;const u8*q=(const u8*)r;
 for(unsigned i=0;i<4;i++)p[i]=0;
 for(unsigned i=4;i<sizeof(*r);i++)p[i]=q[i];
 for(unsigned i=0;i<4;i++)p[i]=q[i];
 bayou_active_slot=slot;bayou_active_parent=r->source_seq;bayou_active_bank=target;
}
static void bayou_sync_life(BayouSave*r,int health,int lives,int pending,unsigned deaths,unsigned falls){
 r->dialogue=(r->dialogue&~0x70u)|((unsigned)(clamp(health,0,5)+1)<<4);
 r->lifecycle=(r->lifecycle&0xff0000e0u)|(unsigned)lives|(pending?BAYOU_PENDING:0)|(lives==0?BAYOU_GAMEOVER:0)|
  ((deaths>255?255:deaths)<<8)|((falls>255?255:falls)<<16);
}
// Source Level 2 F1837–1857 luminance rise and fade, sampled at
// 30 fps; maximum recorded brightness is near-white, not blank.
static int bayou_statue_brightness(int countdown){
 static const u8 level[21]={7,14,14,15,15,15,15,15,15,14,14,14,12,11,11,8,6,6,3,3,1};
 return countdown>0?level[clamp((42-countdown)/2,0,20)]:0;
}
static int bayou_gameover_select(unsigned gems,unsigned extra){
 int num=(extra&BAYOU_EXTRA_OPTIONAL)!=0;for(unsigned j=0;j<BAYOU_GEM_COUNT;j++)num+=(gems>>j)&1;
 int pick=0;unsigned held=(~REG_KEYINPUT)&1023;
 bayou_gameover_draw(pick,num);debug->screen=15;debug->mode=pick;debug->gem=num;
 for(;;){
  wait_vblank();unsigned k=(~REG_KEYINPUT)&1023,pressed=k&~held;held=k;
  if(pressed&(KUP|KDOWN)){pick^=1;bayou_gameover_draw(pick,num);debug->mode=pick;}
  if(pressed&KB)return 0;
  if(pressed&(KA|KSTART))return pick==0;
 }
}
// The supplied result take observes a 24+20+20+25 = 89 sum. These
// category units are fitted to that evidence, not recovered source code.
static LevelResult by_level_result(const BayouSave*s){
 LevelResult v={0};u32 f=s->active_frames>4294967u?4294967u:s->active_frames;
 v.seconds=(f*1000u)/59728u;if(v.seconds>5999)v.seconds=5999;
 v.gems=(s->extra&BAYOU_EXTRA_OPTIONAL)!=0;for(unsigned j=0;j<BAYOU_GEM_COUNT;j++)v.gems+=(s->gems>>j)&1;
 v.skull_pickups=((s->dialogue&4)!=0)+((s->lifecycle&BAYOU_SKULL_DEAD)!=0)+((s->gems&BAYOU_LOWER_SKULL_DEAD)!=0)+((s->extra&BAYOU_EXTRA_SKULL4)!=0);v.skull_points=v.skull_pickups*5;
 int hpcode=(s->dialogue>>4)&7;v.health=5*clamp(hpcode?hpcode-1:5,0,5);
 v.energy=((s->dialogue&BAYOU_ENERGY_PICKED)||(s->extra&BAYOU_EXTRA_BLUE2))&&!(s->gems&BAYOU_MAGIC_SPENT)?25:0;
 v.rating=v.gems+v.skull_points+v.health+v.energy;
 return v;
}
static void bayou_show_results(const BayouSave*s,int enabled,MountainHandoff*next){
 LevelResult v=by_level_result(s);int running=0,started=0;
 BLDCNT=0;BLDY=0;bayou_results_draw(&v);
 debug->magic=0x53494132;debug->screen=16;debug->mode=(s->meta&BAYOU_META_PARTIAL)!=0;debug->gem=v.gems;
 volatile u32*q=(volatile u32*)0x02000480;
 q[213]=v.seconds;q[214]=v.gems;q[215]=v.skull_points;q[216]=v.health;q[217]=v.energy;q[218]=v.rating;q[219]=(s->meta&BAYOU_META_PARTIAL)!=0;q[220]=s->active_frames;q[221]=s->seq;q[222]=1;
 unsigned held=(~REG_KEYINPUT)&1023;
 for(;;){wait_vblank();bayou_results_audio_update(enabled,&running,&started);unsigned k=(~REG_KEYINPUT)&1023,pressed=k&~held;held=k;if(pressed&(KA|KB|KSTART)){menu_audio_stop(&running);if(pressed&(KA|KSTART)){next->parent=s->source_seq;next->bayou=s->seq;next->requested=1;}return;}}
}
static const int bayou_left[BAYOU_PLATFORM_COUNT]={2,81,186,288,370,670,780,869,1081,1202,1461,1555,1668,1641,1641,1979,2244,2355,2483,2574,2616,2925,3009,3098,3268,3351,3641,3788,3892,3976,4084,4189,4279,4206,4335,4367,4544,4744},bayou_right[BAYOU_PLATFORM_COUNT]={45,124,228,337,624,716,821,995,1122,1460,1507,1603,1745,1720,1737,2048,2354,2521,2528,2615,2893,2966,3050,3140,3313,3585,3720,3837,3941,4025,4125,4237,4322,4261,4453,4500,4743,4860},bayou_feet[BAYOU_PLATFORM_COUNT]={145,143,143,145,145,145,145,150,146,150,150,149,146,51,-10,-10,10,10,96,145,145,145,145,146,145,145,145,145,145,145,146,145,145,52,48,145,145,145},bayou_home[BAYOU_PLATFORM_COUNT]={19,102,207,312,383,694,800,875,1101,1207,1488,1578,1690,1698,1690,2003,2292,2378,2506,2594,2640,2945,3031,3120,3290,3375,3655,3812,3916,4000,4103,4212,4300,4243,4370,4390,4560,4792};
// The raft's observed source drift spans about 34 native pixels.
// Motion is independent of camera and player, lower bounds follow it.
static inline int by_raft_left(unsigned t){int q=(int)((t/2)%68);return 1668+(q<34?q:68-q);}
static inline int by_raft3_left(unsigned t){int q=(t/2)%224;return 3098+(q<112?q:224-q);}
static inline int by_platform_left(int j,int raft,int raft3){return j==BAYOU_RAFT3?raft3+2:j==BAYOU_MOVING_RAFT?raft+2:bayou_left[j];}
static inline int by_platform_right(int j,int raft,int raft3){return j==BAYOU_RAFT3?raft3+44:j==BAYOU_MOVING_RAFT?raft+44:bayou_right[j];}
static inline int by_platform_feet_at(int j,int x){return j==BAYOU_FINAL_LEDGE?48+clamp((x-4335)/8,0,15):j==BAYOU_LONG_BOARD||j==BAYOU_SLOPE_BOARD?10+clamp((x-2358)/4,0,21):bayou_feet[j];}
static inline int by_platform_home(int j,unsigned t){return j==BAYOU_RAFT3?by_raft3_left(t)+22:j==BAYOU_MOVING_RAFT?by_raft_left(t)+22:bayou_home[j];}
static inline int by_resume_home(const BayouSave*s,unsigned t){return s->platform==BAYOU_SLOPE_BOARD&&(s->extra&BAYOU_EXTRA_STATUE_RETRY)?2358:by_platform_home(s->platform,t);}
static const int bgemx[BAYOU_GEM_COUNT]={160,255,344,642,736,863,1044,1171,1791,1903,2123,2202,2550,2593,2911,2998,3100,3228,3337,3615,3756,3863,3964,4173},bgemy[BAYOU_GEM_COUNT]={98,97,101,96,98,102,101,101,-42,-42,-32,-31,33,82,107,110,112,101,100,102,102,102,102,104};
static const ObjPose*const by_digit[26]={0,&hudone_obj,&hudtwo_obj,&hudthree_obj,&hudfour_obj,&hudfive_obj,&hudsix_obj,&hudseven_obj,&hudeight_obj,&hudnine_obj,&hudten_obj,&hudeleven_obj,&hudtwelve_obj,&hudthirteen_obj,&hudfourteen_obj,&hudfifteen_obj,&hud16_obj,&hud17_obj,&hud18_obj,&hud19_obj,&hud20_obj,&hud21_obj,&hud22_obj,&by_hud23_obj,&by_hud24_obj,&by_hud25_obj};
static const u8 tent_cycle[16]={0,0,1,2,3,3,4,5,4,1,0,0,0,1,2,3};
/* The supplied Level2 footage opens on the Island selector, then the
 * Bayou world map. Only the observed selected destination is enabled.
 * Map art and one-shot mixed sound excerpts come from that upload. */
static int bayou_map_select(int enabled){
 int page=0,running=0;
 unsigned held=(~REG_KEYINPUT)&1023;
 for(;;){
  BLDCNT=0;BLDY=0;bayou_map_draw(page);
  debug->screen=page?18:17;debug->mode=page;
  bayou_map_audio(page,enabled,&running);
  for(;;){
   wait_vblank();bayou_map_audio_tick(page,&running);
   unsigned k=(~REG_KEYINPUT)&1023,pressed=k&~held;held=k;
   if(pressed&(KA|KSTART)){page++;break;}
   if(pressed&KB){page--;break;}
  }
  menu_audio_stop(&running);
  if(page<0)return 0;
  for(int fade=0;fade<=16;fade+=2){wait_vblank();BLDCNT=0x00FF;BLDY=fade;}
  BLDCNT=0;BLDY=0;
  if(page>=2)return 1;
 }
}
static void bayou_run(int slot,const SaveRecord*parent,int audio_enabled,MountainHandoff*next){
 BayouSave saved;int source_bank=bayou_load(slot,parent->seq,&saved);
 bayou_active_slot=slot;bayou_active_parent=parent->seq;bayou_active_bank=source_bank;
 if(source_bank>=2)bayou_save(slot,&saved); // migrate before active gameplay.
 if(saved.meta&BAYOU_META_CLEAR){bayou_show_results(&saved,audio_enabled,next);return;}
 if(source_bank<0&&!bayou_map_select(audio_enabled))return;
 debug->screen=11;wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(bayou_loading,VRAM,19200);
 for(int i=0;i<159;i++)wait_vblank();
 debug->screen=13;debug->magic=0x53494132;
 unsigned held=(~REG_KEYINPUT)&1023;
 if(!(saved.dialogue&1)){
  for(int page=0;page<4;page++){
   wait_vblank();REG_DISPCNT=0x0403;copy_words(bayou_dialogue+page*38400,VRAM,19200);debug->mode=page;debug->screen=13;
   for(;;){wait_vblank();unsigned k=(~REG_KEYINPUT)&1023,pressed=k&~held;held=k;if(pressed&(KA|KB|KSTART))break;}
  }
  saved.dialogue|=1;bayou_save(slot,&saved);
 }
 wait_vblank();REG_DISPCNT=0x1484;reset_objs();copy_words(bayou_scroll_palette,(volatile u16*)0x05000000,128);
 bayou_draw(0,0,0,0,0,0,0,0,-1,-1,0,0,-1,-1,0,0,-1,-1,905,-1,-1,0,-1,1235,-1,1340,-1,1370,103,-1,-1,-1,0,1450,1668,-1);
 int spawn_x=saved.platform==BAYOU_MOVING_RAFT?bayou_home[saved.platform]:by_resume_home(&saved,0);
 int x=spawn_x*256,y=by_platform_feet_at(saved.platform,x>>8)*256,vy=0,ground=1,platform=saved.platform,face=1,attack=0,front=0;
 int owl_x=spawn_x+8,owl_y=67,falls=(saved.lifecycle>>16)&255,land_age=0;
 int cx=clamp((spawn_x-75)&~3,0,BAYOU_CAM_MAX);
 int cy=saved.platform>=BAYOU_SLOPE_BOARD?clamp((y>>8)-103,-144,0):saved.platform==BAYOU_LONG_BOARD?-90:saved.platform==BAYOU_BRANCH?-117:saved.platform>=BAYOU_UPPER_PLANK?-96:0,vertical_active=saved.platform>=BAYOU_UPPER_PLANK,climb=0,climb_pose=0,climb_catches=0,climb_tops=0,climb_releases=0;
 int rope_zone=saved.platform>=BAYOU_BRANCH,rope2_zone=saved.platform>=BAYOU_LONG_BOARD,late_zone=saved.platform>=BAYOU_SLOPE_BOARD,walk_zone=saved.platform>=BAYOU_WALK_BOARD,rope2_catches=0,rope2_releases=0,rope=0,rope_catches=0,rope_releases=0,rope_dist=0,rope_pose=0,rope_cool=0,rope_skull_dead=(saved.lifecycle&BAYOU_SKULL_DEAD)!=0,rope_skull_age=0,rope_skull_hits=0;
 if(walk_zone)owl_y=cy+18;else if(late_zone)owl_y=cy-65;else if(vertical_active)owl_y=clamp((y>>8)-95,cy+15,cy+80);
 int hpcode=(saved.dialogue>>4)&7;
 int health=hpcode?hpcode-1:5;health=clamp(health,0,5);
 int lives=saved.lifecycle&7;unsigned deaths=(saved.lifecycle>>8)&255;
 int life_phase=0,life_age=0,death_cause=0,life_hud=90,heart_age=health<5?90:0,fade=0,knock_vx=0,hurt_pose=0,source_retry=0;
 if(lives==0)life_phase=3;
 else if(saved.lifecycle&BAYOU_PENDING){
  // A reset during a lost-life transition resumes at the saved safe
  // platform, with the life already debited. Never double-charge.
  health=5;life_phase=2;life_hud=130;heart_age=100;
  bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);
 }
 int invuln=life_phase==2?50:0,hits=0,hit_age=0,energy=0,enemy_x=455,enemy_dir=-1;
 int tent_defeated=(saved.dialogue&2)!=0,creature_defeated=(saved.dialogue&4)!=0;
 unsigned attack_hits=0;
 int guard_defeated=(saved.dialogue&8)!=0,guard_hp=guard_defeated?0:2,guard_clock=0,guard_hurt=0,guard_death=0,guard_hits=0,guard_wounds=0;
 int fly_x=502,fly_y=56,fly_dir=-1,fly_retreat=guard_defeated?180:0,fly_active=guard_defeated;
 int fly_pose=-1,guard_pose=guard_defeated?9:0;
 int ogre_clock=0,ogre_pose=0,rock_active=0,rock_x=0,rock_y=0,rock_vy=0,rock_shots=0,rock_hits=0,skull_age=0;
 int green_defeated=(saved.dialogue&128u)!=0,green_hp=green_defeated?0:2,green_x=green_defeated&&((saved.dialogue>>8)&127)?885+((saved.dialogue>>8)&127)-1:916,green_dir=-1,green_pose=green_defeated?6:0;
 int green_clock=0,green_hurt=0,green_death=0,green_hits=0,green_wounds=0;
 int ogre2_clock=0,ogre2_pose=0,rock2_active=0,rock2_x=0,rock2_y=0,rock2_vy=0,rock2_shots=0,rock2_hits=0;
 // Source two more guards along the long wooden bridge. Each
 // stores its defeat and actual final coordinate independently (bits
 // 15..22 and 23..30); slot/gem/HP fields remain backwards compatible.
 const int raft_lo[2]={1215,1315},raft_hi[2]={1290,1390},raft_home[2]={1234,1340};
 int raft_dead[2],raft_hp[2],raft_x[2],raft_dir[2]={-1,-1},raft_clock[2]={0,0},raft_hurt[2]={0,0},raft_death[2]={0,0},raft_pose[2],raft_hits[2]={0,0},raft_wounds[2]={0,0};
 for(int j=0;j<2;j++){unsigned shift=15+8*j,code=(saved.dialogue>>(shift+1))&127u;raft_dead[j]=(saved.dialogue>>shift)&1u;raft_x[j]=raft_dead[j]&&code?raft_lo[j]+(int)code-1:raft_home[j];raft_hp[j]=raft_dead[j]?0:2;raft_pose[j]=raft_dead[j]?6:0;}
 int bat_defeated=(saved.lifecycle&BAYOU_BAT_DEFEATED)!=0,bat_x=1372,bat_y=105,bat_dir=-1,bat_pose=bat_defeated?-1:0,bat_death=0,bat_hits=0,bat_wounds=0;
 int energy_picked=(saved.dialogue&BAYOU_ENERGY_PICKED)!=0;
 int fly2_retired=(saved.gems&BAYOU_FLY2_RETREATED)!=0,fly2_active=0,fly2_age=0,fly2_x=2126,fly2_y=-24,fly2_dir=-1,fly2_pose=-1,fly2_retreat=0,fly2_hits=0,fly2_wounds=0;
 int magic_spent=(saved.gems&BAYOU_MAGIC_SPENT)!=0,magic_hold=0,magic_charging=0,magic_aimx=1,magic_aimy=0,magic_age=0,magic_size=0,magic_x=0,magic_y=0,magic_vx=0,magic_vy=0,magic_shots=0,magic_hits=0,magic_hud=0;
 int ogre3_clock=0,ogre3_pose=0,rock3_active=0,rock3_x=0,rock3_y=0,rock3_vy=0,rock3_shots=0,rock3_hits=0;
 int ogre3_dead=(saved.lifecycle&BAYOU_OGRE3_DEFEATED)!=0,ogre3_code=(saved.lifecycle>>26)&63u;
 int ogre3_x=ogre3_dead&&ogre3_code?1430+ogre3_code-1:1450,ogre3_hp=ogre3_dead?0:3,ogre3_hurt=0,ogre3_death=0,ogre3_strikes=0,ogre3_wounds=0;
 int raft_left=1668,raft_prev=1668,raft_carry=0,high_guard_pose=0,raft3_left=3098,raft3_prev=3098,raft3_carry=0,world_heart=(saved.extra&BAYOU_EXTRA_HEART_PICKED)!=0;
 int high_dead=(saved.lifecycle&BAYOU_HIGH_GUARD_DEAD)!=0,high_heart=(saved.lifecycle&BAYOU_HIGH_HEART_PICKED)!=0;
 int high_hp=high_dead?0:2,high_clock=0,high_hurt=0,high_death=0,high_hits=0,high_wounds=0,high_dir=1,heart_healed=0;
 int statue_active=(saved.gems&BAYOU_STATUE_ACTIVE)!=0,statue_delay=0,statue_flash=0,statue_uses=0;
 int late_dead=(saved.gems&BAYOU_LATE_GUARD_DEAD)!=0,late_hp=late_dead?0:2,late_clock=0,late_hurt=0,late_death=0,late_hits=0,late_wounds=0,late_pose=0,late_dir=-1;
 int lower_dead=(saved.gems&BAYOU_LOWER_SKULL_DEAD)!=0,lower_age=0,lower_hits=0,lower_wounds=0;
 int walk_ogre_dead=(saved.extra&BAYOU_EXTRA_OGRE_DEAD)!=0,walk_ogre_code=(saved.extra>>3)&63u,walk_ogre_x=walk_ogre_dead&&walk_ogre_code?2760+walk_ogre_code-1:BAYOU_WALK_OGRE_X,walk_ogre_hp=walk_ogre_dead?0:3,walk_ogre_clock=0,walk_ogre_hurt=0,walk_ogre_death=0,walk_ogre_hits=0,walk_ogre_wounds=0,walk_ogre_pose=0,walk_rock=0,walk_rock_x=0,walk_rock_y=0,walk_rock_vx=0,walk_rock_vy=0,walk_rock_shots=0,walk_rock_hits=0;
 int walk_tent_dead=(saved.extra&BAYOU_EXTRA_TENTACLE_DEAD)!=0,walk_tent_pose=walk_tent_dead?6:0,walk_tent_hits=0,walk_tent_wounds=0,high4_pose=0,high4_clock=0,high4_rock=0,high4_rock_x=0,high4_rock_y=0,high4_rock_vy=0,high4_shots=0,high4_hits=0;
 int late_green_dead=(saved.gems&BAYOU_LATE_GREEN_DEAD)!=0,late_green_hp=late_green_dead?0:2,late_green_x=late_green_dead?2605+10*((saved.gems>>28)&3u):BAYOU_LATE_GREEN_X,late_green_clock=0,late_green_hurt=0,late_green_pose=0,late_green_dir=-1,late_green_hits=0,late_green_wounds=0;
 int skull4_dead=(saved.extra&BAYOU_EXTRA_SKULL4)!=0,skull4_age=0,skull4_hits=0,skull4_wounds=0,blue2=(saved.extra&BAYOU_EXTRA_BLUE2)!=0;
 int ogre5_dead=(saved.extra&BAYOU_EXTRA_OGRE5)!=0,ogre5_code=(saved.extra>>13)&63u,ogre5_x=ogre5_dead&&ogre5_code?3476+ogre5_code-1:3494,ogre5_hp=ogre5_dead?0:3,ogre5_clock=0,ogre5_hurt=0,ogre5_death=0,ogre5_pose=0,ogre5_hits=0,ogre5_wounds=0,rock5=0,rock5_x=0,rock5_y=0,rock5_vx=0,rock5_vy=0,rock5_shots=0,rock5_hits=0;
 int whip5_dead=(saved.extra&BAYOU_EXTRA_WHIP5)!=0,whip5_hp=whip5_dead?0:2,whip5_clock=0,whip5_hurt=0,whip5_death=0,whip5_pose=0,whip5_dir=-1,whip5_hits=0,whip5_wounds=0,reward20_age=0,world_heart2=(saved.extra&BAYOU_EXTRA_HEART2)!=0;
 int grab=0,pull=0,grab_catches=0,grab_tops=0,grab_releases=0,clear_age=0;
 int optional=(saved.extra&BAYOU_EXTRA_OPTIONAL)!=0;
 int g6_dead[2]={(saved.extra&BAYOU_EXTRA_UPPER6)!=0,(saved.extra&BAYOU_EXTRA_LOWER6)!=0};
 int g6_hp[2]={g6_dead[0]?0:2,g6_dead[1]?0:2};
 int g6_x[2]={g6_dead[0]?4350+12*((saved.extra>>26)&7u):4370,g6_dead[1]?4375+12*((saved.extra>>29)&7u):4437};
 int g6_clock[2]={0,0},g6_hurt[2]={0,0},g6_dir[2]={-1,-1},g6_pose[2]={0,0},g6_hits[2]={0,0},g6_wounds[2]={0,0};
 int final_dead=(saved.extra&BAYOU_EXTRA_FINAL_OGRE)!=0,final_hp=final_dead?0:3,final_clock=0,final_hurt=0,final_pose=0,final_death=0,final_hits=0,final_wounds=0,final_rock=0,final_rx=0,final_ry=0,final_rvx=0,final_rvy=0,final_shots=0,final_rockhits=0;
 GameAudio audio={0};audio.level=2;
 volatile u32*const q=(volatile u32*)0x02000480;
 // Timer1 is free (audio uses 0,2,3). Count 64-cycle ticks for renderer audit.
 volatile u16*const timer=(volatile u16*)0x04000104;
 timer[1]=0;timer[0]=0;timer[1]=0x0081;
 u32 draw_max=0,gap_max=0;u16 last_timer=timer[0];
 // A cold upper checkpoint needs a full active frame for its initial
 // vertical scenery and complete OBJ residency upload. Earlier ground
 // starts retain exact original scheduling.
 if(saved.platform>=8){
  while(REG_VCOUNT<160){}while(REG_VCOUNT>=160){}
  last_timer=timer[0];
 }
 for(unsigned t=0;;t++){
  while(REG_VCOUNT>=160){}
  unsigned k=(~REG_KEYINPUT)&1023,pressed=k&~held;held=k;
  if(pressed&KSTART&&!life_phase&&!clear_age){bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);game_audio_stop(&audio);timer[1]=0;return;}
  game_audio_update(&audio,audio_enabled);
  int dir=((k&KRIGHT)!=0)-((k&KLEFT)!=0);
  raft_prev=raft_left;raft_left=by_raft_left(t);raft3_prev=raft3_left;raft3_left=by_raft3_left(t);
  if(ground&&platform==BAYOU_RAFT3&&raft3_left!=raft3_prev){x+=(raft3_left-raft3_prev)*256;raft3_carry++;}
  if(ground&&platform==BAYOU_MOVING_RAFT&&raft_left!=raft_prev){x+=(raft_left-raft_prev)*256;raft_carry++;}
  int ox=x>>8,oy=y>>8,was_ground=ground,px=x>>8;
  int tentpose=tent_defeated?6:tent_cycle[(t/7)&15];
  if(life_phase==3){
   // Keep the correct slot, items and defeat state on game over; the
   // alternate exit retains a pending game-over record for next load.
   game_audio_stop(&audio);timer[1]=0;
   q[0]=0x42594F32u;q[1]=platform;q[2]=saved.platform;q[3]=saved.gems&BAYOU_GEM_MASK;q[4]=falls;q[5]=saved.seq;q[7]=saved.dialogue;q[11]=health;q[16]=tent_defeated;q[17]=creature_defeated;q[24]=guard_defeated;
   q[39]=lives;q[40]=life_phase;q[41]=deaths;q[43]=1;
   if(!bayou_gameover_select(saved.gems,saved.extra))return;
   lives=3;health=5;life_phase=2;life_age=0;death_cause=0;
   x=by_resume_home(&saved,t)*256;y=by_platform_feet_at(saved.platform,x>>8)*256;ground=1;platform=saved.platform;vy=0;attack=0;knock_vx=0;hit_age=0;invuln=50;
   owl_x=(x>>8)-25;owl_y=(y>>8)-82;climb=0;rope=0;rope_cool=0;rope_zone=platform>=BAYOU_BRANCH;rope2_zone=platform>=BAYOU_LONG_BOARD;late_zone=platform>=BAYOU_SLOPE_BOARD;walk_zone=platform>=BAYOU_WALK_BOARD;magic_hold=magic_charging=magic_age=0;if(!fly2_retired){fly2_active=0;fly2_age=0;fly2_x=2126;fly2_y=-24;fly2_dir=-1;}vertical_active=platform>=BAYOU_UPPER_PLANK;cy=platform>=BAYOU_SLOPE_BOARD?clamp((y>>8)-103,-144,0):platform==BAYOU_LONG_BOARD?-90:platform==BAYOU_BRANCH?-117:vertical_active?-96:0;if(walk_zone)owl_y=cy+18;else if(late_zone)owl_y=cy-65;if(!high_dead){high_hp=2;high_clock=high_hurt=0;}statue_delay=statue_flash=0;if(!late_dead){late_hp=2;late_clock=late_hurt=0;}if(!late_green_dead){late_green_hp=2;late_green_x=BAYOU_LATE_GREEN_X;late_green_clock=late_green_hurt=0;}rock_active=rock2_active=rock3_active=0;walk_rock=high4_rock=rock5=final_rock=0;grab=pull=0;final_clock=0;if(!final_dead){final_hp=3;final_hurt=0;}for(int g=0;g<2;g++)if(!g6_dead[g]){g6_hp[g]=2;g6_hurt[g]=g6_clock[g]=0;g6_x[g]=g?4437:4370;}ogre5_clock=whip5_clock=0;if(!ogre5_dead){ogre5_hp=3;ogre5_hurt=0;ogre5_x=3494;}if(!whip5_dead){whip5_hp=2;whip5_hurt=0;}walk_ogre_clock=high4_clock=0;if(!walk_ogre_dead){walk_ogre_hp=3;walk_ogre_hurt=0;walk_ogre_x=BAYOU_WALK_OGRE_X;}guard_clock=ogre_clock=ogre2_clock=ogre3_clock=0;for(int j=0;j<2;j++)if(!raft_dead[j]){raft_hp[j]=2;raft_x[j]=raft_home[j];raft_clock[j]=raft_hurt[j]=0;}if(!bat_defeated){bat_x=1372;bat_y=105;}if(!ogre3_dead){ogre3_hp=3;ogre3_x=1450;ogre3_hurt=0;}if(!guard_defeated)guard_hp=2;if(!green_defeated){green_hp=2;green_x=916;green_clock=green_hurt=0;}
   life_hud=130;heart_age=100;cx=clamp(((x>>8)-75)&~3,0,BAYOU_CAM_MAX);
   bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);
   wait_vblank();REG_DISPCNT=0x1484;reset_objs();copy_words(bayou_scroll_palette,(volatile u16*)0x05000000,128);
   front=0;timer[0]=0;timer[1]=0x0081;last_timer=timer[0];held=(~REG_KEYINPUT)&1023;
   game_audio_update(&audio,audio_enabled);
   dir=0;goto render_bayou;
  }
  if(life_phase==1){
   // Hit death uses actual source hurt poses. Water death sinks below
   // the visible screen, then a short fade and life debit are visible.
   life_age++;fade=source_retry?clamp(life_age-152,0,16):clamp(life_age-7,0,16);dir=0;
   if(death_cause==1){x=clamp(x+knock_vx,2*256,BAYOU_X_MAX*256);knock_vx=approach(knock_vx,0,44);vy=clamp(vy+68,-1536,1664);y+=vy;if((y>>8)>177)y=177*256;}
   else y=181*256;
   if(life_age>=(source_retry?168:25)){
    if(lives==0){life_phase=3;life_age=0;fade=16;}
    else{
     if(source_retry){
      // Source F2380–2459 shows the same clean loading card as entry.
      // The retry destination was journaled with the life debit. A cold
      // reset during this wait uses the normal entry panel only once.
      game_audio_stop(&audio);timer[1]=0;
      debug->screen=11;wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
      BLDCNT=0;BLDY=0;REG_DISPCNT=0x0403;copy_words(bayou_loading,VRAM,19200);
      for(int i=0;i<159;i++)wait_vblank();
      wait_vblank();REG_DISPCNT=0x1484;reset_objs();copy_words(bayou_scroll_palette,(volatile u16*)0x05000000,128);
      front=0;timer[0]=0;timer[1]=0x0081;last_timer=timer[0];held=(~REG_KEYINPUT)&1023;
      game_audio_update(&audio,audio_enabled);source_retry=0;
      while(REG_VCOUNT<160){}while(REG_VCOUNT>=160){}last_timer=timer[0];
     }
     health=5;life_phase=2;life_age=0;fade=16;hit_age=0;attack=0;knock_vx=0;invuln=50;
     x=by_resume_home(&saved,t)*256;y=by_platform_feet_at(saved.platform,x>>8)*256;ground=1;platform=saved.platform;vy=0;owl_x=(x>>8)-25;owl_y=(y>>8)-82;climb=0;rope=0;rope_cool=0;rope_zone=platform>=BAYOU_BRANCH;rope2_zone=platform>=BAYOU_LONG_BOARD;late_zone=platform>=BAYOU_SLOPE_BOARD;walk_zone=platform>=BAYOU_WALK_BOARD;magic_hold=magic_charging=magic_age=0;if(!fly2_retired){fly2_active=0;fly2_age=0;fly2_x=2126;fly2_y=-24;fly2_dir=-1;}vertical_active=platform>=BAYOU_UPPER_PLANK;cy=platform>=BAYOU_SLOPE_BOARD?clamp((y>>8)-103,-144,0):platform==BAYOU_LONG_BOARD?-90:platform==BAYOU_BRANCH?-117:vertical_active?-96:0;if(walk_zone)owl_y=cy+18;else if(late_zone)owl_y=cy-65;if(!high_dead){high_hp=2;high_clock=high_hurt=0;}statue_delay=statue_flash=0;if(!late_dead){late_hp=2;late_clock=late_hurt=0;}if(!late_green_dead){late_green_hp=2;late_green_x=BAYOU_LATE_GREEN_X;late_green_clock=late_green_hurt=0;}
     rock_active=rock2_active=rock3_active=0;walk_rock=high4_rock=rock5=final_rock=0;grab=pull=0;final_clock=0;if(!final_dead){final_hp=3;final_hurt=0;}for(int g=0;g<2;g++)if(!g6_dead[g]){g6_hp[g]=2;g6_hurt[g]=g6_clock[g]=0;g6_x[g]=g?4437:4370;}ogre5_clock=whip5_clock=0;if(!ogre5_dead){ogre5_hp=3;ogre5_hurt=0;ogre5_x=3494;}if(!whip5_dead){whip5_hp=2;whip5_hurt=0;}walk_ogre_clock=high4_clock=0;if(!walk_ogre_dead){walk_ogre_hp=3;walk_ogre_hurt=0;walk_ogre_x=BAYOU_WALK_OGRE_X;}guard_clock=ogre_clock=ogre2_clock=ogre3_clock=0;for(int j=0;j<2;j++)if(!raft_dead[j]){raft_hp[j]=2;raft_x[j]=raft_home[j];raft_clock[j]=raft_hurt[j]=0;}if(!bat_defeated){bat_x=1372;bat_y=105;}if(!ogre3_dead){ogre3_hp=3;ogre3_x=1450;ogre3_hurt=0;}if(!guard_defeated)guard_hp=2;if(!green_defeated){green_hp=2;green_x=916;green_clock=green_hurt=0;}
     heart_age=100;life_hud=130;cx=clamp(((x>>8)-75)&~3,0,BAYOU_CAM_MAX);
     bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);
    }
   }
   goto render_bayou;
  }
  if(life_phase==2){
   life_age++;fade=clamp(16-life_age,0,16);dir=0;
   if(life_age>=16){life_phase=0;fade=0;life_age=0;}
   goto render_bayou;
  }
  if(clear_age){
   dir=0;attack=0;knock_vx=0;
   if(++clear_age>=64){game_audio_stop(&audio);timer[1]=0;bayou_show_results(&saved,audio_enabled,next);return;}
   goto render_bayou;
  }
  if(saved.active_frames<4294967u)saved.active_frames++;
  fade=0;if(life_hud)life_hud--;if(heart_age)heart_age--;
  // The actual source staggers and flashes; movement is briefly locked,
  // then recovers. Horizontal recoil goes away from the actual hazard.
  if(hit_age>15)dir=0;else if(dir)face=dir;
  
  int ladder_input=(k&(KUP|KDOWN))!=0;
  // Source ladder begins above water. From the moving raft, jump
  // with Up held to catch its actual lower rung. Descend from top.
  if(!grab&&!climb&&!rope&&(((k&KUP)&&!ground)||((k&KDOWN)&&ground&&platform==BAYOU_UPPER_PLANK))&&hit_age<=15&&attack==0&&iabs(ox-BAYOU_LADDER_X)<=11&&oy>=BAYOU_LADDER_TOP&&oy<=BAYOU_LADDER_BOTTOM&&(!ground||platform==BAYOU_UPPER_PLANK)){
   climb=1;climb_catches++;vertical_active=1;ground=0;x=BAYOU_LADDER_X*256;vy=0;knock_vx=0;
  }
  if((pressed&KB)&&hit_age<=15&&!climb&&!grab){attack=23;game_audio_effect(&audio,SFX_SWORD);}
  if((pressed&KR)&&(energy_picked||blue2))energy=80;
  if(magic_hud)magic_hud--;
  // The actual source uses a small glowing shot followed by a much
  // larger charged projectile. Hold/release B follows Level 1's
  // verified input semantics; the exact full-charge threshold is inferred.
  int magic_allowed=(energy_picked||blue2)&&ground&&platform>=BAYOU_BRANCH&&rope_skull_dead&&!rope&&!climb&&!grab&&hit_age<=15;
  if(magic_allowed&&(pressed&KB)){magic_hold=1;magic_aimx=face;magic_aimy=0;}
  else if(magic_hold&&(k&KB)&&magic_allowed){
   if(magic_hold<240)magic_hold++;
   if(magic_hold>=18){magic_charging=1;attack=0;dir=0;
    int ax=((k&KRIGHT)!=0)-((k&KLEFT)!=0),ay=((k&KDOWN)!=0)-((k&KUP)!=0);
    if(ax||ay){magic_aimx=ax;magic_aimy=ay;}if(ax)face=ax;
   }
  }else if(magic_hold){
   if(magic_allowed&&magic_charging&&magic_hold>=24&&!magic_age){
    if(!magic_aimx&&!magic_aimy)magic_aimx=face;
    magic_size=(!magic_spent&&magic_hold>=90)?4:(!magic_spent&&magic_hold>=44)?2:0;
    magic_age=1;magic_x=x+face*22*256;magic_y=y-26*256;
    magic_vx=magic_aimx*(magic_aimy?590:832);magic_vy=magic_aimy*(magic_aimx?590:832);magic_shots++;magic_hud=170;
    if(magic_size>=4){magic_spent=1;saved.gems|=BAYOU_MAGIC_SPENT;bayou_save(slot,&saved);}
    game_audio_effect(&audio,SFX_ORB);
   }
   magic_hold=magic_charging=0;
  }
  if(magic_charging){pressed&=~KA;dir=0;}
  if(energy>0)energy--;
  if(invuln)invuln--;
  if(hit_age)hit_age--;
  if(skull_age)skull_age--;
  if(attack>0)attack--;
  if(rope_cool)rope_cool--;
  if(!rope&&!climb&&!ground&&(k&KUP)&&!rope_cool&&hit_age<=15&&ox>=BAYOU_ROPE2_LEFT-8&&ox<=BAYOU_ROPE2_RIGHT+8&&vy>=0&&iabs(oy-BAYOU_ROPE2_FEET)<=13){
   rope=2;rope_zone=rope2_zone=1;rope_catches++;rope2_catches++;vertical_active=1;ground=0;vy=0;knock_vx=0;y=BAYOU_ROPE2_FEET*256;x=clamp(x,BAYOU_ROPE2_LEFT*256,BAYOU_ROPE2_RIGHT*256);
  }
  if(!rope&&!climb&&!ground&&(k&KUP)&&!rope_cool&&hit_age<=15&&ox>=BAYOU_ROPE_LEFT-6&&ox<=BAYOU_ROPE_RIGHT+4&&iabs(oy-BAYOU_ROPE_FEET)<=13){
   rope=1;rope_zone=1;rope_catches++;vertical_active=1;ground=0;vy=0;knock_vx=0;y=BAYOU_ROPE_FEET*256;x=clamp(x,BAYOU_ROPE_LEFT*256,BAYOU_ROPE_RIGHT*256);
  }
  if(grab){
   int gy=by_platform_feet_at(grab,ox);
   ground=0;vy=0;knock_vx=0;attack=0;
   if(pull||(k&(KUP|KA))){
    if(!pull)pull=1;
    y=(gy+46)*256-pull*736;
    if(++pull>16){platform=grab;grab=pull=0;ground=1;y=by_platform_feet_at(platform,x>>8)*256;grab_tops++;invuln=invuln<20?20:invuln;saved.platform=platform;bayou_save(slot,&saved);}
   }else if(k&KDOWN){grab=pull=0;rope_cool=20;vy=192;grab_releases++;}
   px=x>>8;
  }else if(rope){
   int rl=rope==2?BAYOU_ROPE2_LEFT:BAYOU_ROPE_LEFT,rr=rope==2?BAYOU_ROPE2_RIGHT:BAYOU_ROPE_RIGHT;
   vy=0;ground=0;y=(rope==2?BAYOU_ROPE2_FEET:BAYOU_ROPE_FEET)*256;
   if((pressed&(KA|KDOWN))||((pressed&KB)&&rope==1&&ox>=1970)||(dir>0&&ox>=rr)||(dir<0&&ox<=rl)){
    if(rope==2)rope2_releases++;
    rope=0;rope_releases++;rope_cool=24;vy=(pressed&KA)?-780:192;
   }else if(dir){x=clamp(x+dir*256,rl*256,rr*256);rope_dist++;} 
   px=x>>8;
  }else if(climb){
   x=BAYOU_LADDER_X*256;vy=0;ground=0;
   if((pressed&KA)||(!ladder_input&&dir)){
    climb=0;climb_releases++;vy=(pressed&KA)?-900:180;
   }else if(k&KUP){
    y-=512;
    if(y<=BAYOU_LADDER_TOP*256){
     y=BAYOU_LADDER_TOP*256;climb=0;ground=1;platform=BAYOU_UPPER_PLANK;climb_tops++;
     saved.platform=platform;bayou_save(slot,&saved);vertical_active=1;
    }
   }else if(k&KDOWN){
    y+=512;
    if(y>=BAYOU_LADDER_BOTTOM*256){y=BAYOU_LADDER_BOTTOM*256;climb=0;climb_releases++;vy=180;}
   }
   px=x>>8;
  }else{
   if((pressed&KA)&&ground&&hit_age<=15){if(platform==BAYOU_BRANCH&&ox>=2034&&(k&KUP))rope2_zone=1;ground=0;vy=-1536;}
   x=clamp(x+dir*640+knock_vx,2*256,(rope2_zone?BAYOU_X_MAX:rope_zone?2050:1740)*256);knock_vx=approach(knock_vx,0,44);px=x>>8;
   if(ground&&platform==BAYOU_FINAL_PLANK&&px>=4744){platform=BAYOU_FINAL_BANK;saved.platform=platform;bayou_save(slot,&saved);}
   if(ground&&platform==BAYOU_FINAL_BANK&&px<=4743){platform=BAYOU_FINAL_PLANK;saved.platform=platform;bayou_save(slot,&saved);}
   if(ground&&platform==BAYOU_LATE_GROUND&&px>=2616){platform=BAYOU_WALK_BOARD;saved.platform=platform;bayou_save(slot,&saved);}
   if(ground&&platform==BAYOU_WALK_BOARD&&px<=2615){platform=BAYOU_LATE_GROUND;saved.platform=platform;bayou_save(slot,&saved);}
   if(ground&&platform==BAYOU_LONG_BOARD&&px>=2355){platform=BAYOU_SLOPE_BOARD;saved.platform=platform;if(statue_active)bayou_save(slot,&saved);}
   if(ground&&platform==BAYOU_SLOPE_BOARD&&px<=2354){platform=BAYOU_LONG_BOARD;saved.platform=platform;bayou_save(slot,&saved);}
   if(ground&&platform==9&&px>=1461&&px<=1507){platform=10;saved.platform=10;bayou_save(slot,&saved);}
   if(ground&&platform==10&&px>=1202&&px<=1460){platform=9;saved.platform=9;bayou_save(slot,&saved);}
   if(ground&&(px<by_platform_left(platform,raft_left,raft3_left)||px>by_platform_right(platform,raft_left,raft3_left))){ground=0;vy=0;}
   if(ground)y=by_platform_feet_at(platform,px)*256;
   if(!ground){
    vy=clamp(vy+68,-1536,1664);y+=vy;
    // Source F3650–3690: leap, actual hand catches the overhead board,
    // then pull up. Up is the fitted explicit catch button; ordinary
    // jumps without Up still allow the source lower route.
    if((k&KUP)&&!rope_cool&&vy<512&&hit_age<=15){
     for(int g=BAYOU_OPTIONAL_BOARD;g<=BAYOU_FINAL_LEDGE;g++)if(px>=bayou_left[g]+3&&px<=bayou_right[g]-3){int top=by_platform_feet_at(g,px),yy=y>>8;
      if(yy>=top+18&&yy<=top+43){grab=g;pull=0;ground=0;vy=0;attack=0;knock_vx=0;y=(top+46)*256;grab_catches++;vertical_active=1;break;}}
    }
    if(!grab&&vy>=0)for(unsigned j=0;j<BAYOU_PLATFORM_COUNT;j++)if(px>=by_platform_left(j,raft_left,raft3_left)&&px<=by_platform_right(j,raft_left,raft3_left)&&(oy<=by_platform_feet_at(j,px)||oy<=by_platform_feet_at(j,ox))&&(y>>8)>=by_platform_feet_at(j,px)){
     y=by_platform_feet_at(j,px)*256;vy=0;ground=1;platform=j;saved.platform=j;bayou_save(slot,&saved);break;
    }
   }
  }
  if(ground&&platform<=BAYOU_SECOND_PLANK&&!rope)rope_zone=0;
  if(ground&&platform<=BAYOU_BRANCH&&!rope)rope2_zone=0;
  if((x>>8)>2615||platform>=BAYOU_WALK_BOARD)walk_zone=1;
  else if(ground&&platform<=BAYOU_LATE_GROUND&&(x>>8)<=2615)walk_zone=0;
  if((x>>8)>2336||platform>=BAYOU_SLOPE_BOARD)late_zone=1;
  else if(ground&&platform<=BAYOU_LONG_BOARD&&(x>>8)<=2336)late_zone=0;
  if(statue_delay&&!--statue_delay){statue_flash=42;game_audio_effect(&audio,SFX_CHECKPOINT);}
  else if(statue_flash)statue_flash--;
  if(!statue_active&&ground&&platform==BAYOU_SLOPE_BOARD&&iabs(px-BAYOU_STATUE_X)<=25){
   statue_active=1;statue_uses++;statue_delay=4;saved.gems|=BAYOU_STATUE_ACTIVE;saved.platform=platform;bayou_save(slot,&saved);
  }
  if(ground&&platform>=BAYOU_UPPER_PLANK)vertical_active=1;
  else if(ground&&platform<BAYOU_UPPER_PLANK&&!climb&&!rope)vertical_active=0;
  if((y>>8)>177){
   falls++;deaths++;if(lives>0)lives--;health=0;ground=0;attack=0;knock_vx=0;life_phase=1;life_age=0;death_cause=2;life_hud=130;heart_age=100;
   // Only the second-boat fall is source-confirmed. Persist the statue
   // destination atomically with the life debit. Preserve earned items
   // and defeated encounters (a deliberate reconstruction convenience).
   source_retry=statue_active&&platform==BAYOU_BOAT2&&lives>0;
   if(source_retry){saved.platform=BAYOU_SLOPE_BOARD;saved.extra|=BAYOU_EXTRA_STATUE_RETRY;}
   bayou_sync_life(&saved,health,lives,1,deaths,falls);bayou_save(slot,&saved);game_audio_effect(&audio,SFX_HIT);
   goto render_bayou;
  }
  for(unsigned j=0;j<BAYOU_GEM_COUNT;j++)if(!(saved.gems&(1u<<j))&&iabs((x>>8)-bgemx[j])<17&&(y>>8)>bgemy[j]-(j>=6?11:7)&&(y>>8)-39<bgemy[j]+8){
   saved.gems|=1u<<j;
   // Source F3350 displays life 3 after its prior 2-life death, at
   // 20 gems. A one-time life reward at this count is fitted from that
   // observed change, not asserted as recovered original engine code.
   unsigned count=0;for(unsigned g=0;g<BAYOU_GEM_COUNT;g++)count+=(saved.gems>>g)&1u;
   if(!(saved.extra&BAYOU_EXTRA_REWARD20)&&count==20){saved.extra|=BAYOU_EXTRA_REWARD20;reward20_age=130;if(lives<3)lives++;bayou_sync_life(&saved,health,lives,0,deaths,falls);}
   bayou_save(slot,&saved);game_audio_effect(&audio,SFX_GEM);
  }
  if(!world_heart&&iabs(px-3155)<15&&(y>>8)>90&&(y>>8)-39<106){
   world_heart=1;health=clamp(health+1,0,5);heart_age=160;saved.extra|=BAYOU_EXTRA_HEART_PICKED;bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);game_audio_effect(&audio,SFX_GEM);
  }
  // The actual source blue orb tracks the world instead of the HUD.
  // Source F924 shows a blue energy gauge following the pickup; amount
  // and magic effects are not proven, so no unobserved score assigned.
  if(!energy_picked&&iabs(px-1325)<15&&(y>>8)>109&&(y>>8)-40<123){
   energy_picked=1;energy=175;saved.dialogue|=BAYOU_ENERGY_PICKED;
   bayou_save(slot,&saved);game_audio_effect(&audio,SFX_ORB);
  }
  if(!blue2&&iabs(px-3445)<15&&(y>>8)>90&&(y>>8)-40<109){
   blue2=1;energy=175;magic_hud=175;magic_spent=0;saved.extra|=BAYOU_EXTRA_BLUE2;saved.gems&=~BAYOU_MAGIC_SPENT;bayou_save(slot,&saved);game_audio_effect(&audio,SFX_ORB);
  }
  if(!optional&&iabs(px-4247)<15&&(y>>8)>10&&(y>>8)-39<27){optional=1;saved.extra|=BAYOU_EXTRA_OPTIONAL;bayou_save(slot,&saved);game_audio_effect(&audio,SFX_GEM);}
  if(!world_heart2&&iabs(px-4052)<16&&(y>>8)>94&&(y>>8)-39<111){
   world_heart2=1;health=clamp(health+1,0,5);heart_age=160;saved.extra|=BAYOU_EXTRA_HEART2;bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);game_audio_effect(&audio,SFX_GEM);
  }
  if(reward20_age)reward20_age--;
  // Actual heart pickup on first upper branch. Source HP fill
  // changes from y154 to y150 (one unit) at F1215→1218.
  if(!high_heart&&iabs(px-1634)<15&&(y>>8)>15&&(y>>8)-39<32){
   high_heart=1;int oldhp=health;health=clamp(health+1,0,5);heart_healed=health-oldhp;heart_age=160;
   saved.lifecycle|=BAYOU_HIGH_HEART_PICKED;bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);
   game_audio_effect(&audio,SFX_GEM);
  }
  // Source tentacle rises, curls and retracts. Actual attack/hit timings
  // are inferred from the source visible cels, not claimed original code.
  if(!creature_defeated&&(t&1)==0){enemy_x+=enemy_dir;if(enemy_x<=443||enemy_x>=465)enemy_dir=-enemy_dir;}
  if(attack>0&&attack<=17&&(y>>8)>104){
   if(!tent_defeated&&iabs((x>>8)+face*19-418)<30){tent_defeated=1;saved.dialogue|=2;tentpose=6;attack_hits++;bayou_save(slot,&saved);game_audio_effect(&audio,SFX_HIT);}
   if(!creature_defeated&&iabs((x>>8)+face*19-enemy_x)<25){creature_defeated=1;saved.dialogue|=4;skull_age=158;attack_hits++;bayou_save(slot,&saved);game_audio_effect(&audio,SFX_HIT);}
  }
  // Second source whip guard stands on the far bridge at x560.
  // Source shows repeated attacks, wind-up and whip strike before a
  // flashing hit and settled corpse. Timings and HP are reconstruction,
  // not claims about the unreleased engine's internal constants.
  int guard_dist=iabs(px-560);
  if(guard_hurt)guard_hurt--;
  if(!guard_defeated){
   if(guard_dist<100)guard_clock=(guard_clock+1)%52;
   else guard_clock=0;
   if(guard_hurt)guard_pose=7;
   else if(guard_clock<8)guard_pose=0;
   else if(guard_clock<15)guard_pose=1;
   else if(guard_clock<22)guard_pose=2;
   else if(guard_clock<30)guard_pose=3;
   else if(guard_clock<36)guard_pose=4;
   else if(guard_clock<42)guard_pose=5;
   else guard_pose=6;
   if(!guard_hurt&&attack>0&&attack<=17&&(y>>8)>110&&iabs(px+face*19-560)<30){
    guard_hp--;guard_hurt=28;guard_hits++;attack_hits++;guard_pose=7;game_audio_effect(&audio,SFX_HIT);
    if(guard_hp<=0){guard_defeated=1;guard_death=26;fly_retreat=1;saved.dialogue|=8;bayou_save(slot,&saved);}
   }
  }else{
   if(guard_death){guard_pose=guard_death>18?7:guard_death>9?8:9;guard_death--;}
   else guard_pose=9;
  }
  // The actual winged creature follows its own source-derived flight
  // over the first bridge. It departs left after the guard falls in the
  // supplied footage; do not claim a defeat/score reward for it.
  if(!guard_defeated){
   if(px>=390)fly_active=1;
   if(fly_active)fly_x+=fly_dir*2;
   if(fly_x>=559){fly_x=559;fly_dir=-1;}
   else if(fly_x<=428){fly_x=428;fly_dir=1;}
   int wave=(int)((t/3)%28);if(wave>14)wave=28-wave;
   fly_y=54+wave;
   if(px>470&&guard_clock>=30&&guard_clock<45)fly_y=74+(guard_clock-30)*2;
   if(fly_dir>0)fly_pose=(t/6)&1?3:4;
   else fly_pose=(fly_y>83)?6:(t/6)%3;
   if(!fly_active)fly_pose=-1;
  }else if(fly_retreat<58){
   fly_retreat++;fly_x-=3;fly_y=approach(fly_y,80,2);fly_pose=fly_retreat<24?6:5;
  }else fly_pose=-1;
  // Source standing stone thrower perches above the second lily.
  // Its observed throw is to the left; arc timing is fitted to the
  // source stone positions, not claimed unreleased engine constants.
  if(px>=570&&px<765)ogre_clock=(ogre_clock+1)%92;
  else if(!rock_active)ogre_clock=0;
  ogre_pose=ogre_clock>=35&&ogre_clock<45?2:((ogre_clock/12)&1);
  if(ogre_clock==35&&!rock_active){rock_active=1;rock_x=672*256;rock_y=16*256;rock_vy=80;rock_shots++;}
  if(rock_active){rock_x-=600;rock_y+=rock_vy;rock_vy+=42;if((rock_y>>8)>155||(rock_x>>8)<500)rock_active=0;}
  // Source grass-island guard: actual walking, raised arm, falling and
  // settled corpse cels. Guard chases only within the observed island;
  // timings and HP fitted to source, not claimed unreleased code.
  if(green_hurt)green_hurt--;
  if(!green_defeated){
   int dist=iabs(px-green_x);
   if(dist<95&&px>830&&px<1040){
    green_clock=(green_clock+1)%54;
    if(!green_hurt&&dist>26&&green_clock<33&&(t&1)==0){green_dir=px<green_x?-1:1;green_x=clamp(green_x+green_dir,885,970);}
   }else green_clock=0;
   if(green_clock<30)green_pose=green_dir<0?((t/8)&1?0:3):1+(t/8&1);
   else green_pose=green_dir<0?8:4;
   if(green_hurt)green_pose=green_dir<0?3:7;
   if(!green_hurt&&attack>0&&attack<=17&&(y>>8)>110&&iabs(px+face*19-green_x)<29){
    green_hp--;green_hurt=24;green_hits++;attack_hits++;game_audio_effect(&audio,SFX_HIT);
    if(green_hp<=0){green_defeated=1;green_death=22;saved.dialogue=(saved.dialogue&~0x7f00u)|128u|((unsigned)(green_x-885+1)<<8);bayou_save(slot,&saved);}
   }
  }else if(green_death){green_pose=green_death>10?5:6;green_death--;}
  else green_pose=6;
  // Second observed stone thrower, on the tree directly above gem 7.
  if(px>=875&&px<1115)ogre2_clock=(ogre2_clock+1)%92;
  else if(!rock2_active)ogre2_clock=0;
  ogre2_pose=ogre2_clock>=35&&ogre2_clock<45?2:((ogre2_clock/12)&1);
  if(ogre2_clock==35&&!rock2_active){rock2_active=1;rock2_x=1036*256;rock2_y=16*256;rock2_vy=80;rock2_shots++;}
  if(rock2_active){rock2_x-=600;rock2_y+=rock2_vy;rock2_vy+=42;if((rock2_y>>8)>155||(rock2_x>>8)<870)rock2_active=0;}
  // On the source wooden bridge, two guards use the same source
  // costume and independent attack/death animations, not a baked actor.
  int rafthit=-1;
  for(int j=0;j<2;j++){
   if(raft_hurt[j])raft_hurt[j]--;
   if(!raft_dead[j]){
    int dist=iabs(px-raft_x[j]);
    if(dist<95&&px>1165&&px<1410){raft_clock[j]=(raft_clock[j]+1)%54;
     if(!raft_hurt[j]&&dist>26&&raft_clock[j]<33&&(t&1)==0){raft_dir[j]=px<raft_x[j]?-1:1;raft_x[j]=clamp(raft_x[j]+raft_dir[j],raft_lo[j],raft_hi[j]);}}
    else raft_clock[j]=0;
    raft_pose[j]=raft_clock[j]<30?(raft_dir[j]<0?((t/8)&1?0:3):1+(t/8&1)):(raft_dir[j]<0?8:4);
    if(raft_hurt[j])raft_pose[j]=raft_dir[j]<0?3:7;
    if(!raft_hurt[j]&&attack>0&&attack<=17&&(y>>8)>109&&iabs(px+face*19-raft_x[j])<29){
     raft_hp[j]--;raft_hurt[j]=24;raft_hits[j]++;attack_hits++;game_audio_effect(&audio,SFX_HIT);
     if(raft_hp[j]<=0){unsigned shift=15+8*j;raft_dead[j]=1;raft_death[j]=22;
      saved.dialogue=(saved.dialogue&~(255u<<shift))|(1u<<shift)|((unsigned)(raft_x[j]-raft_lo[j]+1)<<(shift+1));bayou_save(slot,&saved);}
    }
    if(!raft_hurt[j]&&(y>>8)>125&&dist<13)rafthit=j;
    else if(!raft_hurt[j]&&raft_clock[j]>=35&&raft_clock[j]<44&&dist<31&&(y>>8)>113&&(px-raft_x[j])*raft_dir[j]>=0)rafthit=j;
   }else if(raft_death[j]){raft_pose[j]=raft_death[j]>10?5:6;raft_death[j]--;}
   else raft_pose[j]=6;
  }
  // Distinct actual winged enemy is seen hovering then diving toward
  // Sia. Its independent animation and collapse use source cels.
  if(!bat_defeated){
   if(px>=1195&&px<1400){bat_dir=px<bat_x?-1:1;
    if(iabs(px-bat_x)>24)bat_x=clamp(bat_x+bat_dir*2,1210,1390);
    int target=px>1200&&iabs(px-bat_x)<85?127:105;
    bat_y=approach(bat_y,target,1);
   }else{bat_x=approach(bat_x,1372,1);bat_y=approach(bat_y,105,1);}
   bat_pose=(t/6)&3;if(bat_dir>0)bat_pose+=5;
   if(attack>0&&attack<=17&&iabs(px+face*19-bat_x)<29&&bat_y>(y>>8)-45&&bat_y<(y>>8)+4){
    bat_defeated=1;bat_death=24;bat_hits++;attack_hits++;saved.lifecycle|=BAYOU_BAT_DEFEATED;
    bayou_save(slot,&saved);game_audio_effect(&audio,SFX_HIT);
   }
  }else if(bat_death){bat_pose=4;bat_y=approach(bat_y,151,1);bat_death--;}
  else bat_pose=-1;
  int bathit=!bat_defeated&&iabs(px-bat_x)<19&&bat_y>(y>>8)-39&&bat_y<(y>>8)+7;
  // Actual source ground stone thrower fight F948–1038. Source
  // attack count/internal values are inferred; the original raised
  // stone and fallen cels are now used for the ground actor.
  if(ogre3_hurt)ogre3_hurt--;
  if(!ogre3_dead){
   int dist=iabs(px-ogre3_x);
   if(px>=1290)ogre3_clock=(ogre3_clock+1)%92;else if(!rock3_active)ogre3_clock=0;
   if(px>=1370&&dist<80&&dist>26&&!ogre3_hurt&&(t&1)==0&&ogre3_clock<35)
    ogre3_x=clamp(ogre3_x+(px<ogre3_x?-1:1),1430,1492);
   ogre3_pose=ogre3_clock>=35&&ogre3_clock<46?2:(ogre3_clock/12)&1;
   if(ogre3_hurt)ogre3_pose=ogre3_hurt>17&&((ogre3_hurt>>1)&1)?4:2;
   if(!ogre3_hurt&&attack>0&&attack<=17&&(y>>8)>110&&iabs(px+face*19-ogre3_x)<32){
    ogre3_hp--;ogre3_strikes++;attack_hits++;ogre3_hurt=24;
    ogre3_x=clamp(ogre3_x+face*5,1430,1492);game_audio_effect(&audio,SFX_HIT);
    if(ogre3_hp<=0){ogre3_dead=1;ogre3_death=18;rock3_active=0;
     saved.lifecycle=(saved.lifecycle&~BAYOU_OGRE3_POS_MASK)|BAYOU_OGRE3_DEFEATED|((unsigned)(ogre3_x-1430+1)<<26);
     bayou_save(slot,&saved);}
   }
   if(!ogre3_dead&&!ogre3_hurt&&ogre3_clock==35&&!rock3_active){rock3_active=1;rock3_x=(ogre3_x-14)*256;rock3_y=105*256;rock3_vy=-145;rock3_shots++;}
  }else if(ogre3_death){ogre3_pose=ogre3_death>12?4:3;ogre3_death--;}
  else ogre3_pose=3;
  if(rock3_active){rock3_x-=600;rock3_y+=rock3_vy;rock3_vy+=12;if((rock3_y>>8)>155||(rock3_x>>8)<1220)rock3_active=0;}
  int rock3hit=rock3_active&&iabs(px-(rock3_x>>8))<15&&(rock3_y>>8)>=(y>>8)-40&&(rock3_y>>8)<=(y>>8)+4;
  int ogre3body=!ogre3_dead&&!ogre3_hurt&&iabs(px-ogre3_x)<23&&(y>>8)>116;
  // Actual source upper whip guard: same original costume and
  // weapon, faces toward Sia, independently timed attack, hurt and
  // settled corpse from F1209. Timing/HP fitted, not original code.
  if(high_hurt)high_hurt--;
  if(!high_dead){
   int dist=iabs(px-1662),near_high=dist<100&&(y>>8)<105&&(y>>8)>-5;
   if(near_high){high_clock=(high_clock+1)%54;high_dir=px<1662?-1:1;}else high_clock=0;
   int p=high_clock<30?((t/8)&1):high_clock<35?2:high_clock<40?3:high_clock<44?5:6;
   if(high_hurt)p=7;
   high_guard_pose=p+(high_dir>0?8:0);
   if(!high_hurt&&attack>0&&attack<=17&&(y>>8)>25&&(y>>8)<72&&iabs(px+face*19-1662)<30){
    high_hp--;high_hits++;high_hurt=26;attack_hits++;game_audio_effect(&audio,SFX_HIT);
    if(high_hp<=0){high_dead=1;high_death=24;saved.lifecycle|=BAYOU_HIGH_GUARD_DEAD;bayou_save(slot,&saved);}
   }
  }else if(high_death){high_guard_pose=high_death>12?7+(high_dir>0?8:0):16;high_death--;}
  else high_guard_pose=16;
  int highdist=iabs(px-1662);
  int highbody=!high_dead&&!high_hurt&&highdist<13&&(y>>8)>32&&(y>>8)<70;
  int highwhip=!high_dead&&!high_hurt&&high_clock>=35&&high_clock<44&&highdist<43&&(px-1662)*high_dir>=0&&(y>>8)>24&&(y>>8)<80;
  // Actual source second whip guard, then lower skull creature and
  // next ground guard. Use previously recovered matching native cels;
  // source corpse and statue are specific to this source scene.
  if(late_hurt)late_hurt--;
  if(!late_dead){
   int dist=iabs(px-BAYOU_LATE_GUARD_X),near_late=dist<100&&(y>>8)<70&&(y>>8)>-5;
   if(near_late){late_clock=(late_clock+1)%54;late_dir=px<BAYOU_LATE_GUARD_X?-1:1;}else late_clock=0;
   int p=late_clock<30?((t/8)&1):late_clock<35?2:late_clock<40?3:late_clock<44?5:6;
   if(late_hurt)p=7;
   late_pose=p+(late_dir>0?8:0);
   int blade=attack>0&&attack<=17&&(y>>8)>5&&(y>>8)<58&&iabs(px+face*19-BAYOU_LATE_GUARD_X)<30;
   int bolt=magic_age&&iabs((magic_x>>8)-BAYOU_LATE_GUARD_X)<24&&iabs((magic_y>>8)-9)<26;
   if(!late_hurt&&(blade||bolt)){late_hp--;late_hits++;late_hurt=26;attack_hits++;game_audio_effect(&audio,SFX_HIT);
    if(bolt){magic_age=0;magic_hits++;}
    if(late_hp<=0){late_dead=1;late_death=24;saved.gems|=BAYOU_LATE_GUARD_DEAD;bayou_save(slot,&saved);}
   }
  }else if(late_death){late_pose=late_death>12?7+(late_dir>0?8:0):-1;late_death--;}
  else late_pose=-1;
  int ldist=iabs(px-BAYOU_LATE_GUARD_X);
  int latebody=!late_dead&&!late_hurt&&ldist<13&&(y>>8)>12&&(y>>8)<51;
  int latewhip=!late_dead&&!late_hurt&&late_clock>=35&&late_clock<44&&ldist<43&&(px-BAYOU_LATE_GUARD_X)*late_dir>=0&&(y>>8)>4&&(y>>8)<60;
  if(lower_age)lower_age--;
  if(!lower_dead&&attack>0&&iabs(px-BAYOU_LOWER_SKULL_X)<35&&iabs((y>>8)-96)<26){
   lower_dead=1;lower_age=70;lower_hits++;attack_hits++;saved.gems|=BAYOU_LOWER_SKULL_DEAD;bayou_save(slot,&saved);game_audio_effect(&audio,SFX_HIT);
  }
  int lowerbody=!lower_dead&&iabs(px-BAYOU_LOWER_SKULL_X)<12&&iabs((y>>8)-96)<12&&attack==0;
  if(late_green_hurt)late_green_hurt--;
  if(!late_green_dead){
   int dist=iabs(px-late_green_x);
   if((y>>8)>104&&dist<110){late_green_clock=(late_green_clock+1)%60;late_green_dir=px<late_green_x?-1:1;
    if(dist>31&&!late_green_hurt&&late_green_clock<31)late_green_x=clamp(late_green_x+late_green_dir,2605,2660);
   }else late_green_clock=0;
   if(late_green_clock<30)late_green_pose=late_green_dir<0?((t/8)&1?0:3):1+(t/8&1);
   else late_green_pose=late_green_dir<0?8:4;
   if(late_green_hurt)late_green_pose=late_green_dir<0?3:7;
   int blade=attack>0&&attack<=17&&(y>>8)>120&&iabs(px+face*19-late_green_x)<30;
   int bolt=magic_age&&iabs((magic_x>>8)-late_green_x)<24&&iabs((magic_y>>8)-122)<26;
   if(!late_green_hurt&&(blade||bolt)){late_green_hp--;late_green_hits++;late_green_hurt=24;attack_hits++;
    if(bolt){magic_age=0;magic_hits++;}game_audio_effect(&audio,SFX_HIT);
    if(!late_green_hp){late_green_dead=1;unsigned code=(unsigned)clamp((late_green_x-2605+5)/10,0,3);late_green_x=2605+10*(int)code;saved.gems=(saved.gems&~BAYOU_LATE_GREEN_POS)|BAYOU_LATE_GREEN_DEAD|(code<<28);bayou_save(slot,&saved);}
   }
  }else late_green_pose=6;
  int late_green_body=!late_green_dead&&!late_green_hurt&&iabs(px-late_green_x)<13&&(y>>8)>127;
  int late_green_hit=!late_green_dead&&!late_green_hurt&&late_green_clock>=35&&late_green_clock<44&&iabs(px-late_green_x)<31&&(y>>8)>113&&(px-late_green_x)*late_green_dir>=0;
  // Actual source ground stone thrower and independently animated
  // pink tentacle on this later foggy walkway. Source attack timing
  // fitted to observed cels/trajectory; same earlier native mechanics.
  if(walk_ogre_hurt)walk_ogre_hurt--;
  if(!walk_ogre_dead){
   int dist=iabs(px-walk_ogre_x);
   if(walk_zone&&dist<190&&(y>>8)>70)walk_ogre_clock=(walk_ogre_clock+1)%92;
   else if(!walk_rock)walk_ogre_clock=0;
   if(walk_zone&&dist<100&&dist>28&&!walk_ogre_hurt&&(t&1)==0&&walk_ogre_clock<35)
    walk_ogre_x=clamp(walk_ogre_x+(px<walk_ogre_x?-1:1),2767,2805);
   walk_ogre_pose=walk_ogre_clock>=35&&walk_ogre_clock<46?2:(walk_ogre_clock/12)&1;
   if(walk_ogre_hurt)walk_ogre_pose=walk_ogre_hurt>17&&((walk_ogre_hurt>>1)&1)?4:2;
   int blade=attack>0&&attack<=17&&(y>>8)>110&&iabs(px+face*19-walk_ogre_x)<32;
   int bolt=magic_age&&iabs((magic_x>>8)-walk_ogre_x)<27&&iabs((magic_y>>8)-121)<27;
   if(!walk_ogre_hurt&&(blade||bolt)){
    walk_ogre_hp--;walk_ogre_hits++;attack_hits++;walk_ogre_hurt=24;
    if(bolt){magic_age=0;magic_hits++;}
    walk_ogre_x=clamp(walk_ogre_x+face*5,2767,2805);game_audio_effect(&audio,SFX_HIT);
    if(walk_ogre_hp<=0){walk_ogre_dead=1;walk_ogre_death=18;walk_rock=0;
     saved.extra=(saved.extra&~BAYOU_EXTRA_OGRE_POS)|BAYOU_EXTRA_OGRE_DEAD|((unsigned)(walk_ogre_x-2760+1)<<3);bayou_save(slot,&saved);}
   }
   if(!walk_ogre_dead&&!walk_ogre_hurt&&walk_ogre_clock==35&&!walk_rock){walk_rock=1;walk_rock_vx=px<walk_ogre_x?-600:600;walk_rock_x=(walk_ogre_x+(walk_rock_vx<0?-14:14))*256;walk_rock_y=103*256;walk_rock_vy=-145;walk_rock_shots++;}
  }else if(walk_ogre_death){walk_ogre_pose=walk_ogre_death>12?4:3;walk_ogre_death--;}
  else walk_ogre_pose=3;
  if(walk_rock){walk_rock_x+=walk_rock_vx;walk_rock_y+=walk_rock_vy;walk_rock_vy+=12;if((walk_rock_y>>8)>158||(walk_rock_x>>8)<2600||(walk_rock_x>>8)>3055)walk_rock=0;}
  int walkrockhit=walk_rock&&iabs(px-(walk_rock_x>>8))<15&&(walk_rock_y>>8)>=(y>>8)-40&&(walk_rock_y>>8)<=(y>>8)+4;
  int walkogrebody=!walk_ogre_dead&&!walk_ogre_hurt&&iabs(px-walk_ogre_x)<19&&(y>>8)>119;
  if(!walk_tent_dead){
   walk_tent_pose=tent_cycle[(t/7)&15];
   if(attack>0&&attack<=17&&(y>>8)>106&&iabs(px+face*19-BAYOU_WALK_TENTACLE_X)<31){
    walk_tent_dead=1;walk_tent_hits++;attack_hits++;walk_tent_pose=6;saved.extra|=BAYOU_EXTRA_TENTACLE_DEAD;bayou_save(slot,&saved);game_audio_effect(&audio,SFX_HIT);
   }
  }else walk_tent_pose=6;
  int walktenthit=!walk_tent_dead&&walk_tent_pose>=1&&iabs(px-BAYOU_WALK_TENTACLE_X)<18&&(y>>8)>101;
  // The actual elevated source stone thrower remains above both boats.
  if(walk_zone&&px>=2880&&px<3045)high4_clock=(high4_clock+1)%92;
  else if(!high4_rock)high4_clock=0;
  high4_pose=high4_clock>=35&&high4_clock<45?2:((high4_clock/12)&1);
  if(high4_clock==35&&!high4_rock){high4_rock=1;high4_rock_x=(BAYOU_HIGH4_X-14)*256;high4_rock_y=20*256;high4_rock_vy=80;high4_shots++;}
  if(high4_rock){high4_rock_x-=600;high4_rock_y+=high4_rock_vy;high4_rock_vy+=42;if((high4_rock_y>>8)>158||(high4_rock_x>>8)<2800)high4_rock=0;}
  int high4hit=high4_rock&&iabs(px-(high4_rock_x>>8))<15&&(high4_rock_y>>8)>=(y>>8)-40&&(high4_rock_y>>8)<=(y>>8)+4;
  // Fourth skull and independently acting source ground thrower on the
  // next supported plank. Preserve their defeat state and corpse across reset.
  if(skull4_age)skull4_age--;
  if(!skull4_dead&&attack>0&&iabs(px+face*13-3436)<31&&(y>>8)>119){skull4_dead=1;skull4_age=100;skull4_hits++;attack_hits++;saved.extra|=BAYOU_EXTRA_SKULL4;bayou_save(slot,&saved);game_audio_effect(&audio,SFX_HIT);}
  int skull4body=!skull4_dead&&iabs(px-3436)<13&&(y>>8)>126&&attack==0;
  if(ogre5_hurt)ogre5_hurt--;
  if(!ogre5_dead){
   int dist=iabs(px-ogre5_x);
   if(dist<200&&(y>>8)>70)ogre5_clock=(ogre5_clock+1)%92;else if(!rock5)ogre5_clock=0;
   if(dist<100&&dist>28&&!ogre5_hurt&&(t&1)==0&&ogre5_clock<35)ogre5_x=clamp(ogre5_x+(px<ogre5_x?-1:1),3476,3532);
   ogre5_pose=ogre5_clock>=35&&ogre5_clock<46?2:(ogre5_clock/12)&1;
   if(ogre5_hurt)ogre5_pose=ogre5_hurt>17&&((ogre5_hurt>>1)&1)?4:2;
   int blade=attack>0&&attack<=17&&(y>>8)>108&&iabs(px+face*19-ogre5_x)<32;
   int bolt=magic_age&&iabs((magic_x>>8)-ogre5_x)<27&&iabs((magic_y>>8)-121)<27;
   if(!ogre5_hurt&&(blade||bolt)){ogre5_hp--;ogre5_hits++;attack_hits++;ogre5_hurt=24;if(bolt){magic_age=0;magic_hits++;}ogre5_x=clamp(ogre5_x+face*5,3476,3532);game_audio_effect(&audio,SFX_HIT);
    if(ogre5_hp<=0){ogre5_dead=1;ogre5_death=18;rock5=0;saved.extra=(saved.extra&~BAYOU_EXTRA_OGRE5_POS)|BAYOU_EXTRA_OGRE5|((unsigned)(ogre5_x-3476+1)<<13);bayou_save(slot,&saved);}}
   if(!ogre5_dead&&!ogre5_hurt&&ogre5_clock==35&&!rock5){rock5=1;rock5_vx=px<ogre5_x?-600:600;rock5_x=(ogre5_x+(rock5_vx<0?-14:14))*256;rock5_y=103*256;rock5_vy=-145;rock5_shots++;}
  }else if(ogre5_death){ogre5_pose=ogre5_death>12?4:3;ogre5_death--;}else ogre5_pose=3;
  if(rock5){rock5_x+=rock5_vx;rock5_y+=rock5_vy;rock5_vy+=12;if((rock5_y>>8)>158||(rock5_x>>8)<3300||(rock5_x>>8)>3720)rock5=0;}
  int rock5hit=rock5&&iabs(px-(rock5_x>>8))<15&&(rock5_y>>8)>=(y>>8)-40&&(rock5_y>>8)<=(y>>8)+4;
  int ogre5body=!ogre5_dead&&!ogre5_hurt&&iabs(px-ogre5_x)<19&&(y>>8)>119;
  if(whip5_hurt)whip5_hurt--;
  if(!whip5_dead){
   int dist=iabs(px-3671);if(dist<100&&(y>>8)>82){whip5_clock=(whip5_clock+1)%54;whip5_dir=px<3671?-1:1;}else whip5_clock=0;
   int p=whip5_clock<30?((t/8)&1):whip5_clock<35?2:whip5_clock<40?3:whip5_clock<44?5:6;if(whip5_hurt)p=7;whip5_pose=p+(whip5_dir>0?8:0);
   int blade=attack>0&&attack<=17&&(y>>8)>108&&iabs(px+face*19-3671)<30;
   int bolt=magic_age&&iabs((magic_x>>8)-3671)<24&&iabs((magic_y>>8)-123)<26;
   if(!whip5_hurt&&(blade||bolt)){whip5_hp--;whip5_hits++;whip5_hurt=26;attack_hits++;game_audio_effect(&audio,SFX_HIT);if(bolt){magic_age=0;magic_hits++;}if(whip5_hp<=0){whip5_dead=1;whip5_death=24;saved.extra|=BAYOU_EXTRA_WHIP5;bayou_save(slot,&saved);}}
  }else if(whip5_death){whip5_pose=whip5_death>12?7+(whip5_dir>0?8:0):-1;whip5_death--;}else whip5_pose=-1;
  int wd=iabs(px-3671),whip5body=!whip5_dead&&!whip5_hurt&&wd<13&&(y>>8)>126;
  int whip5hit=!whip5_dead&&!whip5_hurt&&whip5_clock>=35&&whip5_clock<44&&wd<43&&(px-3671)*whip5_dir>=0&&(y>>8)>110;
  // Actual distinct upper and lower green guards on the last bank. Same
  // source actor cels, independent patrol/attack/hurt and persistent corpse.
  int g6body=-1,g6attack=-1;
  for(int j=0;j<2;j++){
   int lo=j?4375:4350,hi=j?4460:4440,feet=j?145:by_platform_feet_at(BAYOU_FINAL_LEDGE,g6_x[j]);
   if(g6_hurt[j])g6_hurt[j]--;
   if(!g6_dead[j]){
    int dist=iabs(px-g6_x[j]),dy=iabs((y>>8)-feet);
    if(dist<108&&dy<43&&!grab){g6_clock[j]=(g6_clock[j]+1)%60;g6_dir[j]=px<g6_x[j]?-1:1;if(dist>31&&!g6_hurt[j]&&g6_clock[j]<31)g6_x[j]=clamp(g6_x[j]+g6_dir[j],lo,hi);}
    else g6_clock[j]=0;
    g6_pose[j]=g6_clock[j]<30?(g6_dir[j]<0?((t/8)&1?0:3):1+(t/8&1)):(g6_dir[j]<0?8:4);
    if(g6_hurt[j])g6_pose[j]=g6_dir[j]<0?3:7;
    int blade=!grab&&attack>0&&attack<=17&&dy<37&&iabs(px+face*19-g6_x[j])<30;
    int bolt=magic_age&&iabs((magic_x>>8)-g6_x[j])<24&&iabs((magic_y>>8)-(feet-23))<26;
    if(!g6_hurt[j]&&(blade||bolt)){g6_hp[j]--;g6_hits[j]++;g6_hurt[j]=24;attack_hits++;if(bolt){magic_age=0;magic_hits++;}game_audio_effect(&audio,SFX_HIT);
     if(!g6_hp[j]){g6_dead[j]=1;unsigned code=(unsigned)clamp((g6_x[j]-lo+6)/12,0,7);g6_x[j]=lo+12*(int)code;unsigned shift=j?29:26;saved.extra=(saved.extra&~(7u<<shift))|(j?BAYOU_EXTRA_LOWER6:BAYOU_EXTRA_UPPER6)|(code<<shift);bayou_save(slot,&saved);}}
    if(!g6_dead[j]&&!g6_hurt[j]&&!grab&&dy<23&&dist<13)g6body=j;
    if(!g6_dead[j]&&!g6_hurt[j]&&!grab&&dy<29&&g6_clock[j]>=35&&g6_clock[j]<44&&dist<32&&(px-g6_x[j])*g6_dir[j]>=0)g6attack=j;
   }else g6_pose[j]=6;
  }
  // Final source cage is stationary behind the stone thrower. The body
  // stays at that source anchor, while its thrown stone moves independently.
  if(final_hurt)final_hurt--;
  if(!final_dead){
   int dist=iabs(px-4716);if(dist<190&&(y>>8)>70)final_clock=(final_clock+1)%92;else if(!final_rock)final_clock=0;
   final_pose=final_clock>=35&&final_clock<46?2:(final_clock/12)&1;if(final_hurt)final_pose=final_hurt>17&&((final_hurt>>1)&1)?4:2;
   int blade=attack>0&&attack<=17&&(y>>8)>108&&iabs(px+face*19-4716)<32;
   int bolt=magic_age&&iabs((magic_x>>8)-4716)<27&&iabs((magic_y>>8)-121)<27;
   if(!final_hurt&&(blade||bolt)){final_hp--;final_hits++;attack_hits++;final_hurt=24;if(bolt){magic_age=0;magic_hits++;}game_audio_effect(&audio,SFX_HIT);
    if(!final_hp){final_dead=1;final_death=18;final_rock=0;saved.extra|=BAYOU_EXTRA_FINAL_OGRE;bayou_save(slot,&saved);}}
   if(!final_dead&&!final_hurt&&final_clock==35&&!final_rock){final_rock=1;final_rvx=px<4716?-600:600;final_rx=(4716+(final_rvx<0?-14:14))*256;final_ry=103*256;final_rvy=-145;final_shots++;}
  }else if(final_death){final_pose=final_death>12?4:3;final_death--;}else final_pose=3;
  if(final_rock){final_rx+=final_rvx;final_ry+=final_rvy;final_rvy+=12;if((final_ry>>8)>158||(final_rx>>8)<4500||(final_rx>>8)>4860)final_rock=0;}
  int finalrockhit=final_rock&&iabs(px-(final_rx>>8))<15&&(final_ry>>8)>=(y>>8)-40&&(final_ry>>8)<=(y>>8)+4;
  int finalbody=!final_dead&&!final_hurt&&iabs(px-4716)<19&&(y>>8)>119;
  int rock2hit=rock2_active&&iabs(px-(rock2_x>>8))<15&&(rock2_y>>8)>=(y>>8)-40&&(rock2_y>>8)<=(y>>8)+4;
  int greenbody=!green_defeated&&!green_hurt&&iabs(px-green_x)<13&&(y>>8)>125;
  int greenhit=!green_defeated&&!green_hurt&&green_clock>=35&&green_clock<44&&iabs(px-green_x)<31&&(y>>8)>113&&(px-green_x)*green_dir>=0;
  int rockhit=rock_active&&iabs(px-(rock_x>>8))<15&&(rock_y>>8)>=(y>>8)-40&&(rock_y>>8)<=(y>>8)+4;
  int whiphit=!guard_defeated&&!guard_hurt&&guard_clock>=36&&guard_clock<42&&px<560&&px>514&&(y>>8)>111;
  int guardbody=!guard_defeated&&!guard_hurt&&iabs(px-560)<13&&(y>>8)>127;
  int tenthit=!tent_defeated&&tentpose>=1&&iabs((x>>8)-418)<18&&(y>>8)>101;
  int creaturehit=!creature_defeated&&iabs((x>>8)-enemy_x)<17&&(y>>8)>126;
  if(!invuln&&(tenthit||creaturehit||whiphit||guardbody||rockhit||greenbody||greenhit||rock2hit||rafthit>=0||bathit||rock3hit||ogre3body||highbody||highwhip||latebody||latewhip||lowerbody||late_green_body||late_green_hit||walkogrebody||walkrockhit||walktenthit||high4hit||skull4body||ogre5body||rock5hit||whip5body||whip5hit||g6body>=0||g6attack>=0||finalrockhit||finalbody)){
   if(whiphit||guardbody)guard_wounds++;
   if(rockhit){rock_hits++;rock_active=0;}
   if(rock2hit){rock2_hits++;rock2_active=0;}
   if(greenbody||greenhit)green_wounds++;
   if(rafthit>=0)raft_wounds[rafthit]++;
   if(bathit)bat_wounds++;
   if(rock3hit){rock3_hits++;rock3_active=0;}
   if(ogre3body)ogre3_wounds++;
   if(highbody||highwhip)high_wounds++;
   if(latebody||latewhip)late_wounds++;
   if(lowerbody)lower_wounds++;
   if(late_green_body||late_green_hit)late_green_wounds++;
   if(walkogrebody)walk_ogre_wounds++;
   if(walktenthit)walk_tent_wounds++;
   if(walkrockhit){walk_rock_hits++;walk_rock=0;}if(high4hit){high4_hits++;high4_rock=0;}
   if(skull4body)skull4_wounds++;
   if(ogre5body)ogre5_wounds++;
   if(rock5hit){rock5_hits++;rock5=0;}
   if(whip5body||whip5hit)whip5_wounds++;
   if(g6body>=0)g6_wounds[g6body]++;
   if(g6attack>=0&&g6attack!=g6body)g6_wounds[g6attack]++;
   if(finalbody)final_wounds++;
   if(finalrockhit){final_rockhits++;final_rock=0;}
   int hazard=finalbody?4716:finalrockhit?(final_rx>>8):g6body>=0?g6_x[g6body]:g6attack>=0?g6_x[g6attack]:skull4body?3436:ogre5body?ogre5_x:rock5hit?(rock5_x>>8):(whip5body||whip5hit)?3671:walkogrebody?walk_ogre_x:walkrockhit?(walk_rock_x>>8):walktenthit?BAYOU_WALK_TENTACLE_X:high4hit?(high4_rock_x>>8):(latebody||latewhip)?BAYOU_LATE_GUARD_X:lowerbody?BAYOU_LOWER_SKULL_X:(late_green_body||late_green_hit)?late_green_x:(highbody||highwhip)?1662:ogre3body?ogre3_x:rock3hit?(rock3_x>>8):bathit?bat_x:rafthit>=0?raft_x[rafthit]:rock2hit?(rock2_x>>8):(greenbody||greenhit)?green_x:rockhit?(rock_x>>8):(whiphit||guardbody)?560:tenthit?418:enemy_x;
   hits++;health=clamp(health-1,0,5);hit_age=24;heart_age=160;invuln=56;ground=0;climb=0;rope=0;grab=pull=0;rope_cool=24;vy=-600;attack=0;
   // Moving stone transfers its leftward motion, independent of facing.
   // Stationary contacts push away from the actual enemy/root.
   knock_vx=((rockhit||rock2hit||rock3hit)?-1:(px<hazard?-1:1))*396;game_audio_effect(&audio,SFX_HIT);
   if(health<=0){
    deaths++;if(lives>0)lives--;life_phase=1;life_age=0;death_cause=1;life_hud=130;
    bayou_sync_life(&saved,health,lives,1,deaths,falls);bayou_save(slot,&saved);goto render_bayou;
   }
   bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);
  }
  if(rope_skull_age)rope_skull_age--;
  if(!rope_skull_dead&&attack>0&&iabs(px-2014)<35&&iabs((y>>8)+10)<25){
   rope_skull_dead=1;rope_skull_age=70;rope_skull_hits++;attack_hits++;saved.lifecycle|=BAYOU_SKULL_DEAD;bayou_save(slot,&saved);game_audio_effect(&audio,SFX_HIT);
  }
  if(!rope_skull_dead&&!invuln&&iabs(px-2014)<12&&iabs((y>>8)+10)<12&&attack==0){
   hits++;health=clamp(health-1,0,5);hit_age=24;heart_age=160;invuln=56;ground=0;rope=0;rope_cool=24;vy=-600;knock_vx=(px<2014?-396:396);game_audio_effect(&audio,SFX_HIT);
   if(!health){deaths++;if(lives>0)lives--;life_phase=1;life_age=0;death_cause=1;life_hud=130;}
   bayou_sync_life(&saved,health,lives,life_phase!=0,deaths,falls);bayou_save(slot,&saved);
  }
  // Same real source flying humanoid reappears after the branch
  // skull defeat. It owns separate flight, contact and retreat state.
  if(!fly2_retired&&rope_skull_dead&&(platform==BAYOU_BRANCH||fly2_active)){
   if(!fly2_active){fly2_active=1;fly2_age=0;fly2_x=2126;fly2_y=-24;}
   fly2_age++;int fp=fly2_age%240;
   if(fp>=144&&fp<196&&iabs(px-2040)<85){
    fly2_x=approach(fly2_x,clamp(px+10,2000,2055),3);fly2_y=approach(fly2_y,(y>>8)-24,2);
    fly2_dir=-1;fly2_pose=6;
   }else{
    fly2_x+=fly2_dir*2;
    if(fly2_x<2085){fly2_x=2085;fly2_dir=1;}if(fly2_x>2165){fly2_x=2165;fly2_dir=-1;}
    int wave=fp%48;fly2_y=-27+(wave<24?wave:48-wave)/3;
    fly2_pose=fly2_dir<0?(t/6)%3:3+(t/6)%2;
   }
   int touched=(iabs(px-fly2_x)<16&&iabs((y>>8)-24-fly2_y)<22);
   int blade=attack>0&&iabs(px+face*17-fly2_x)<28&&iabs((y>>8)-24-fly2_y)<30;
   int bolt=magic_age&&iabs((magic_x>>8)-fly2_x)<(magic_size>=4?28:20)&&iabs((magic_y>>8)-fly2_y)<(magic_size>=4?28:20);
   if(blade||bolt){
    fly2_retired=1;fly2_retreat=1;fly2_hits++;attack_hits++;saved.gems|=BAYOU_FLY2_RETREATED;bayou_save(slot,&saved);
    if(bolt){magic_age=0;magic_hits++;}game_audio_effect(&audio,SFX_HIT);
   }else if(touched&&!invuln&&!life_phase){
    fly2_wounds++;hits++;health=clamp(health-1,0,5);hit_age=24;heart_age=160;invuln=56;ground=0;rope=0;rope_cool=24;vy=-600;attack=0;magic_hold=magic_charging=0;
    knock_vx=(px<fly2_x?-396:396);game_audio_effect(&audio,SFX_HIT);
    if(!health){deaths++;if(lives>0)lives--;life_phase=1;life_age=0;death_cause=1;life_hud=130;}
    bayou_sync_life(&saved,health,lives,life_phase!=0,deaths,falls);bayou_save(slot,&saved);
   }
  }else if(fly2_retreat&&fly2_retreat<36){
   fly2_retreat++;fly2_x+=4;fly2_y=approach(fly2_y,-36,1);fly2_pose=fly2_retreat<14?5:3+((t/6)&1);
  }else fly2_pose=-1;
  if(magic_age){magic_x+=magic_vx;magic_y+=magic_vy;if(++magic_age>100||(magic_x>>8)>BAYOU_X_MAX+160||(magic_x>>8)<1740||(magic_y>>8)<-145||(magic_y>>8)>140)magic_age=0;}
  if(ground&&!was_ground){land_age=5;game_audio_effect(&audio,SFX_LAND);}
  // Source victory occurs after the final thrower falls and Sia reaches
  // the actual right bank. The recorded gem count is not a clear gate.
  if(!life_phase&&final_dead&&ground&&platform==BAYOU_FINAL_BANK&&(x>>8)>=4788){
   saved.meta|=BAYOU_META_CLEAR;bayou_sync_life(&saved,health,lives,0,deaths,falls);bayou_save(slot,&saved);
   clear_age=1;attack=0;knock_vx=0;invuln=0;hit_age=0;face=1;dir=0;
  }
render_bayou:
  if(land_age>0)land_age--;
  int rope_region=rope_zone||rope||platform==BAYOU_BRANCH;
  int wantcy=vertical_active?(rope==2?-110:rope==1?-117:walk_zone?clamp((y>>8)-103,-56,0):late_zone?clamp((y>>8)-103,-144,0):rope2_zone?clamp((y>>8)-100,-144,-90):rope_region?clamp((y>>8)-107,-144,-109):clamp((y>>8)-147,-96,0)):0;
  if(rope_region&&!rope&&!ground&&((y>>8)>12)&&!late_zone)wantcy=clamp((y>>8)-147,-144,0);
  // Source ascent pans deliberately; on descent/falling the camera
  // tracks faster and keeps a grounded player visible at the bottom,
  // rather than leaving Sia's feet offscreen while it catches up.
  if(grab)wantcy=clamp(by_platform_feet_at(grab,x>>8)-103,-56,0);
  cy=approach(cy,wantcy,wantcy>cy?3:1);
  if(!life_phase&&(y>>8)-cy>153)cy=clamp((y>>8)-153,rope_region?-144:-96,0);
  int wantcx=clamp((x>>8)-(vertical_active&&!climb&&!rope&&face<0?145:75),0,BAYOU_CAM_MAX)&~3;
  if(!rope_region)wantcx=clamp(wantcx,0,1628);else if(!rope2_zone)wantcx=clamp(wantcx,0,1940);else if(!late_zone)wantcx=clamp(wantcx,0,2220);else if(!walk_zone)wantcx=clamp(wantcx,0,2520);
  if(cy<0)wantcx=clamp(wantcx,1480,BAYOU_CAM_MAX);
  cx=approach(cx,wantcx,vertical_active?4:8);cx&=~3;
  if(cy<0&&cx<1480)cx=1480;
  owl_x=approach(owl_x,clamp((x>>8)+(walk_zone?25:-32),19,BAYOU_X_MAX-15),3);
  owl_y=approach(owl_y,walk_zone?cy+16+(int)((t/12)%6):rope_region?cy-65:vertical_active?clamp((y>>8)-95,cy+15,cy+80):clamp((y>>8)-82,37,77),2);
  obj_begin();front^=1;
  u16 draw_begin=timer[0], draw_line=REG_VCOUNT;
  bayou_draw(cx,cy,front,t,tentpose,creature_defeated?-1:(int)((t/6)%4),enemy_x-455,0,guard_pose,cx>1800?fly2_pose:fly_pose,cx>1800?fly2_x:fly_x,cx>1800?fly2_y:fly_y,ogre_pose,rock_active?rock_x>>8:-1,rock_y>>8,skull_age,(source_retry?(life_age>=30&&life_age<150&&lives!=2?lives:-1):life_hud?lives:-1),green_pose,green_x,ogre2_pose,rock2_active?rock2_x>>8:-1,rock2_y>>8,raft_pose[0],raft_x[0],raft_pose[1],raft_x[1],bat_pose,bat_x,bat_y,-1,ogre3_pose,rock3_active?rock3_x>>8:-1,rock3_y>>8,ogre3_x,raft_left,high_guard_pose);
  if(cx>2200){
   volatile u16*target=VRAM+(front?0x5000:0);
   if(late_pose>=0)by_sparse(target,bayou_upper_guard_v37,bayou_upper_guard_v37_runs,bayou_upper_guard_v37_offs,104,80,late_pose,BAYOU_LATE_GUARD_X-52-cx,31-69-cy);
   by_sparse(target,bayou_green_guard,bayou_green_guard_runs,bayou_green_guard_offs,88,64,late_green_pose,late_green_x-44-cx,145-59-cy);
  }
  if(cx>2500){
   volatile u16*target=VRAM+(front?0x5000:0);
   by_sparse_fast(target,bayou_ogre_ground_v36,bayou_ogre_ground_v36_runs,bayou_ogre_ground_v36_offs,72,70,walk_ogre_pose,walk_ogre_x-36-cx,145-60-cy);
   by_sparse_fast(target,bayou_tentacle,bayou_tentacle_runs,bayou_tentacle_offs,65,80,walk_tent_pose,BAYOU_WALK_TENTACLE_X-42-cx,76-cy);
   if(walk_rock)by_sparse_fast(target,bayou_rock,bayou_rock_runs,bayou_rock_offs,13,13,0,(walk_rock_x>>8)-6-cx,(walk_rock_y>>8)-6-cy);
   by_sparse_fast(target,bayou_ogre,bayou_ogre_runs,bayou_ogre_offs,72,70,high4_pose,BAYOU_HIGH4_X-36-cx,48-60-cy);
   if(high4_rock)by_sparse_fast(target,bayou_rock,bayou_rock_runs,bayou_rock_offs,13,13,0,(high4_rock_x>>8)-6-cx,(high4_rock_y>>8)-6-cy);
   by_sparse_fast(target,bayou_boats_v41,bayou_boats_v41_runs,bayou_boats_v41_offs,50,28,(t/12)%3,2922-cx,132-cy);
   by_sparse_fast(target,bayou_boats_v41,bayou_boats_v41_runs,bayou_boats_v41_offs,50,28,3,3005-cx,132-cy);
   by_sparse_fast(target,bayou_raft_v36,bayou_raft_v36_runs,bayou_raft_v36_offs,48,20,(t/12)%3,raft3_left-cx,140-cy);
   by_sparse_fast(target,bayou_lily_v42,bayou_lily_v42_runs,bayou_lily_v42_offs,60,28,(t/10)&1,3262-cx,132-cy);
  }
  if(cx>3200){volatile u16*target=VRAM+(front?0x5000:0);
   by_sparse_fast(target,bayou_ogre_ground_v36,bayou_ogre_ground_v36_runs,bayou_ogre_ground_v36_offs,72,70,ogre5_pose,ogre5_x-36-cx,145-60-cy);
   if(rock5)by_sparse_fast(target,bayou_rock,bayou_rock_runs,bayou_rock_offs,13,13,0,(rock5_x>>8)-6-cx,(rock5_y>>8)-6-cy);
   if(whip5_pose>=0)by_sparse_fast(target,bayou_upper_guard_v37,bayou_upper_guard_v37_runs,bayou_upper_guard_v37_offs,104,80,whip5_pose,3671-52-cx,145-69-cy);
   by_sparse_fast(target,bayou_lily_v42,bayou_lily_v42_runs,bayou_lily_v42_offs,60,28,(t/10)&1,3782-cx,132-cy);
  }
  if(cx>3600){volatile u16*target=VRAM+(front?0x5000:0);
   by_sparse_fast(target,bayou_lily_v42,bayou_lily_v42_runs,bayou_lily_v42_offs,60,28,(t/10+1)&1,3886-cx,132-cy);
   by_sparse_fast(target,bayou_lily_v42,bayou_lily_v42_runs,bayou_lily_v42_offs,60,28,(t/10)&1,3970-cx,132-cy);
   by_sparse_fast(target,bayou_raft_v36,bayou_raft_v36_runs,bayou_raft_v36_offs,48,20,(t/12)%3,4079-cx,140-cy);
   by_sparse_fast(target,bayou_lily_v42,bayou_lily_v42_runs,bayou_lily_v42_offs,60,28,(t/10+1)&1,4182-cx,132-cy);
   by_sparse_fast(target,bayou_lily_v42,bayou_lily_v42_runs,bayou_lily_v42_offs,60,28,(t/10)&1,4270-cx,132-cy);
   by_sparse_fast(target,bayou_green_guard,bayou_green_guard_runs,bayou_green_guard_offs,88,64,g6_pose[0],g6_x[0]-44-cx,by_platform_feet_at(BAYOU_FINAL_LEDGE,g6_x[0])-59-cy);
   by_sparse_fast(target,bayou_green_guard,bayou_green_guard_runs,bayou_green_guard_offs,88,64,g6_pose[1],g6_x[1]-44-cx,145-59-cy);
   by_sparse_fast(target,bayou_ogre_ground_v36,bayou_ogre_ground_v36_runs,bayou_ogre_ground_v36_offs,72,70,final_pose,4716-36-cx,145-60-cy);
   if(final_rock)by_sparse_fast(target,bayou_rock,bayou_rock_runs,bayou_rock_offs,13,13,0,(final_rx>>8)-6-cx,(final_ry>>8)-6-cy);
  }
  u16 draw_end=timer[0],end_line=REG_VCOUNT;u32 dt=(u16)(draw_end-draw_begin);
  if(dt>draw_max)draw_max=dt;
  px=x>>8;int py=y>>8;
  hurt_pose=0;climb_pose=0;rope_pose=0;
  // Source hit at F606/F609 flashes white, then source Sia recoil cels.
  // Invulnerability flickers independently of the actual motion/HP.
  if(clear_age){if(clear_age<8)obj_quad(0,70,split_victorystart,px,py,0,cx,cy);else {obj_show(0,&by_victory45_obj,px,py,0,0,cx,cy);obj_clear_parts(70);}}
  else if(life_phase==1&&death_cause==2){obj_hide(0);obj_clear_parts(70);hurt_pose=5;}
  else if(life_phase==1||hit_age>0){
   int hp_age=life_phase==1?24-life_age:hit_age;
   int flash_pose=hp_age>=18&&((hp_age>>1)&1);
   const ObjPose*const*parts=hp_age>=15?(flash_pose?split_flash_hurta:split_hurta):(flash_pose?split_flash_hurtb:split_hurtb);
   obj_quad(0,70,parts,px,py,face<0,cx,cy);hurt_pose=flash_pose?3:hp_age>=15?1:2;
  }else if(invuln>0&&((invuln>>2)&1)){obj_hide(0);obj_clear_parts(70);hurt_pose=4;}
  else if(rope){
   rope_pose=(rope_dist/8)&1;const ObjPose*hang=rope_pose?&ropehang1_obj:&ropehang0_obj;
   obj_show(0,hang,px,py,face<0,0,cx,cy);obj_clear_parts(70);
  }
  else if(grab){const ObjPose*cl=pull>=8?&by_pull45b_obj:pull>0?&by_pull45a_obj:&by_hang45_obj;obj_show(0,cl,px,py,face<0,0,cx,cy);obj_clear_parts(70);climb_pose=pull>=8?9:pull>0?8:7;}
  else if(climb){
   int d=py-BAYOU_LADDER_TOP;const ObjPose*cl;
   if(d<9){cl=&climbtopc_obj;climb_pose=6;}
   else if(d<19){cl=&climbtopb_obj;climb_pose=5;}
   else if(d<29){cl=&climbtopa_obj;climb_pose=4;}
   else {int ph=(iabs(py)/5)&3;cl=ph==0?&climba_obj:ph==2?&climbc_obj:&climbb_obj;climb_pose=ph==0?1:ph==2?3:2;}
   obj_show(0,cl,px,py,0,0,cx,cy);obj_clear_parts(70);
  }
  else if(magic_charging&&ground){obj_show(0,&charge_obj,px,py,face<0,0,cx,cy);obj_clear_parts(70);}
  else if(attack>17)obj_quad(0,70,split_swordwind,px,py,face<0,cx,cy);
  else if(attack>0)obj_quad(0,70,split_attack,px,py,face<0,cx,cy);
  else if(!ground)obj_quad(0,70,vy<0?split_jump:split_jumpb,px,py,face<0,cx,cy);
  else if(land_age)obj_quad(0,70,split_landpose,px,py,face<0,cx,cy);
  else {const ObjPose*s=dir?(t/5%3==0?&walka_obj:t/5%3==1?&walkb_obj:&walkc_obj):&idle_obj;obj_show(0,s,px,py,face<0,0,cx,cy);obj_clear_parts(70);}
  // Source heart uses the actual bright red OBJ palette, not the forest palette.
  if(!source_retry&&(heart_age||life_phase))obj_show(1,bayou_heart_poses[clamp(health,0,5)],212,137,0,0,0,0);else obj_hide(1);
  int num=optional!=0;
  for(unsigned j=0;j<BAYOU_GEM_COUNT;j++){if(saved.gems&(1u<<j)){num++;obj_hide(4+j);}else obj_show(4+j,&gem_obj,bgemx[j],bgemy[j],0,0,cx,cy);}
  if(!world_heart)obj_show(29,&heartitem_obj,3155,97,0,0,cx,cy);else obj_hide(29);
  if(!blue2)obj_show(33,bayou_blue_poses[(t/6)&3],3445,100,0,0,cx,cy);else obj_hide(33);
  // The actual source recording ends at 24 collected gems yet still
  // shows a green gem above the next board. Preview that observed gem;
  // it is not counted until the upper route is implemented.
  if(!optional)obj_show(34,&gem_obj,4247,18,0,0,cx,cy);else obj_hide(34);
  if(!world_heart2)obj_show(35,&heartitem_obj,4052,102,0,0,cx,cy);else obj_hide(35);
  if(num&&!source_retry){obj_show(2,&hudgem_obj,95,14,0,0,0,0);const ObjPose*d=by_digit[num];obj_show(3,d,121,27,0,0,0,0);}else{obj_hide(2);obj_hide(3);}
  if(source_retry&&lives==2&&life_age>=30&&life_age<150)obj_show(2,&by_retry_life2_obj,3,3,0,0,0,0);
  if(reward20_age&&lives==3)obj_show(55,&bayou_life3_obj,3,3,0,0,0,0);else obj_hide(55);
  if(!skull4_dead){const ObjPose*sp=(t/12)%3==0?&lower40_skull0_obj:(t/12)%3==1?&lower40_skull1_obj:&lower40_skull2_obj;obj_show(53,sp,3436,145,0,0,cx,cy);}
  else if(skull4_age>82)obj_show(53,skull4_age>91?&lower40_skulldie0_obj:&lower40_skulldie1_obj,3436,145,0,0,cx,cy);else obj_hide(53);
  if(skull4_age)obj_show(54,&bayou_hudskull4_obj,196,14,0,0,0,0);else obj_hide(54);
  if(whip5_dead&&whip5_pose<0)obj_show(56,&bayou_guard40_corpse_obj,3687,145,0,0,cx,cy);else obj_hide(56);
  if(!energy_picked)obj_show(40,bayou_blue_poses[(t/6)&3],1325,115+((int)((t/6)&3)-1),0,0,cx,cy);else obj_hide(40);
  if(magic_hud)obj_show(41,magic_spent?&bayou_chargehud1_obj:&bayou_chargehud0_obj,2,130,0,0,0,0);
  else if(energy)obj_show(41,magic_spent?&bayou_chargehud1_obj:&bayou_energy_obj,2,130,0,0,0,0);else obj_hide(41);
  if(magic_age||magic_charging){
   const ObjPose*const balls[6]={&bayou_charge0_obj,&bayou_charge1_obj,&bayou_charge2_obj,&bayou_charge3_obj,&bayou_charge4_obj,&bayou_charge5_obj};
   int phase=magic_age?magic_size:magic_spent?0:magic_hold<32?0:magic_hold<44?1:magic_hold<90?2:4;
   if(phase>=2)phase+=(t/5)&1;
   obj_show(45,balls[phase],magic_age?magic_x>>8:px+face*22,magic_age?magic_y>>8:py-26,0,0,cx,cy);
  }else obj_hide(45);
  if(!high_heart)obj_show(42,&heartitem_obj,1634,23+((t/8)&1),0,0,cx,cy);else obj_hide(42);
  if(!rope_skull_dead){const ObjPose*sp=(t/12)%3==0?&ropeskull0_obj:(t/12)%3==1?&ropeskull1_obj:&ropeskull2_obj;obj_show(43,sp,2014,-10,0,0,cx,cy);}else if(rope_skull_age>52){obj_show(43,rope_skull_age>61?&ropeskulldie0_obj:&ropeskulldie1_obj,2014,-10,0,0,cx,cy);}else obj_hide(43);
  if(rope_skull_age)obj_show(44,&ropehud2_obj,196,14,0,0,0,0);else obj_hide(44);
  if(statue_active){obj_show(48,&bayou_statue40_obj,BAYOU_STATUE_X,by_platform_feet_at(BAYOU_SLOPE_BOARD,BAYOU_STATUE_X),0,0,cx,cy);obj_show(52,&bayou_statue40_hand_obj,BAYOU_STATUE_X,by_platform_feet_at(BAYOU_SLOPE_BOARD,BAYOU_STATUE_X),0,0,cx,cy);}
  else {obj_show(48,(t/7)&1?&bayou_spark40_0_obj:&bayou_spark40_1_obj,BAYOU_STATUE_X,-10,0,0,cx,cy);obj_hide(52);}
  if(late_dead&&late_pose<0)obj_show(51,&bayou_guard40_corpse_obj,2494,31,0,0,cx,cy);else obj_hide(51);
  if(!lower_dead){const ObjPose*sp=(t/12)%3==0?&lower40_skull0_obj:(t/12)%3==1?&lower40_skull1_obj:&lower40_skull2_obj;obj_show(49,sp,BAYOU_LOWER_SKULL_X,96,0,0,cx,cy);}
  else if(lower_age>52)obj_show(49,lower_age>61?&lower40_skulldie0_obj:&lower40_skulldie1_obj,BAYOU_LOWER_SKULL_X,96,0,0,cx,cy);else obj_hide(49);
  if(lower_age)obj_show(50,&bayou_hudskull3_obj,196,14,0,0,0,0);else obj_hide(50);
  int pose=t/6%3;
  if(pose==0){obj_show(47,&owluptop_obj,owl_x,owl_y,0,0,cx,cy);obj_show(62,&owlupbottom_obj,owl_x,owl_y,0,0,cx,cy);}
  else if(pose==1){obj_show(47,&owlfold_obj,owl_x,owl_y,0,0,cx,cy);obj_hide(62);}
  else{obj_show(47,&owldowntop_obj,owl_x,owl_y,0,0,cx,cy);obj_show(62,&owldownbottom_obj,owl_x,owl_y,0,0,cx,cy);}
  obj_end(climb_pose,front,statue_flash?bayou_statue_brightness(statue_flash):0,0,0);if(fade){BLDCNT=0x00FF;BLDY=fade;}game_audio_flush(&audio);game_audio_debug(&audio);
  debug->magic=0x53494132;debug->screen=14;debug->tick=t;debug->x=px;debug->y=py;debug->grounded=ground;debug->gem=num;debug->face=face;debug->attack=attack;
  q[0]=0x42594F32u;q[1]=platform;q[2]=saved.platform;q[3]=saved.gems&BAYOU_GEM_MASK;q[4]=falls;q[5]=saved.seq;q[6]=ground?by_platform_feet_at(platform,px):999;q[7]=saved.dialogue;q[8]=ox;q[9]=cx;q[10]=cx/2;q[11]=health;q[12]=tentpose;q[13]=enemy_x;q[14]=hits;q[15]=attack_hits;q[16]=tent_defeated;q[17]=creature_defeated;q[18]=(t/8)&3;
  u16 now=timer[0];u32 gap=(u16)(now-last_timer);last_timer=now;if(t&&gap>gap_max)gap_max=gap;
  q[19]=dt;q[20]=draw_max;q[21]=draw_line;q[22]=end_line;q[23]=gap_max;
  q[24]=guard_defeated;q[25]=guard_hp;q[26]=guard_pose;q[27]=guard_hits;q[28]=guard_wounds;q[29]=fly_x;q[30]=fly_y;q[31]=(u32)fly_pose;
  q[32]=ogre_pose;q[33]=rock_active;q[34]=rock_x>>8;q[35]=rock_y>>8;q[36]=rock_shots;q[37]=rock_hits;q[38]=skull_age;
  q[39]=lives;q[40]=life_phase;q[41]=deaths;q[42]=hurt_pose;q[43]=(lives==0);q[44]=heart_age;q[45]=death_cause;q[46]=fade;q[47]=invuln;
  q[48]=green_defeated;q[49]=green_hp;q[50]=green_pose;q[51]=green_x;q[52]=green_hits;q[53]=green_wounds;q[54]=ogre2_pose;q[55]=rock2_active;q[56]=rock2_x>>8;q[57]=rock2_y>>8;q[58]=rock2_shots;q[59]=rock2_hits;
  for(int j=0;j<2;j++){q[60+j*6]=raft_dead[j];q[61+j*6]=raft_hp[j];q[62+j*6]=raft_x[j];q[63+j*6]=raft_pose[j];q[64+j*6]=raft_hits[j];q[65+j*6]=raft_wounds[j];}
  q[72]=bat_defeated;q[73]=bat_pose;q[74]=bat_x;q[75]=bat_y;q[76]=bat_hits;q[77]=bat_wounds;q[78]=energy_picked;q[79]=energy;q[80]=ogre3_pose;q[81]=rock3_active;q[82]=rock3_x>>8;q[83]=rock3_y>>8;q[84]=rock3_shots;q[85]=rock3_hits;
  q[86]=ogre3_dead;q[87]=ogre3_hp;q[88]=ogre3_x;q[89]=ogre3_strikes;q[90]=ogre3_wounds;q[91]=ogre3_death;q[92]=raft_left;q[93]=raft_carry;q[94]=high_guard_pose;
  q[95]=climb;q[96]=climb_pose;q[97]=(u32)cy;q[98]=climb_catches;q[99]=climb_tops;q[100]=climb_releases;q[101]=high_dead;q[102]=high_hp;q[103]=high_hits;q[104]=high_wounds;q[105]=high_heart;q[106]=heart_healed;q[107]=vertical_active;q[110]=rope;q[111]=rope_pose;q[112]=rope_catches;q[113]=rope_releases;q[114]=rope_dist;q[115]=rope_skull_dead;q[116]=rope_skull_hits;q[117]=rope_skull_age;q[118]=fly2_retired;q[119]=fly2_pose;q[120]=fly2_x;q[121]=fly2_y;q[122]=fly2_hits;q[123]=fly2_wounds;q[124]=magic_hold;q[125]=magic_charging;q[126]=magic_age;q[127]=magic_size;q[128]=magic_shots;q[129]=magic_hits;q[130]=magic_spent;q[131]=magic_hud;q[132]=magic_x>>8;q[133]=magic_y>>8;q[134]=rope2_zone;q[135]=rope2_catches;q[136]=rope2_releases;q[137]=late_zone;q[138]=statue_active;q[139]=statue_delay;q[140]=statue_flash;q[141]=statue_uses;q[142]=late_dead;q[143]=late_hp;q[144]=late_hits;q[145]=late_wounds;q[146]=lower_dead;q[147]=lower_hits;q[148]=lower_wounds;q[149]=late_green_dead;q[150]=late_green_hp;q[151]=late_green_hits;q[152]=late_green_wounds;q[153]=late_green_x;q[154]=walk_zone;q[155]=walk_ogre_dead;q[156]=walk_ogre_hp;q[157]=walk_ogre_hits;q[158]=walk_ogre_wounds;q[159]=walk_rock_shots;q[160]=walk_rock_hits;q[161]=walk_tent_dead;q[162]=walk_tent_hits;q[163]=walk_tent_wounds;q[164]=high4_shots;q[165]=high4_hits;q[166]=saved.extra;q[167]=walk_ogre_x;q[168]=source_retry;q[169]=life_age;q[170]=raft3_left;q[171]=raft3_carry;q[172]=world_heart;q[173]=skull4_dead;q[174]=skull4_hits;q[175]=skull4_wounds;q[176]=blue2;q[177]=ogre5_dead;q[178]=ogre5_hp;q[179]=ogre5_hits;q[180]=ogre5_wounds;q[181]=rock5_shots;q[182]=rock5_hits;q[183]=whip5_dead;q[184]=whip5_hp;q[185]=whip5_hits;q[186]=whip5_wounds;q[187]=reward20_age;q[188]=ogre5_x;q[189]=world_heart2;q[190]=grab;q[191]=pull;q[192]=grab_catches;q[193]=grab_tops;q[194]=grab_releases;q[195]=optional;q[196]=g6_dead[0];q[197]=g6_dead[1];q[198]=g6_hp[0];q[199]=g6_hp[1];q[200]=g6_x[0];q[201]=g6_x[1];q[202]=g6_hits[0];q[203]=g6_hits[1];q[204]=g6_wounds[0];q[205]=g6_wounds[1];q[206]=final_dead;q[207]=final_hp;q[208]=final_hits;q[209]=final_wounds;q[210]=final_shots;q[211]=final_rockhits;q[212]=clear_age;q[220]=saved.active_frames;q[219]=(saved.meta&BAYOU_META_PARTIAL)!=0;q[221]=saved.seq;q[222]=(saved.meta&BAYOU_META_CLEAR)!=0;
 }
}
