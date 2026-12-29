/* Lady Sia 2 native GBA, source-derived title/intro and independently playable
   bridge route. Unknown engine details are inferred, not asserted original. */
#include "assets.h"
#include "obj_assets.h"
#include "split_assets.h"
#include "dialogue_windows.h"
#include "intro.h"
#include "bridge.h"
#include "menu.h"
#include "game_audio.h"
#define REG_DISPCNT (*(volatile u16*)0x04000000)
#define REG_WINOUT (*(volatile u16*)0x0400004A)
#define BLDCNT (*(volatile u16*)0x04000050)
#define BLDY (*(volatile u16*)0x04000054)
#define REG_VCOUNT (*(volatile u16*)0x04000006)
#define WAITCNT (*(volatile u16*)0x04000204)
#define REG_KEYINPUT (*(volatile u16*)0x04000130)
#define DMA3SAD (*(volatile u32*)0x040000D4)
#define DMA3DAD (*(volatile u32*)0x040000D8)
#define DMA3CNT (*(volatile u32*)0x040000DC)
#define VRAM ((volatile u16*)0x06000000)
#define OBJVRAM ((volatile u32*)0x06014000)
#define OBJPAL ((volatile u16*)0x05000200)
#define OAM ((volatile u16*)0x07000000)
#define TM1D (*(volatile u16*)0x04000104)
#define TM1CNT (*(volatile u16*)0x04000106)
enum {KA=1,KB=2,KSELECT=4,KSTART=8,KRIGHT=16,KLEFT=32,KUP=64,KDOWN=128,KR=256,KL=512};

enum {IDLE,WALK,AIR,ATTACK,CLIMB,GRAB,CRAWL,CHARGE,TIPTOE,CAST};
typedef struct {u32 camera_x,camera_y,gems,birds,draw_cycles,peak_cycles,game_frames,overruns;} BridgeDebug;
static volatile Debug *const debug=(volatile Debug*)0x02000000;
static volatile BridgeDebug *const bd=(volatile BridgeDebug*)0x02000040;
typedef struct {u32 guard,hits,crawl,cliff,ladder;} CliffDebug;
static volatile CliffDebug*const cd=(volatile CliffDebug*)0x02000060;
typedef struct {u32 selection,slot,valid,flags,saved,error,menu_audio,options_return,save_seq[3],save_gems[3],safe_x,safe_y;} MenuDebug;
static volatile MenuDebug*const md=(volatile MenuDebug*)0x02000080;
typedef struct {u32 guard2,mace,upper,loading_count;} UpperDebug;
static volatile UpperDebug*const ud=(volatile UpperDebug*)0x020000c0;
typedef struct {u32 energy,health,item_flags,tutorial,page,charge,orb,guard4,guard5,shots,impacts,anim,game_audio,effects;} EnergyDebug;
static volatile EnergyDebug*const ed=(volatile EnergyDebug*)0x02000100;
typedef struct {u32 lever,lever_tutorial,grab,pull,guard6,guard7,bird3,thorn_hits,lever_uses;} ClimbDebug;
static volatile ClimbDebug*const ld=(volatile ClimbDebug*)0x02000140;
typedef struct {u32 checkpoint,tutorial,skulls,extra_items,respawns,guard8,guard9,flash,ladder_attack,checkpoint_uses;} CheckpointDebug;
static volatile CheckpointDebug*const kd=(volatile CheckpointDebug*)0x02000180;
typedef struct {u32 tutorial,gate,drummer,mace,tiptoe,blocks,wall_hits,ceiling_hits,drum_wounds,gate_uses,surface,contact_y;} SummitDebug;
static volatile SummitDebug*const sd=(volatile SummitDebug*)0x020001c0;
typedef struct {u32 tutorial,boar1,boar2,water_casts,spell_age,combo_step,heart,tree_pose,bg_x,bg_y,bird,spell_hits,boar1x,boar2x;} RidgeDebug;
static volatile RidgeDebug*const rd=(volatile RidgeDebug*)0x02000240;
typedef struct {u32 reach1,reach2,reach_phase,reach2_phase,blue,companion,owl_mode,owl_x,owl_y,owl_commands,owl_pose,skull_fx,reach_hits,fall_saved,reach2x;} SkywayDebug;
static volatile SkywayDebug*const yd=(volatile SkywayDebug*)0x02000280;
typedef struct {u32 guard,bird,bird_x,bird_y,guard_x,guard_hits,branch_climb,upper_climb;} HighDebug;
static volatile HighDebug*const hd=(volatile HighDebug*)0x020002c0;
typedef struct {u32 wallguard,guard_hits,shot,shot_x,shot_y,sack_hits,sack_pose[4],sack_bottom[4],bird_flags,highjump;} FinalCliffDebug;
static volatile FinalCliffDebug*const fd=(volatile FinalCliffDebug*)0x02000300;
typedef struct {u32 boar[3],boar_x[3],guard,guard_hits,clear_age,cleared,result_seconds,result_gems,result_skulls,result_skull_points,result_health,result_energy,result_rating,result_defeats,tree_pose,tan_spark,land_age;} EndDebug;
static volatile EndDebug*const en=(volatile EndDebug*)0x02000340;
static const int sack_x[4]={1130,1195,1263,1330};
static const int sack_y[4]={-1343,-1344,-1349,-1345};
static const int sack_len[6]={37,41,47,57,60,47};
static const unsigned sack_seq[16]={0,0,1,1,2,3,4,4,3,5,3,2,1,0,0,0};
static const ObjPose*const*const sack_parts[6]={split_sack0,split_sack1,split_sack2,split_sack3,split_sack4,split_sack5};
static int sack_phase(unsigned t,int i){return sack_seq[(t/8+i*5)&15];}
static unsigned campaign_flags(int energy,int health,int items,int done,int wounded,int lever,int lever_tut,int checkpoint,int cp_tut,int extra_items,int gate_closed,int tip_tut,int drum_wounds,int magic_tut,int heart3,int ridge_bird,int blue4,int owl_tut){
 return 0x80000000u|(unsigned)energy|((unsigned)health<<4)|((unsigned)items<<8)|((unsigned)done<<10)|((unsigned)wounded<<11)|((unsigned)lever<<12)|((unsigned)lever_tut<<13)|((unsigned)checkpoint<<14)|((unsigned)cp_tut<<15)|((unsigned)extra_items<<16)|((unsigned)gate_closed<<18)|((unsigned)tip_tut<<19)|((unsigned)drum_wounds<<20)|((unsigned)magic_tut<<22)|((unsigned)heart3<<23)|((unsigned)(ridge_bird!=0)<<24)|((unsigned)blue4<<25)|((unsigned)owl_tut<<26);
}
static int gem_count(unsigned g){int n=0;while(g){n+=g&1;g>>=1;}return n;}
static inline int iabs(int n){return n<0?-n:n;}
static inline int clamp(int x,int a,int b){return x<a?a:x>b?b:x;}
static int approach(int x,int to,int speed){return x<to?clamp(x+speed,x,to):x>to?clamp(x-speed,to,x):x;}
static void wait_vblank(void){while(REG_VCOUNT>=160){}while(REG_VCOUNT<160){}}
static void copy_words(const void *src,volatile void *dst,unsigned words){DMA3SAD=(u32)src;DMA3DAD=(u32)dst;DMA3CNT=0x84000000|words;}

// Mode 4 provides 16 KiB of 1D OBJ VRAM. Compact hardware rectangles,
// per-frame deduplication and stable actor slots replace one reused guard.
// EWRAM scratch is explicitly reset; no dependence on CRT BSS initialization.
typedef struct {const ObjPose*pose;u16 tile,dirty;} Residency;
typedef struct {Residency resident[48];u16 shadow[512];const ObjPose*oldpose[256];u16 oldindex[256];int n,next,fail,words,peak,immediate;u32 expected,drawn,frames,overflow,vblank_over,plan_late,late_line,late_words,dialogue_used;} ObjPool;
static volatile ObjPool*const pool=(volatile ObjPool*)0x02001000;
typedef struct {u32 expected,drawn,bytes,peak_bytes,failed,overflow,vblank_over,climb_pose,frames,plan_late,late_line,late_words;} SpriteDebug;
static volatile SpriteDebug*const vd=(volatile SpriteDebug*)0x02000200;
static void obj_hide(int slot){pool->shadow[slot*4]=0x0200;}
static void obj_begin(void){pool->n=0;pool->next=512;pool->fail=0;pool->words=0;pool->expected=pool->drawn=0;pool->immediate=0;}
static int obj_reserve(const ObjPose*s){
 for(int i=0;i<pool->n;i++)if(pool->resident[i].pose==s)return pool->resident[i].tile;
 int count=s->width*s->height/32;
 if(pool->n>=48||pool->next+count>1024){pool->fail++;return -1;}
 int tile=pool->next;pool->next+=count;
 pool->resident[pool->n].pose=s;pool->resident[pool->n].tile=tile;pool->resident[pool->n].dirty=0;pool->n++;
 int b=(tile-512)/2,n=count/2,dirty=0;
 for(int k=0;k<n;k++)if(pool->oldpose[b+k]!=s||pool->oldindex[b+k]!=k){dirty=1;break;}
 if(dirty){pool->resident[pool->n-1].dirty=1;if(pool->immediate){copy_words(s->tiles,OBJVRAM+(tile-512)*8,s->width*s->height/4);pool->resident[pool->n-1].dirty=0;}
  for(int k=0;k<n;k++){pool->oldpose[b+k]=s;pool->oldindex[b+k]=k;}
  pool->words+=s->width*s->height/4;}
 return tile;
}
static int obj_show(int slot,const ObjPose*s,int wx,int wy,int flip,int legacy_tile,int cx,int cy){
 (void)legacy_tile;
 int ax=flip?s->width-1-s->ax:s->ax;
 int left=wx-ax-cx,top=wy-s->ay-cy;
 int l=flip?s->width-s->r:s->l,r=flip?s->width-s->l:s->r;
 if(left+l>=240||left+r<=0||top+s->t>=160||top+s->b<=0){obj_hide(slot);return 0;}
 if(slot>=32&&slot<64)pool->expected|=1u<<(slot-32);
 int tile=obj_reserve(s);if(tile<0){obj_hide(slot);return 0;}
 pool->shadow[slot*4]=(u16)((top&255)|0x2000|(s->shape<<14));
 pool->shadow[slot*4+1]=(u16)((left&511)|(flip?0x1000:0)|(s->size<<14));
 pool->shadow[slot*4+2]=(u16)tile;
 if(slot>=32&&slot<64)pool->drawn|=1u<<(slot-32);
 return 1;
}
// A composite still has one logical world actor bit. Actual source
// quadrants are culled individually and share the same world anchor.
// This preserves visible pixels even when only half a wide sprite fits.
static void obj_quad(int slot,int extra,const ObjPose*const *parts,int wx,int wy,int flip,int cx,int cy){
 int shown=0;int before=pool->fail;
 for(int k=0;k<4;k++){
   int qslot=k==0?slot:extra+k-1;
   if(parts[k])shown|=obj_show(qslot,parts[k],wx,wy,flip,0,cx,cy);else obj_hide(qslot);
 }
 if(slot>=32&&slot<64&&(shown||pool->fail!=before)){
  u32 bit=1u<<(slot-32);pool->expected|=bit;
  if(pool->fail==before)pool->drawn|=bit;else pool->drawn&=~bit;
 }
}
static void obj_clear_parts(int first){for(int i=0;i<3;i++)obj_hide(first+i);}
// Old per-object upload calls are intentionally no-ops; residency is
// determined from all visible hardware rectangles in obj_show.
static void obj_tiles(const ObjPose*s,int tile){(void)s;(void)tile;}
static void reset_objs(void){
 for(int i=0;i<128;i++){pool->shadow[i*4+1]=pool->shadow[i*4+2]=pool->shadow[i*4+3]=0;obj_hide(i);OAM[i*4]=0x0200;}
 copy_words(obj_palette,OBJPAL,128);for(int i=0;i<256;i++){pool->oldpose[i]=0;pool->oldindex[i]=0;}
 pool->frames=pool->overflow=pool->vblank_over=pool->peak=pool->plan_late=pool->late_line=pool->late_words=pool->dialogue_used=0;obj_begin();
}
// Keep original dialogue pixels in front of world actors. Use the GBA's
// pixel-exact OBJ window only where a visible sprite intersects the text
// strip; transparent spaces remain normal world pixels. No color palette
// is consumed by the 4bpp windows. The screen-space mask shares the actual
// bridge_ui_data alpha, including the original portrait and punctuation.
static int obj_dialogue(int page){
 if(page<0&&!pool->dialogue_used)return 0;
 for(int i=116;i<128;i++)obj_hide(i);
 pool->dialogue_used=0;
 if(page<0||page>=20)return 0;
 unsigned needed=0;
 static const unsigned char sizes[3][4][2]={
   {{8,8},{16,16},{32,32},{64,64}},
   {{16,8},{32,8},{32,16},{64,32}},
   {{8,16},{8,32},{16,32},{32,64}}
 };
 for(int i=0;i<116;i++){
   unsigned a=pool->shadow[i*4],b=pool->shadow[i*4+1];
   if(a&0x0300)continue;
   int x=b&511,y=a&255,shape=a>>14,sz=b>>14;
   if(shape>=3)continue;
   if(x>=256)x-=512;
   if(y>=160)y-=256;
   int r=x+sizes[shape][sz][0],bottom=y+sizes[shape][sz][1];
   if(bottom<=96||y>=160||r<=0||x>=240)continue;
   int c0=clamp(x,0,239)/32,c1=clamp(r-1,0,239)/32;
   int j0=clamp(y-96,0,63)/32,j1=clamp(bottom-97,0,63)/32;
   for(int j=j0;j<=j1;j++)for(int c=c0;c<=c1;c++)needed|=1u<<(j*8+c);
 }
 int slot=116;
 for(int k=0;k<16;k++)if((needed&(1u<<k))&&dialogue_windows[page][k]){
  if(slot==128){pool->fail++;break;}
  int tile=obj_reserve(dialogue_windows[page][k]);if(tile<0)break;
  pool->shadow[slot*4]=(u16)((96+(k/8)*32)|0x0800);
  pool->shadow[slot*4+1]=(u16)(((k%8)*32)|0x8000);
  pool->shadow[slot*4+2]=(u16)tile;slot++;
 }
 pool->dialogue_used=slot>116;
 return pool->dialogue_used;
}
/* Derived from 30 fps source luminance percentiles at 206.066–206.733:
   short rise, white hold, then source-like fade. 2 native ticks per cel. */
static int checkpoint_brightness(int countdown){
 static const u8 level[20]={3,11,11,16,16,16,16,16,15,15,13,13,11,9,9,7,5,3,3,1};
 int index=(40-countdown)/2;return countdown>0?level[clamp(index,0,19)]:0;
}
static const u16*bg_palette_pending;
static void obj_end(int climb_pose,int front,int flash,int spell_age,int dialogue_window){
 // All culling and allocation decisions execute before VBlank. Only the
 // dirty tile DMA and one shadow-OAM transfer occupy the blanking window.
 // Planning may finish just after line 160; use the remaining current
 // VBlank rather than needlessly waiting an entire extra frame.
 if(!pool->immediate){int line=REG_VCOUNT;
 if(line<160){while(REG_VCOUNT<160){}}
 else if((228-line)*1232 < pool->words*8+2800+(bg_palette_pending?128*8:0)){
    pool->plan_late++;pool->late_line=line;pool->late_words=pool->words;wait_vblank();
   }}
 if(bg_palette_pending){copy_words(bg_palette_pending,(volatile u16*)0x05000000,128);bg_palette_pending=0;}
 REG_WINOUT=0x2434;
 REG_DISPCNT=0x1444|(front?0x10:0)|(dialogue_window?0x8000:0);
 BLDCNT=flash?0x00BF:spell_age?0x00C4:0;BLDY=flash?clamp(flash,0,16):spell_age?7:0;
 for(int i=0;i<pool->n;i++)if(pool->resident[i].dirty){
   const ObjPose*s=pool->resident[i].pose;int tile=pool->resident[i].tile;
   copy_words(s->tiles,OBJVRAM+(tile-512)*8,s->width*s->height/4);
 }
 copy_words((const void*)pool->shadow,OAM,256);
 pool->frames++;if(pool->fail)pool->overflow++;
 if(pool->next-512>pool->peak)pool->peak=pool->next-512;
 if(REG_VCOUNT<160)pool->vblank_over++;
 vd->expected=pool->expected;vd->drawn=pool->drawn;vd->bytes=(pool->next-512)*32;
 vd->peak_bytes=pool->peak*32;vd->failed=pool->fail;vd->overflow=pool->overflow;
 vd->vblank_over=pool->vblank_over;vd->climb_pose=climb_pose;vd->frames=pool->frames;vd->plan_late=pool->plan_late;vd->late_line=pool->late_line;vd->late_words=pool->late_words;
}
static const ObjPose*guard_attack_pose(int timer){
 int phase=timer&31;
 if(phase<8)return &guardready_obj;
 if(phase<23)return &guardraise_obj;
 if(phase<30)return &reachextend_obj;
 return &guardready_obj;
}
typedef struct {int x,y;int state;int vx;} Bird;
static int floor_level(int nx,int surface){
 // Explicit geometry sampled from registered visible terrain.
 // Ground/plateau/bridge are distinct one-way surfaces.
 if(surface==0)return nx>=20&&nx<=176?158:999;
 if(surface==1)return nx>=81&&nx<=151?86:999;
 if(surface==2){
  if(nx<186||nx>467)return 999;
  if(nx<=409)return 40;
  return 40-(nx-409)*18/58;
 }
 if(surface==3)return nx>=520&&nx<=848?-24:999;
 if(surface==4)return nx>=380&&nx<=468?-80+(nx-380)/20:999;
 if(surface==5)return nx>=338&&nx<=551?-174:999;
 if(surface==6){
  if(nx<552||nx>859)return 999;
  if(nx<=659)return -166-(nx-552)*52/107;
  return nx>=816?-218+(nx-816)/6:-218;
 }
 if(surface==7){if(nx<932||nx>1079)return 999;if(nx<982)return -220;if(nx<1040)return -220-(nx-982)*26/58;return -246;}
 if(surface==8)return nx>=1152&&nx<=1297?-242:999;
 if(surface==9){if(nx<1298||nx>1432)return 999;if(nx<1350)return -242-(nx-1298)*18/52;return -260;}
 // Source hanging shelf, diagonal wood bridge, upper small island, purple
 // corridor and lever platform. Adjacent slopes retain reversible seams.
 if(surface==10)return nx>=1276&&nx<=1329?-335:999;
 if(surface==11){if(nx<1201||nx>1284)return 999;return -409+(nx-1201)*76/83;}
 if(surface==12)return nx>=1148&&nx<=1205?-410:999;
 if(surface==13)return nx>=747&&nx<=1092?-414:999;
 if(surface==14){if(nx<885||nx>1066)return 999;return nx>=1037?-504+(nx-1037)/3:-504;}
 // Source upper ladder shelf and the floating islands before checkpoint.
 if(surface==15)return nx>=642&&nx<=818?-518:999;
 if(surface==16)return nx>=633&&nx<=674?-584:999;
 if(surface==17)return nx>=688&&nx<=727?-610:999;
 if(surface==18)return nx>=763&&nx<=864?-640:999;
 if(surface==19)return nx>=910&&nx<=971?-640:999;
 if(surface==20)return nx>=1048&&nx<=1230?-606:999;
 if(surface==21){if(nx<1220||nx>1308)return 999;return -606-(nx-1220)*80/88;}
 if(surface==22){if(nx<1308||nx>1432)return 999;if(nx<=1324)return -686;if(nx<=1350)return -686+(nx-1324)*10/26;if(nx<=1418)return -676;return -676-(nx-1418)*10/14;}
 if(surface==23)return nx>=1433&&nx<=1558?-686:999;
 if(surface==24)return nx>=1397&&nx<=1550?-596:999;
 if(surface==25)return nx>=1559&&nx<=1790?-684:999;
 if(surface==26){if(nx<1791||nx>2180)return 999;if(nx<1860)return -684+(nx-1791)*9/69;return -675;}
 if(surface==27)return nx>=1799&&nx<=1850?-715:999;
 if(surface==28)return nx>=2118&&nx<=2190?-824:999;
 if(surface==29){if(nx<1985||nx>2117)return 999;if(nx<2002)return -825;if(nx<2016)return -825-(nx-2002)*4/14;return -829;}
 if(surface==30)return nx>=1890&&nx<=1958?-858:999;
 if(surface==31)return nx>=1810&&nx<=1854?-857:999;
 if(surface==32)return nx>=1730&&nx<=1783?-840:999;
 if(surface==33){if(nx<1538||nx>1680)return 999;if(nx<1608)return -837-(nx-1538)*22/70;return -859;}
 if(surface==34)return nx>=1540&&nx<=1687?-953:999;
 if(surface==35)return nx>=1334&&nx<=1539?-956:999;
 if(surface==36)return nx>=1190&&nx<=1333?-955:999;
 if(surface==37)return nx>=952&&nx<=1354?-1082:999;
 if(surface==38){if(nx<1232||nx>1311)return 999;return nx<1250?-862:-862+(nx-1250)*5/61;}
 if(surface==39)return nx>=1346&&nx<=1396?-824:999;
 if(surface==40)return nx>=956&&nx<=992?-1130:999;
 if(surface==41)return nx>=1074&&nx<=1107?-1170:999;
 if(surface==42)return nx>=956&&nx<=996?-1232:999;
 if(surface==43)return nx>=1066&&nx<=1244?-1270:999;
 if(surface==44)return nx>=1245&&nx<=1366?-1270:999;
 if(surface==45)return nx>=1367&&nx<=1451?-1270-(nx-1367)*39/84:999;
 if(surface==46)return nx>=1452&&nx<=1490?-1309:999;
 if(surface==47){if(nx<1491||nx>1843)return 999;return nx>=1805?-1309-(nx-1805)*10/38:-1309;}
 if(surface==48)return nx>=1844&&nx<=1880?-1267:999;
 if(surface==49)return nx>=1845&&nx<=2323?-1230:999;
 if(surface==50)return nx>=2384&&nx<=2484?-1272:999;
 return 999;
}
static int land(int nx,int oldy,int newy){
 int best=999;
 for(int p=0;p<51;p++){
  int f=floor_level(nx,p);
  if(f!=999&&oldy<=f*256&&newy>=f*256&&f<best)best=f;
 }
 return best;
}
// Source fall from sky bridge to the lower boar terrace is intentional.
static int landing_below(int x,int y,int start){
 // This exception is limited to the actually observed upper-bridge
 // drop into the boar terrace; preserve prior checkpoint fall behavior.
 if(start<=-1230&&start>=-1320&&x>=1840&&x<=2323){
  for(int p=47;p<50;p++){int f=floor_level(x,p);if(f!=999&&f>=y&&f-start<=260)return 1;}
 }
 if(start<=-1130&&start>=-1309&&x>=950&&x<=1490){
  for(int p=37;p<51;p++){int f=floor_level(x,p);if(f!=999&&f>=y&&f-start<=260)return 1;}
 }
 if(start<=-950&&start>=-1082&&x>=1190&&x<=1396){
  for(int p=36;p<=39;p++){int f=floor_level(x,p);if(f!=999&&f>=y&&f-start<=260)return 1;}
 }
 if(start>-820||x<1791||x>2180)return 0;
 for(int p=0;p<51;p++){int f=floor_level(x,p);if(f!=999&&f>=y&&f-start<=260)return 1;}return 0;
}
static int surface_for(int x,int y){
 for(int p=0;p<51;p++)if(floor_level(x,p)==y)return p;
 return -1;
}
static int commit(int slot,SaveRecord*slots,u32*valid,int x,int y,int surface,int gems,int guard,int hits,int cliff,int birds,unsigned frames,u32 flags,u32 skulls){
 if(slot<0||slot>=3)return 0;
 SaveRecord r;save_fresh(&r);r.x=x;r.y=y;r.surface=surface;r.gems=gems;r.guard=guard;r.hits=hits;r.cliff=cliff;r.birds=birds;r.frames=frames;r.flags=flags;r.complete=skulls;
 if(!save_write(slot,&r))return 0;
 if(!save_read(slot,&slots[slot]))return 0;
 *valid|=1u<<slot;return 1;
}
// Stage handoff values are copied out of Bayou's frame before entering
// Mountain Tops. The GBA's native IWRAM stack must not keep both large
// gameplay frames alive when rendering a dense scene or retry menu.
typedef struct {u32 parent,bayou;int requested;} MountainHandoff;
static void mountain_run(int slot,u32 parent,u32 bayou,int enabled);
#include "bayou_opening.inc"
#include "mountain_opening.inc"
int main(void){
 REG_DISPCNT=0x1443;reset_objs();
 int scene=TITLE,mode=IDLE,face=1,x=63*256,y=158*256,vy=0,ground=1,gems=0,attack=0,climb=0,grab=0,surface=0;
 int cx=0,cy=0,front=0,shown_gems=0;
 int guard=0,guard2=0,mace=0,hits=0,crawl=0,cliff=0,guardtimer=0,guardtimer2=0,macetimer=0,invuln=0;
 unsigned gameframes=0;
 int guard4=0,guard5=0,gt4=0,gt5=0,guard4x=967,guard4dir=1;
 int energy=0,health=5,items=0,tut_done=0,tut_page=-1,wounded=0;
 int lever=0,lever_tut=0,pull=0,guard6=0,guard7=0,gt6=0,gt7=0,guard6x=1005,guard6dir=1;
 int checkpoint=0,cp_tut=0,old_checkpoint=0,extra_items=0,skulls=0,guard8=0,guard9=0,gt8=0,gt9=0,flash=0,hitfx=0,ladder_attack=0,checkpoint_flash=0,checkpoint_audio_delay=0;
 int reach1=0,reach2=0,reach1timer=0,reach2timer=0,reach1hit=0,reach2hit=0,reach1fall=0,reach1x=1925,reach1y=-858,reach2x=1470,reach2dir=1,blue4=0,owl_tut=0,owl_mode=0,owl_x=1569,owl_y=-845,owl_face=-1,owl_age=0,owl_pose=0,owl_attack=0,skull_fx=0,skull_fx_x=0,skull_fx_y=0;unsigned owl_commands=0,reach_hits=0,fall_saved=0;
 int lateboar[3]={0,0,0},latebx[3]={1545,1640,2115},latebd[3]={-1,-1,-1},latehit[3]={0,0,0};
 int endguard=0,endtimer=0,endhit=0,endfall=0,endshot=0,endshotx=0,endshoty=0,endshot_age=0,old_latepack=0;
 int clear_age=0,results_audio_started=0,finaltree_pose=0,finish_only_last=0;unsigned finish_frames=0,endguardhits=0;
 int wallguard=0,old_wallguard=0,walltimer=0,wallhit=0,wallfall=0,wallshot=0,wallshotx=0,wallshoty=0,wallshot_age=0,cliffjump=0;unsigned wallhits=0,sackhits=0,finalbirds=0;int fb_age[3]={0,0,0};
 int highguard=0,old_highguard=0,highguardx=1175,highguarddir=1,highguardtimer=0,highguardhit=0,highbird=0,highbirdx=1355,highbirdy=-824;unsigned highhits=0,branch_climbs=0,upper_climbs=0;
 int boar1=0,boar2=0,boar1x=1954,boar2x=2055,boar1dir=-1,boar2dir=-1,boar1hit=0,boar2hit=0,magic_tut=0,heart3=0,ridge_bird=0,ridge_bx=1834,ridge_by=-725,combo_step=0,combo_timer=0,spell_age=0,spell_target=0,tree_pose=0;unsigned water_casts=0,spell_hits=0;
 int guard10=0,guard11=0,gate_closed=0,tip_tut=0,drum_wounds=0,old_gate=0,tiptoe=0,gt10=0,gt11=0,drum_hit=0,mace_hit=0;unsigned gate_uses=0,blocks=0,wall_hits=0,ceiling_hits=0;
 int last_kill_pos=0;unsigned respawns=0,checkpoint_uses=0;
 unsigned thorn_hits=0,lever_uses=0;
 int b_hold=0,charging=0,aimx=1,aimy=0,orb=0,orb_x=0,orb_y=0,orb_vx=0,orb_vy=0,orb_age=0;
 const ObjPose*orb_last=0;unsigned shots=0,impacts=0,anim_index=0,spark_mask=0;int land_age=0;
 GameAudio gameaudio={0};
 Bird birds[5]={{418*256,34*256,0,0},{450*256,23*256,0,0},{1180*256,-415*256,0,0},{1166*256,-612*256,0,0},{1182*256,-612*256,0,0}};
 const ObjPose*birdlast[2]={&birdrest_obj,&birdrest_obj};
 unsigned tick=0,old=0;int drawn=-1;const ObjPose*previous=0;
 SaveRecord slots[3],settings;u32 valid=0;
 for(int i=0;i<3;i++){if(save_read(i,&slots[i]))valid|=1u<<i;}
 if(!save_read(3,&settings))save_fresh(&settings);
 int pick=0,slot=0,active_slot=-1,op_return=MENU,menu_audio=0,menu_error=0,menu_saved=0;
 int dirty=1,title_age=0,title_last=-1,launch=-1;
 int safe_x=63,safe_y=158,safe_surface=0,old_guard=0,old_surface=0,old_lever=0;unsigned loading_count=0;
 for(;;){
  // Title and menu need one static Mode3 paint. Gameplay draws the hidden
  // Mode4 page before VBlank, then swaps with hardware OBJ updates.
  if(scene!=PLAY){BLDCNT=0;BLDY=0;wait_vblank();}
  unsigned k=(~REG_KEYINPUT)&1023,pressed=k&~old;old=k;tick++;
  if(scene!=PLAY){
   int before=scene,lastpick=pick;
   int up=(pressed&KUP)!=0,down=(pressed&KDOWN)!=0,ok=(pressed&(KA|KSTART))!=0,back=(pressed&KB)!=0;
   if(scene==TITLE){
    if(ok){scene=MENU;pick=0;}
   }else if(scene==MENU){
    if(up){if(--pick<0)pick=2;} if(down){if(++pick>2)pick=0;}
    if(ok){if(pick==0){scene=FILES;pick=slot;}else if(pick==1){scene=OPTIONS;pick=0;op_return=MENU;}else{scene=CREDITS;pick=0;}}
    if(back){scene=TITLE;title_age=0;title_last=-1;pick=0;}
   }else if(scene==FILES){
    if(up){if(--pick<0)pick=2;} if(down){if(++pick>2)pick=0;}
    if(ok){slot=pick;if(valid&(1u<<slot)){scene=SLOT_ACTION;pick=0;}else launch=0;}
    if(back){scene=MENU;pick=0;}
   }else if(scene==SLOT_ACTION){
    if(up){if(--pick<0)pick=2;} if(down){if(++pick>2)pick=0;}
    if(ok){if(pick==0){if(slots[slot].flags&LEVEL1_CLEARED){active_slot=slot;scene=RESULTS;results_audio_started=0;menu_audio_stop(&menu_audio);}else launch=1;}else if(pick==1){scene=OVERWRITE;pick=0;}else{scene=FILES;pick=slot;}}
    if(back){scene=FILES;pick=slot;}
   }else if(scene==OVERWRITE){
    if(up||down||((pressed&(KLEFT|KRIGHT))!=0))pick^=1;
    if(ok){if(pick)launch=0;else{scene=SLOT_ACTION;pick=1;}}
    if(back){scene=SLOT_ACTION;pick=1;}
   }else if(scene==OPTIONS){
    if(up){if(--pick<0)pick=2;} if(down){if(++pick>2)pick=0;}
    if(ok||(pressed&(KLEFT|KRIGHT))){
     if(pick<2){u32 bit=1u<<pick;settings.flags^=bit;int success=save_write(3,&settings);if(!success){settings.flags^=bit;menu_error=1;}dirty=1;}
     else if(ok){scene=CONTROLS;pick=0;}
    }
    if(back){scene=op_return;pick=op_return==PAUSE?2:1;}
   }else if(scene==RESULTS){if(ok){menu_audio_stop(&menu_audio);u16 oldwait=WAITCNT;WAITCNT=0x4014;MountainHandoff next={0};bayou_run(slot,&slots[slot],settings.flags&1,&next);if(next.requested)mountain_run(slot,next.parent,next.bayou,settings.flags&1);WAITCNT=oldwait;scene=FILES;pick=slot;active_slot=-1;results_audio_started=0;dirty=1;old=(~REG_KEYINPUT)&1023;}else if(back){menu_audio_stop(&menu_audio);scene=FILES;pick=slot;active_slot=-1;results_audio_started=0;}}else if(scene==CONTROLS){if(back||ok){scene=OPTIONS;pick=2;}}
   else if(scene==CREDITS){if(back||ok){scene=MENU;pick=2;}}
   else if(scene==PAUSE){
    if(up){if(--pick<0)pick=2;} if(down){if(++pick>2)pick=0;}
    if(back||(ok&&pick==0)){scene=PLAY;drawn=-1;previous=0;}
    else if(ok&&pick==1){
     int b=(birds[0].state?1:0)|(birds[1].state?2:0)|(birds[2].state?4:0)|(birds[3].state?8:0)|(birds[4].state?16:0)|(highguard<<5)|(highbird?128:0)|(wallguard<<8)|(finalbirds<<10)|(lateboar[0]<<13)|(lateboar[1]<<15)|(lateboar[2]<<17)|(endguard<<19);
     if(commit(active_slot,slots,&valid,safe_x,safe_y,safe_surface,gems,guard|(guard2<<2)|(mace<<4)|(guard4<<6)|(guard5<<8)|(guard6<<10)|(guard7<<12)|(guard8<<14)|(guard9<<16)|(guard10<<18)|(guard11<<20)|(boar1<<22)|(boar2<<24)|(reach1<<26)|(reach2<<28),hits,cliff,b,gameframes,campaign_flags(energy,health,items,tut_done,wounded,lever,lever_tut,checkpoint,cp_tut,extra_items,gate_closed,tip_tut,drum_wounds,magic_tut,heart3,ridge_bird,blue4,owl_tut),skulls)){menu_saved++;scene=FILES;pick=active_slot;slot=active_slot;active_slot=-1;}
     else{menu_error=1;dirty=1;}
    }else if(ok&&pick==2){scene=OPTIONS;op_return=PAUSE;pick=0;}
   }
   if(launch>=0){
    int new_game=launch==0;launch=-1;
    if(new_game&&!commit(slot,slots,&valid,63,158,0,0,0,0,0,0,0,campaign_flags(0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0),0)){menu_error=1;dirty=1;}
    else{
     if(new_game)menu_saved++;
     active_slot=slot;menu_audio_stop(&menu_audio);
     if(new_game&&!(settings.flags&2)){
      intro_play(debug,settings.flags&1);
      if(!debug->cine_finished&&debug->cine_frame<2935){loading_count++;loading_show(debug);}
     }else{loading_count++;loading_show(debug);}
     reset_objs();scene=PLAY;drawn=-1;previous=0;old=(~REG_KEYINPUT)&1023;
     SaveRecord*r=&slots[slot];
     x=r->x*256;y=r->y*256;vy=0;ground=1;gems=r->gems;attack=0;climb=0;grab=0;surface=r->surface;
     safe_x=r->x;safe_y=r->y;safe_surface=r->surface;
     cx=surface==0?0:clamp(r->x-75,0,2400)&~1;cy=surface==0?0:clamp(r->y-98,-1416,0);
     front=0;shown_gems=0;gameframes=r->frames;
     birds[0]=(Bird){418*256,34*256,(r->birds&1)?2:0,0};birds[1]=(Bird){450*256,23*256,(r->birds&2)?2:0,0};birds[2]=(Bird){1180*256,-415*256,(r->birds&4)?2:0,0};birds[3]=(Bird){1166*256,-612*256,(r->birds&8)?2:0,0};birds[4]=(Bird){1182*256,-612*256,(r->birds&16)?2:0,0};birdlast[0]=birdlast[1]=&birdrest_obj;
     bd->peak_cycles=bd->overruns=0;guard=r->guard&3;guard2=(r->guard>>2)&3;mace=(r->guard>>4)&3;hits=r->hits;cliff=r->cliff;old_guard=r->guard;old_surface=surface;crawl=guardtimer=guardtimer2=macetimer=invuln=0;menu_error=0;
     guard4=(r->guard>>6)&3;guard5=(r->guard>>8)&3;gt4=gt5=0;guard4x=967;guard4dir=1;guard6=(r->guard>>10)&3;guard7=(r->guard>>12)&3;gt6=gt7=0;guard6x=1005;guard6dir=1;guard8=(r->guard>>14)&3;guard9=(r->guard>>16)&3;gt8=gt9=0;guard10=(r->guard>>18)&3;guard11=(r->guard>>20)&3;boar1=(r->guard>>22)&3;boar2=(r->guard>>24)&3;reach1=(r->guard>>26)&3;reach2=(r->guard>>28)&3;skulls=r->complete;highguard=(r->birds>>5)&3;old_highguard=highguard;highguardx=1175;highguarddir=1;highguardtimer=highguardhit=0;highbird=(r->birds&128)?2:0;highbirdx=1355;highbirdy=-824;highhits=branch_climbs=upper_climbs=0;wallguard=(r->birds>>8)&3;old_wallguard=wallguard;wallfall=wallguard==2?100:0;walltimer=wallhit=wallshot=wallshot_age=cliffjump=0;wallhits=sackhits=0;finalbirds=(r->birds>>10)&7;for(int z=0;z<3;z++)fb_age[z]=(finalbirds&(1u<<z))?100:0;
     lateboar[0]=(r->birds>>13)&3;lateboar[1]=(r->birds>>15)&3;lateboar[2]=(r->birds>>17)&3;endguard=(r->birds>>19)&3;
     old_latepack=lateboar[0]|(lateboar[1]<<2)|(lateboar[2]<<4)|(endguard<<6);
     latebx[0]=1545;latebx[1]=1640;latebx[2]=2115;for(int z=0;z<3;z++)latebd[z]=-1,latehit[z]=0;
     endtimer=endhit=endshot=endshot_age=clear_age=results_audio_started=0;endfall=endguard==2?100:0;finish_frames=endguardhits=0;finish_only_last=0;
     if(r->flags&0x80000000u){energy=r->flags&15;health=(r->flags>>4)&15;items=(r->flags>>8)&3;tut_done=(r->flags>>10)&1;wounded=(r->flags>>11)&1;lever=(r->flags>>12)&1;lever_tut=(r->flags>>13)&1;checkpoint=(r->flags>>14)&1;cp_tut=(r->flags>>15)&1;extra_items=(r->flags>>16)&3;}
     else {energy=(r->gems&12)==12?5:0;items=energy?3:0;health=5;tut_done=wounded=lever=lever_tut=checkpoint=cp_tut=extra_items=0;}
     gate_closed=(r->flags>>18)&1;tip_tut=(r->flags>>19)&1;drum_wounds=(r->flags>>20)&3;old_gate=gate_closed;blue4=(r->flags>>25)&1;owl_tut=(r->flags>>26)&1;owl_mode=owl_tut?1:0;owl_x=owl_tut?r->x-35:1569;owl_y=owl_tut?r->y-80:-845;owl_face=-1;owl_age=owl_pose=owl_attack=0;reach1timer=reach2timer=reach1hit=reach2hit=0;reach1fall=reach1==2?180:0;reach1x=1925;reach1y=-858;reach2x=1470;reach2dir=1;skull_fx=0;owl_commands=reach_hits=fall_saved=0;magic_tut=(r->flags>>22)&1;heart3=(r->flags>>23)&1;ridge_bird=(r->flags>>24)&1?2:0;ridge_bx=1834;ridge_by=-725;boar1x=1954;boar2x=2055;boar1dir=boar2dir=-1;boar1hit=boar2hit=combo_step=combo_timer=spell_age=spell_target=0;water_casts=spell_hits=0;tiptoe=gt10=gt11=drum_hit=mace_hit=0;gate_uses=blocks=wall_hits=ceiling_hits=0;
     old_lever=lever;old_checkpoint=checkpoint;flash=hitfx=ladder_attack=land_age=0;checkpoint_flash=checkpoint_audio_delay=0;spark_mask=0;respawns=checkpoint_uses=0;pull=0;thorn_hits=lever_uses=0;tut_page=-1;b_hold=charging=orb=orb_age=0;orb_last=0;shots=impacts=0;
    }
   }
   if(scene!=before||pick!=lastpick)dirty=1;
   if(scene!=PLAY){
    int allow_music=scene!=PAUSE&&!(scene==OPTIONS&&op_return==PAUSE)&&!(scene==CONTROLS&&op_return==PAUSE);
    if(scene==RESULTS)results_audio_update(settings.flags&1,&menu_audio,&results_audio_started);else menu_audio_update(allow_music&&(settings.flags&1),&menu_audio);
    int f=title_age<64?title_age>>3:((title_age>>4)&1)?10:11;
    if(scene==TITLE){title_age++;if(f!=title_last){title_last=f;dirty=1;}}
    if(dirty){if(scene==RESULTS)results_draw(&slots[slot]);else menu_draw(scene,pick,slot,slots,valid,settings.flags,f,menu_error);drawn=scene;dirty=0;}
   }else menu_audio_stop(&menu_audio);
  }else{
   game_audio_update(&gameaudio,settings.flags&1);
   if((pressed&KSTART)&&tut_page<0&&!clear_age){game_audio_stop(&gameaudio);scene=PAUSE;pick=0;dirty=1;menu_error=0;continue;}
   int px=x>>8,py=y>>8,old_hits=hits,was_ground=ground,did_respawn=0,old_skulls=skulls;unsigned old_gems=gems;if(land_age>0)land_age--;if(flash>0)flash--;if(hitfx>0)hitfx--;if(drum_hit>0)drum_hit--;if(mace_hit>0)mace_hit--;if(boar1hit>0)boar1hit--;if(boar2hit>0)boar2hit--;if(reach1hit>0)reach1hit--;if(reach2hit>0)reach2hit--;if(skull_fx>0)skull_fx--;if(highguardhit>0)highguardhit--;if(wallhit>0)wallhit--;if(endhit>0)endhit--;for(int z=0;z<3;z++)if(latehit[z]>0)latehit[z]--;
   if(tut_page>=0){
    if(pressed&(KA|KB)){
     if(tut_page<5){if(++tut_page>=5){tut_page=-1;tut_done=1;}}
     else if(tut_page<7){if(++tut_page>=7){tut_page=-1;lever_tut=1;}}
     else if(tut_page<9){if(++tut_page>=9){tut_page=-1;cp_tut=1;}}
     else if(tut_page<12){if(++tut_page>=12){tut_page=-1;tip_tut=1;}}
     else if(tut_page<17){if(++tut_page>=17){tut_page=-1;magic_tut=1;}}
     else if(++tut_page>=20){tut_page=-1;owl_tut=1;owl_mode=1;owl_age=0;}
    }
    mode=IDLE;attack=charging=b_hold=0;tiptoe=0;
   }else{
   int ox=x>>8,oy=y>>8,dir=((k&KRIGHT)!=0)-((k&KLEFT)!=0);
   if(clear_age){dir=0;k=pressed=0;attack=charging=b_hold=0;face=1;invuln=40;endshot=0;}
   if(dir)face=dir;
   if(owl_tut&&(k&(KL|KR))==(KL|KR)&&(pressed&(KL|KR))){
    owl_commands++;owl_attack=70;owl_mode=2;owl_age=0;
   }
   if(combo_timer>0)combo_timer--;else combo_step=0;
   if(magic_tut&&!spell_age){
    unsigned dp=pressed&(KDOWN|KRIGHT|KUP|KLEFT);
    if(dp==KDOWN){combo_step=1;combo_timer=90;}
    else if(dp==KRIGHT&&combo_step==1){combo_step=2;combo_timer=90;}
    else if(dp==KUP&&combo_step==2){combo_step=3;combo_timer=90;}
    else if(dp)combo_step=0;
    if(combo_step==3&&ground&&energy>0&&(k&(KA|KB))==(KA|KB)&&(pressed&(KA|KB))){
     spell_age=1;spell_target=0;
     if(boar1!=2&&iabs(ox-boar1x)<240&&iabs(oy+675)<90)spell_target=1;
     else if(boar2!=2&&iabs(ox-boar2x)<240&&iabs(oy+675)<90)spell_target=2;
     else if(reach1!=2&&iabs(ox-reach1x)<240&&iabs(oy+858)<90)spell_target=3;
     else if(reach2!=2&&iabs(ox-reach2x)<240&&iabs(oy+956)<90)spell_target=4;
     else if(endguard!=2&&iabs(ox-2404)<190&&iabs(oy+1272)<80)spell_target=10;
     else if(lateboar[0]!=2&&iabs(ox-latebx[0])<170&&iabs(oy+1309)<70)spell_target=7;
     else if(lateboar[1]!=2&&iabs(ox-latebx[1])<170&&iabs(oy+1309)<70)spell_target=8;
     else if(lateboar[2]!=2&&iabs(ox-latebx[2])<170&&iabs(oy+1230)<70)spell_target=9;
     else if(wallguard!=2&&iabs(ox-1090)<170&&iabs(oy+1170)<70)spell_target=6;
     else if(highguard!=2&&iabs(ox-highguardx)<240&&iabs(oy+1082)<90)spell_target=5;
     if(spell_target){int tx=spell_target==1?boar1x:spell_target==2?boar2x:spell_target==3?reach1x:spell_target==4?reach2x:spell_target==5?highguardx:spell_target==6?1090:spell_target==10?2404:latebx[spell_target-7];face=tx>=ox?1:-1;}
     water_casts++;energy--;combo_step=combo_timer=0;attack=b_hold=charging=0;
    }
   }
   if(spell_age){dir=0;pressed=0;k=0;vy=0;ground=1;attack=b_hold=charging=0;}
   tiptoe=tip_tut&&ground&&dir&&(k&KL)&&!attack;
   crawl=ground&&(surface==3||surface==13)&&(k&KDOWN)!=0;
   if(invuln)invuln--;
   if((pressed&KB)&&!crawl){attack=(ground&&!climb)?23:17;game_audio_effect(&gameaudio,SFX_SWORD);b_hold=1;aimx=face;aimy=0;ladder_attack=climb&&iabs(ox-775)<13;}
   else if((k&KB)&&b_hold&&!crawl){
    b_hold++;
    if(tut_done&&energy>0&&ground&&b_hold>=18){charging=1;attack=0;
     if(k&(KLEFT|KRIGHT|KUP|KDOWN)){aimx=((k&KRIGHT)!=0)-((k&KLEFT)!=0);aimy=((k&KDOWN)!=0)-((k&KUP)!=0);}
     if(aimx)face=aimx;
     dir=0;
    }
   }else if(b_hold){
    if(charging&&b_hold>=24&&energy>0&&!orb){if(!aimx&&!aimy)aimx=face;orb=1;orb_x=x+face*16*256;orb_y=y-25*256;orb_vx=aimx*(aimy?768:1024);orb_vy=aimy*(aimx?768:1024);orb_age=0;energy--;shots++;game_audio_effect(&gameaudio,SFX_ORB);}
    b_hold=0;charging=0;
   }
   if(charging&&ground){vy=0;}else if(grab){
    if(grab==1){
     if(k&(KA|KUP|KRIGHT)){x=190*256;y=40*256;grab=0;ground=1;surface=2;vy=0;}
     else if(k&(KLEFT|KDOWN)){grab=0;ground=0;vy=256;}
    }else{
     int edge=grab==2?1329:grab==3?1066:674,top=grab==2?-335:grab==3?-495:-584,target=grab==2?10:grab==3?14:16;
     if(pull||(k&(KA|KUP|KLEFT))){
      if(!pull)pull=1;
      x=(edge+6)*256-pull*298;y=(top+23)*256-pull*490;vy=0;face=-1;
      if(++pull>12){x=(edge-8)*256;y=floor_level(edge-8,target)*256;surface=target;ground=1;grab=pull=0;vy=0;}
     }else if(k&(KDOWN|KRIGHT)){grab=0;pull=0;ground=0;vy=256;}
    }
 }else if((k&(KUP|KDOWN))&&iabs(ox-1292)<=11&&oy>=-1082&&oy<=-955&&attack==0){
    climb=1;x=1292*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=-1082*256){y=-1082*256;climb=0;ground=1;if(surface!=37)upper_climbs++;surface=37;}
    else if(y>=-955*256){y=-955*256;climb=0;ground=1;surface=36;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-1245)<=11&&oy>=-955&&oy<=-862&&attack==0){
    climb=1;x=1245*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=-955*256){y=-955*256;climb=0;ground=1;if(surface!=36)branch_climbs++;surface=36;}
    else if(y>=-862*256){y=-862*256;climb=0;ground=1;if(surface!=38)branch_climbs++;surface=38;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-1628)<=12&&oy>=-953&&oy<=-859&&attack==0){
    climb=1;x=1628*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=-953*256){y=-953*256;climb=0;ground=1;surface=34;}
    else if(y>=-859*256){y=-859*256;climb=0;ground=1;surface=33;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-2130)<=12&&oy>=-824&&oy<=-675&&attack==0){
    climb=1;x=2130*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=-824*256){y=-824*256;climb=0;ground=1;surface=28;}
    else if(y>=-675*256){y=-675*256;climb=0;ground=1;surface=26;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-1418)<=11&&oy>=floor_level(1418,22)&&oy<=-596&&attack==0){
    climb=1;x=1418*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=floor_level(1418,22)*256){y=floor_level(1418,22)*256;climb=0;ground=1;surface=22;}
    else if(y>=-596*256){y=-596*256;climb=0;ground=1;surface=24;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-775)<=12&&oy>=-518&&oy<=-414&&guard7==2&&attack==0){
    climb=1;x=775*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=-518*256){y=-518*256;climb=0;ground=1;surface=15;}
    else if(y>=-414*256){y=-414*256;climb=0;ground=1;surface=13;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-395)<=10&&oy>=-174&&oy<=-79&&guard==2&&attack==0){
    climb=1;x=395*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=-174*256){y=-174*256;climb=0;ground=1;surface=5;}
    else if(y>=-80*256){y=-80*256;climb=0;ground=1;surface=4;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-115)<=11&&oy>=85&&oy<=158&&attack==0){
    climb=1;x=115*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=86*256){y=86*256;climb=0;ground=1;surface=1;}
    else if(y>=158*256){y=158*256;climb=0;ground=1;surface=0;}
    else ground=0;
   }else if(climb&&!(pressed&KA)&&!dir){vy=0;ground=0;}
   else{
    if(climb){climb=0;vy=0;ground=0;}
    x+=dir*(crawl||tiptoe?192:((cliffjump||(ground&&surface>=40&&surface<=42))?768:512));x=clamp(x,20*256,2490*256);
    // Pedestal stone and the right cliff body, source contact boundaries.
    if(oy>-710&&oy<-660&&ox>=1750&&ox<=1890){
      if(ox<=1802&&x>1802*256){x=1802*256;wall_hits++;}
      if(ox>=1841&&x<1841*256){x=1841*256;wall_hits++;}
    }
    if(ox>=2160&&oy<-650&&oy>-1000&&x>2180*256){x=2180*256;wall_hits++;}
    if(ox>=1660&&ox<=1690&&oy<-925&&oy>-1000&&x>1680*256){x=1680*256;wall_hits++;}
    if(ox>=950&&ox<=1020&&oy<-1040&&x<956*256){x=956*256;wall_hits++;}
    if(ox>=1020&&ox<=1110&&oy>-1268&&oy<-1140&&x>1104*256){x=1104*256;wall_hits++;}
    
    // Character body collision is evaluated at the world contact point:
    // source room left/right walls, not the rectangular atlas bounds.
    if(oy>-675&&oy<-566&&ox>=1390&&ox<=1559){
      if(x<1400*256){x=1400*256;wall_hits++;}
      if(x>1548*256){x=1548*256;wall_hits++;}
    }
    // Closed source gate blocks the body before its centre touches the wood.
    if(gate_closed&&oy>-737&&oy<-670){
      if(ox<=1586&&x>1578*256){x=1578*256;blocks++;}
      else if(ox>1586&&x<1607*256){x=1607*256;blocks++;}
    }if(surface==14&&x<892*256)x=892*256;if(surface==15&&x<645*256)x=645*256;if(surface==16&&x<638*256)x=638*256;
    int nx=x>>8;
    if(ground&&(pressed&KA)&&!crawl&&!charging){cliffjump=surface>=40&&surface<=42;vy=cliffjump?-1730:(surface>=2?-1560:-1344);ground=0;surface=-1;}
    if(ground){
     int f=floor_level(nx,surface);
     if(f==999){
      // Adjacent walkway segments share a two-way seam. Other ledges retain
      // genuine gaps; neither direction requires a forced scene jump.
      int adjacent=surface==5?6:surface==6?5:surface==8?9:surface==9?8:surface==10?11:surface==11?(nx<1201?12:10):surface==12?11:surface==20?21:surface==21?(nx<1220?20:22):surface==22?(nx<1308?21:23):surface==23?(nx<1433?22:25):surface==25?(nx<1559?23:26):surface==26?25:surface==28?29:surface==29?28:surface==34?35:surface==35?(nx<1334?36:34):surface==36?35:surface==43?44:surface==44?(nx<1245?43:45):surface==45?(nx<1367?44:46):surface==46?(nx<1452?45:47):surface==47?46:-1;
      int nf=adjacent>=0?floor_level(nx,adjacent):999;
      if(nf!=999&&iabs(nf-(y>>8))<=12){surface=adjacent;y=nf*256;}
      else {ground=0;vy=0;surface=-1;}
     }
     else y=f*256;
    }
    if(!ground){
     int oldy=y;vy+=62;if(vy>1152)vy=1152;y+=vy;
     // Source bridge underside is solid when jumping inside the lower room.
     // The 40px body cannot cross a beam whose underside is at y=-678.
     if(vy<0&&ox>=1433&&ox<=1550&&oy>=-638&&y<-638*256){y=-638*256;vy=0;ceiling_hits++;}
     if(vy>=0){
      int f=land(nx,oldy,y);
      if(f!=999){y=f*256;vy=0;ground=1;surface=surface_for(nx,f);cliffjump=0;}
     }
     // Real source right-lip hang and short pull-up poses. A leap from
     // below can catch either ledge before feet reach the one-way top.
     if(!ground&&!grab&&dir<0&&vy<512){
      if(nx>=1321&&nx<=1341&&(y>>8)>-331&&(y>>8)<-294){grab=2;pull=0;x=1335*256;y=-312*256;vy=0;face=-1;}
      else if(nx>=1058&&nx<=1078&&(y>>8)>-489&&(y>>8)<-453){grab=3;pull=0;x=1072*256;y=-472*256;vy=0;face=-1;}
      else if(nx>=666&&nx<=686&&(y>>8)>-578&&(y>>8)<-540){grab=4;pull=0;x=680*256;y=-561*256;vy=0;face=-1;}
     }
     if(!ground&&dir>0&&ox<186&&nx>=183&&nx<=191&&(y>>8)>40&&(y>>8)<70){
      // Source tutorial: jump to catch the cliff; up climbs to the top.
      x=184*256;y=61*256;vy=0;grab=1;
     }
    }
   }
   if(checkpoint&&!ground&&!climb&&!grab&&y>(safe_y+145)*256&&landing_below(x>>8,y>>8,safe_y))fall_saved++;
   if(y>181*256||(checkpoint&&!ground&&!climb&&!grab&&y>(safe_y+145)*256&&!landing_below(x>>8,y>>8,safe_y))){
    if(checkpoint){x=1170*256;y=-606*256;surface=20;health=5;respawns++;flash=15;checkpoint_flash=checkpoint_audio_delay=0;safe_x=1170;safe_y=-606;safe_surface=20;did_respawn=1;charging=b_hold=orb=0;}
    else if(safe_surface>=9){x=safe_x*256;y=safe_y*256;surface=safe_surface;}else if(cliff){x=540*256;y=-24*256;surface=3;}else{x=63*256;y=158*256;surface=0;cx=cy=0;}
    ground=1;vy=0;grab=climb=cliffjump=0;hits++;
   }
   if(ground&&surface==3)cliff=1;
   // Roots above the passage leave room for the original crawl pose.
   // Standing or jumping into them incurs a hit and returns to a safe lip.
   if(cliff&&x>=582*256&&x<=665*256&&y>-110*256&&y<-10*256&&!crawl&&!climb&&!invuln){
    x=(dir<0?672:574)*256;y=-24*256;surface=3;ground=1;vy=0;hits++;invuln=40;attack=0;
   }
   px=x>>8;py=y>>8;
   if(!(gems&1)&&iabs(px-117)<14&&py>=65&&py-38<79)gems|=1;
   if(!(gems&2)&&iabs(px-293)<14&&py>=13&&py-38<30)gems|=2;
   if(!(gems&4)&&iabs(px-753)<16&&py>=-93&&py-39<-77)gems|=4;
   if(!(gems&8)&&iabs(px-777)<16&&py>=-67&&py-39<-54)gems|=8;
   if(!(gems&16)&&iabs(px-447)<16&&py>=-103&&py-39<-90)gems|=16;
   if(!(gems&32)&&iabs(px-493)<16&&py>=-224&&py-39<-198)gems|=32;
   if(!(gems&64)&&iabs(px-711)<16&&py>=-271&&py-39<-236)gems|=64;
   if(!(gems&128)&&iabs(px-895)<16&&py>=-278&&py-39<-249)gems|=128;
   if(!(gems&256)&&iabs(px-1365)<16&&py>=-393&&py-39<-362)gems|=256;
   if(!(gems&512)&&iabs(px-1110)<16&&py>=-463&&py-39<-431)gems|=512;
   if(!(gems&1024)&&iabs(px-683)<16&&py>=-665&&py-39<-638)gems|=1024;
   if(!(gems&2048)&&iabs(px-732)<16&&py>=-678&&py-39<-650)gems|=2048;
   if(!(gems&4096)&&iabs(px-1015)<16&&py>=-695&&py-39<-655)gems|=4096;
   if(!(gems&8192)&&iabs(px-1307)<16&&py>=-736&&py-39<-708)gems|=8192;
   if(!(gems&16384)&&iabs(px-1819)<17&&py>=-781&&py-42<-752)gems|=16384;
   if(!(gems&32768)&&iabs(px-1850)<17&&py>=-930&&py-42<-906)gems|=32768;
   if(!(gems&65536)&&iabs(px-1636)<17&&py>=-930&&py-42<-905)gems|=65536;
   if(!(gems&131072)&&iabs(px-1485)<17&&py>=-1026&&py-42<-1002)gems|=131072;
   if(!(gems&262144)&&iabs(px-1337)<25&&py>=-894&&py-42<-861)gems|=262144;
   if(!(gems&524288)&&iabs(px-1030)<17&&py>=-1190&&py-42<-1166)gems|=524288;
   if(!(gems&1048576)&&iabs(px-1034)<25&&py>=-1297&&py-42<-1273)gems|=1048576;
   if(!(gems&2097152)&&iabs(px-1938)<25&&py>=-1330&&py-42<-1306)gems|=2097152;
   if(!blue4&&iabs(px-1997)<17&&py>=-894&&py-39<-870){blue4=1;energy=5;game_audio_effect(&gameaudio,SFX_GEM);}
   if(!heart3&&iabs(px-2133)<18&&py>=-686&&py-39<-660){heart3=1;health=5;}
   if(!(skulls&2)&&iabs(px-2067)<18&&py>=-852&&py-39<-825)skulls|=2;
   if(!(skulls&4)&&iabs(px-1295)<18&&py>=-885&&py-39<-851)skulls|=4;
   if(!(skulls&8)&&iabs(px-1234)<18&&py>=-1295&&py-39<-1265)skulls|=8;
   if(ridge_bird==0&&iabs(px-1834)<25&&iabs(py+715)<28){ridge_bird=1;}
   if(ridge_bird==1){ridge_by-=2;ridge_bx+=1;if(ridge_by<-890)ridge_bird=2;}
   if(!(extra_items&1)&&iabs(px-770)<16&&py>=-578&&py-39<-548){extra_items|=1;energy=5;}
   if(!(extra_items&2)&&iabs(px-818)<16&&py>=-717&&py-39<-692){extra_items|=2;health=5;}
   if(!(skulls&1)&&iabs(px-827)<18&&py>=-667&&py-39<-639)skulls|=1;
   // The two actual source pickups in the tree clearing are independent
   // of the green gems. Returning later remains possible.
   if(!(items&1)&&iabs(px-753)<16&&py>=-67&&py-39<-54){items|=1;health=5;}
   if(!(items&2)&&iabs(px-777)<16&&py>=-93&&py-39<-76){items|=2;energy=5;}
   if(skulls!=old_skulls){skull_fx=26;skull_fx_x=(skulls&8)&&!(old_skulls&8)?1234:(skulls&4)&&!(old_skulls&4)?1295:(skulls&2)&&!(old_skulls&2)?2067:827;skull_fx_y=(skulls&8)&&!(old_skulls&8)?-1270:(skulls&4)&&!(old_skulls&4)?-857:(skulls&2)&&!(old_skulls&2)?-829:-640;}
   if((unsigned)gems!=old_gems||skulls!=old_skulls)game_audio_effect(&gameaudio,SFX_GEM);
   // Source guard: idle, weapon raised, defeated horizontal source pose.
   // Timing and hitbox inferred from the source encounter, not original code.
   if(guard!=2&&iabs(py+79)<20){
    int dist=iabs(px-394);
    if(attack>0&&attack<=17&&dist<45&&((px>394&&face<0)||(px<394&&face>0))){guard=2;guardtimer=0;}
    else if(dist<45){
     guard=1;if(++guardtimer>28&&dist<23&&!invuln){hits++;invuln=40;x=clamp(px+(px>394?18:-18),380,468)*256;guardtimer=0;}
    }else{guard=0;guardtimer=0;}
   }
   // Upper guard seen above the ladder; same source actor, separate state.
   if(guard2!=2&&iabs(py+174)<31){
    int d=iabs(px-406);
    if(attack>0&&attack<=17&&d<45&&((px<=406&&face>0)||(px>406&&face<0))){guard2=2;guardtimer2=0;}
    else if(d<48){guard2=1;if(++guardtimer2>28&&d<20&&!invuln){hits++;invuln=40;guardtimer2=0;}}
    else{guard2=0;guardtimer2=0;}
   }
   // Source mace guard on the broad rocky rise. No projectile logic until
   // the subsequent tutorial; current enemy has a contact-melee hitbox.
   if(mace!=2&&iabs(py+218)<25){
    int d=iabs(px-793);
    if(attack>0&&attack<=17&&d<48&&((px<=793&&face>0)||(px>793&&face<0))){mace=2;macetimer=0;}
    else if(d<55){mace=1;if(++macetimer>23&&d<25&&!invuln){hits++;invuln=40;x=clamp(px+(px>793?18:-18),659,858)*256;macetimer=0;}}
    else{mace=0;macetimer=0;}
   }
   // Next guard walks up the observed slope; the energy ball can stun
   // it before landing, and a second hit or sword finishes the encounter.
   if(guard4!=2&&px>=800&&px<=1100){
    if((tick&3)==0){guard4x+=guard4dir;if(guard4x>=1044||guard4x<=963)guard4dir=-guard4dir;}
    int gy=floor_level(guard4x,7),d=iabs(px-guard4x);
    if(iabs(py-gy)<25&&attack>0&&attack<=17&&d<45&&((px<=guard4x&&face>0)||(px>guard4x&&face<0))){guard4=2;gt4=0;}
    else if(iabs(py-gy)<25&&d<38){guard4=1;if(++gt4>28&&d<22&&!invuln){hits++;invuln=40;gt4=0;}}
    else{guard4=0;gt4=0;}
   }
   if(guard5!=2&&iabs(py+242)<25){
    int d=iabs(px-1215);
    if(attack>0&&attack<=17&&d<45&&((px<=1215&&face>0)||(px>1215&&face<0))){guard5=2;gt5=0;}
    else if(d<48){guard5=1;if(++gt5>28&&d<22&&!invuln){hits++;invuln=40;gt5=0;}}
    else{guard5=0;gt5=0;}
   }
   if(guard6!=2&&iabs(py+498)<28){
    if((tick&7)==0){guard6x+=guard6dir;if(guard6x>=1014||guard6x<=993)guard6dir=-guard6dir;}
    int d=iabs(px-guard6x);
    if(attack>0&&attack<=17&&d<45&&((px<=guard6x&&face>0)||(px>guard6x&&face<0))){guard6=2;gt6=0;}
    else if(d<48){guard6=1;if(++gt6>28&&d<22&&!invuln){hits++;invuln=40;gt6=0;}}
    else{guard6=0;gt6=0;}
   }
   if(guard7!=2&&iabs(py+414)<24){
    int d=iabs(px-775);
    if(attack>0&&attack<=17&&d<45&&((px<=775&&face>0)||(px>775&&face<0))){guard7=2;gt7=0;}
    else if(d<48){guard7=1;if(++gt7>28&&d<22&&!invuln){hits++;invuln=40;gt7=0;}}
    else{guard7=0;gt7=0;}
   }
   // Source lever tutorial automatically appears near the lower lip.
   if(!lever_tut&&tut_page<0&&surface==13&&ground&&px>=1020){tut_page=5;mode=IDLE;charging=b_hold=attack=0;}
   if(!lever&&surface==14&&ground&&iabs(px-924)<22&&(pressed&KUP)){lever=1;lever_uses++;}
   // Thorns are a real physical barrier until that lever is activated.
   // Preserve two-way access; no one-way teleport, item reset, or false loading.
   if(!lever&&py>-447&&py<-390&&px>=888&&px<=970){
    if(!invuln){hits++;thorn_hits++;invuln=40;}
    x=976*256;y=-414*256;surface=13;ground=1;vy=0;attack=charging=b_hold=0;px=976;py=-414;
   }
   // The original lower passage is narrow beneath its source hanging roots.
   // After thorns retract, Down+Left/Right crawls beneath the overhang.
   if(lever&&surface==13&&px>=910&&px<=1008&&!crawl&&!invuln){
    x=(dir<0?1011:908)*256;y=-414*256;hits++;invuln=40;attack=0;px=x>>8;
   }
   if(guard8!=2&&(iabs(py+518)<26||(climb&&py<-470&&px>=760&&px<=786))){
    int d=iabs(px-748);
    if(attack>0&&attack<=17&&d<48&&(ladder_attack||((px<=748&&face>0)||(px>748&&face<0)))){guard8=2;gt8=0;last_kill_pos=8;hitfx=8;}
    else if(d<48){guard8=1;if(++gt8>32&&d<22&&!invuln){hits++;invuln=40;gt8=0;}}
    else{guard8=0;gt8=0;}
   }
   if(guard9!=2&&iabs(py+640)<25){
    int d=iabs(px-945);
    if(attack>0&&attack<=17&&d<45&&((px<=945&&face>0)||(px>945&&face<0))){guard9=2;gt9=0;last_kill_pos=9;hitfx=8;}
    else if(d<48){guard9=1;if(++gt9>28&&d<22&&!invuln){hits++;invuln=40;gt9=0;}}
    else{guard9=0;gt9=0;}
   }
   if(!cp_tut&&tut_page<0&&surface==20&&ground&&px>=1120){tut_page=7;mode=IDLE;charging=b_hold=attack=0;}
   if(cp_tut&&!checkpoint&&surface==20&&ground&&iabs(px-1170)<18){
    checkpoint=1;checkpoint_uses++;flash=40;checkpoint_flash=1;checkpoint_audio_delay=8;
   }
   // Three authentic source tiptoe tutorial pages.
   if(!tip_tut&&tut_page<0&&surface==22&&ground&&px>=1348){tut_page=9;mode=IDLE;charging=b_hold=attack=0;}
   // Source drummer flips lever down when disturbed; a quiet crossing leaves
   // it alone. Detection range/speed and enemy health are inferred.
   if(guard10==0&&((surface==24&&px>=1437)||(ground&&(surface==23||surface==22)&&px>=1445&&px<1544&&!tiptoe&&dir))){
      guard10=1;gate_closed=1;gate_uses++;
   }
   if(guard10!=2&&surface==24){
      int gx=1508,d=iabs(px-gx);
      if(guard10==1&&attack==16&&d<44&&((px<=gx&&face>0)||(px>gx&&face<0))){
         drum_hit=10;if(++drum_wounds>=3){guard10=2;last_kill_pos=10;hitfx=8;}gt10=0;
      }else if(guard10==1&&d<23){if(++gt10>40&&!invuln){hits++;invuln=40;gt10=0;}}
   }
   if(surface==24&&guard10==2&&iabs(px-1538)<16&&(pressed&KUP)){gate_closed=!gate_closed;gate_uses++;}
   if(guard11!=2&&surface==25){
     int d=iabs(px-1674);
     if(attack==16&&d<47&&((px<=1674&&face>0)||(px>1674&&face<0))){
       guard11=2;gt11=0;mace_hit=8;last_kill_pos=11;
     }else if(d<26){guard11=1;if(++gt11>35&&!invuln){hits++;invuln=40;gt11=0;}}
   }
   // Source pedestal tutorial includes three elemental command pages.
   // Source high plateau mace guard and independently fleeing bird.
   if(highguard!=2){
    int d=iabs(px-highguardx),dy=iabs(py+1082);
    if(surface==37&&d<155){highguardtimer=(highguardtimer+1)%54;
     if((tick&3)==0&&d>38){highguarddir=px>highguardx?1:-1;highguardx=clamp(highguardx+highguarddir,1125,1220);}
    }else highguardtimer=0;
    if(attack==16&&d<55&&dy<45&&((px<=highguardx&&face>0)||(px>highguardx&&face<0))){highguardhit=12;highhits++;highguard=highguard==1?2:1;}
    else if(surface==37&&highguardtimer>=25&&highguardtimer<34&&d<34&&!invuln){hits++;invuln=40;}
   }
   // The wall guard attacks from the right lip. The white source particle
   // is independent; its path and damage rules are reconstructed.
   if(wallguard!=2){
    int d=iabs(px-1090),dy=iabs(py+1170);
    if(d<155&&dy<135)walltimer=(walltimer+1)%72;else walltimer=0;
    if(walltimer==33&&!wallshot){wallshot=1;wallshotx=1076*256;wallshoty=-1196*256;wallshot_age=0;}
    if(attack==16&&d<58&&dy<54&&((px<=1090&&face>0)||(px>1090&&face<0))){wallhit=12;wallhits++;wallguard=wallguard==1?2:1;if(wallguard==2)wallfall=1;}
   }else if(wallfall<100)wallfall++;
   if(wallshot){wallshot_age++;wallshotx-=620;wallshoty+=wallshot_age*13;
    if(iabs(px-(wallshotx>>8))<15&&iabs(py-24-(wallshoty>>8))<22&&!invuln){hits++;invuln=40;wallshot=0;}
    else if(wallshot_age>80||wallshotx<956*256||wallshoty>-1082*256)wallshot=0;
   }
   // Source suspension anchors are fixed; actual six source silhouettes
   // move in a phase-offset cycle. Only the sack body, never its cord, hits.
   if(py<=-1235&&px>=1080&&px<=1366){
    for(int si=0;si<4;si++){int sp=sack_phase(tick,si),bottom=sack_y[si]+sack_len[sp];
     if(iabs(px-sack_x[si])<20&&py-34<bottom&&py>bottom-25&&!invuln){hits++;sackhits++;invuln=40;}
    }
   }
   for(int bi=0;bi<3;bi++){int bx=bi==0?1308:bi==1?1404:1424,by=bi==0?-1270:floor_level(bx,45);
    if(!(finalbirds&(1u<<bi))&&iabs(px-bx)<66&&iabs(py-by)<85){finalbirds|=1u<<bi;fb_age[bi]=1;}
    if(fb_age[bi]>0&&fb_age[bi]<100)fb_age[bi]++;
   }
   // Two actual tan boar patrols on the high terrace; the actual dark
   // boar on the lower corridor can be fought or bypassed as in source.
   for(int z=0;z<3;z++)if(lateboar[z]!=2){
    int by=z==2?-1230:-1309,dist=iabs(px-latebx[z]);
    if(!spell_age){
     if(z<2){if((tick&3)==0){latebx[z]+=latebd[z];if(latebx[z]<(z?1590:1505)||latebx[z]>(z?1690:1580))latebd[z]=-latebd[z];}}
     else if(dist<220&&iabs(py-by)<120){latebd[z]=px>latebx[z]?1:-1;if((tick&3)==0)latebx[z]=clamp(latebx[z]+latebd[z]*2,1950,2310);}
     else if((tick&3)==0){latebx[z]+=latebd[z];if(latebx[z]<2030||latebx[z]>2250)latebd[z]=-latebd[z];}
    }
    if(attack==16&&dist<53&&iabs(py-by)<48&&((px<=latebx[z]&&face>0)||(px>latebx[z]&&face<0))){latehit[z]=12;lateboar[z]=lateboar[z]==1?2:1;}
    else if(dist<19&&iabs(py-by)<25&&!invuln){hits++;invuln=40;}
   }
   if(endguard!=2){
    int d=iabs(px-2404),dy=iabs(py+1272);
    if(d<155&&dy<105)endtimer=(endtimer+1)%72;else endtimer=0;
    if(endtimer==33&&!endshot){endshot=1;endshotx=2390*256;endshoty=-1298*256;endshot_age=0;}
    if(attack==16&&d<58&&dy<54&&((px<=2404&&face>0)||(px>2404&&face<0))){endhit=12;endguardhits++;endguard=endguard==1?2:1;if(endguard==2)endfall=1;}
   }else if(endfall<100)endfall++;
   if(endshot){endshot_age++;endshotx-=620;endshoty+=endshot_age*13;
    if(iabs(px-(endshotx>>8))<15&&iabs(py-24-(endshoty>>8))<22&&!invuln){hits++;invuln=40;endshot=0;}
    else if(endshot_age>80||endshotx<2280*256||endshoty>-1230*256)endshot=0;
   }
   if(!highbird&&iabs(px-highbirdx)<70&&iabs(py-highbirdy)<95)highbird=1;
   if(highbird==1){highbirdx+=1;highbirdy-=2;if(highbirdy<-1050)highbird=2;}
   if(!magic_tut&&tut_page<0&&surface==27&&ground&&px>=1800){tut_page=12;mode=IDLE;charging=b_hold=attack=0;}
   // Source pink companion tutorial at the left floating shelf.
   if(!owl_tut&&tut_page<0&&surface==33&&ground&&px<=1678){tut_page=17;mode=IDLE;charging=b_hold=attack=0;}
   // Source enemy holds and extends a visible weapon. The blue orb was
   // registered at one fixed world point and is an energy collectible,
   // not an evidenced projectile.
   if(reach1!=2){
    int d=iabs(px-reach1x),dy=iabs(py+858);
    if(d<155&&dy<100)reach1timer=(reach1timer+1)%54;else reach1timer=0;
    if(attack==16&&d<54&&dy<48&&((px<=reach1x&&face>0)||(px>reach1x&&face<0))){
     reach1hit=12;reach_hits++;if(reach1==1){reach1=2;reach1fall=1;}else reach1=1;
    }else if(reach1timer>=25&&reach1timer<35&&d<42&&dy<31&&!invuln){hits++;invuln=40;}
   }else if(reach1fall>0&&reach1fall<100){reach1fall++;reach1x-=1;reach1y+=3;}
   if(reach2!=2){
    int d=iabs(px-reach2x),dy=iabs(py+956);
    if(d<155&&dy<70){
     reach2timer=(reach2timer+1)%54;
     if((tick&3)==0&&d>36){reach2dir=px>reach2x?1:-1;reach2x=clamp(reach2x+reach2dir,1395,1530);}
    }else reach2timer=0;
    if(attack==16&&d<54&&dy<48&&((px<=reach2x&&face>0)||(px>reach2x&&face<0))){reach2hit=12;reach_hits++;if(reach2==1)reach2=2;else reach2=1;}
    else if(reach2timer>=25&&reach2timer<35&&d<42&&dy<31&&!invuln){hits++;invuln=40;}
   }
   if(owl_tut){
    owl_age++;int phase=owl_age%160,tri=phase<80?phase:160-phase;
    int tx=px-65+tri*130/80,ty=py-77-((tri>40?80-tri:tri)/2);
    if(owl_attack>0){
     owl_attack--;if(reach2!=2&&iabs(px-reach2x)<130&&iabs(py+956)<70){tx=reach2x;ty=-982;if(iabs(owl_x-tx)<18&&iabs(owl_y-ty)<20&&owl_attack>0){if(reach2==1)reach2=2;else reach2=1;reach2hit=12;owl_attack=0;}}
     else if(reach1!=2&&iabs(px-reach1x)<130&&iabs(py+858)<70){tx=reach1x;ty=-884;if(iabs(owl_x-tx)<18&&iabs(owl_y-ty)<20&&owl_attack>0){if(reach1==1){reach1=2;reach1fall=1;}else reach1=1;reach1hit=12;owl_attack=0;}}
     else if(wallguard!=2&&iabs(px-1090)<130&&iabs(py+1170)<70){tx=1090;ty=-1196;if(iabs(owl_x-tx)<18&&iabs(owl_y-ty)<20&&owl_attack>0){wallguard=wallguard==1?2:1;if(wallguard==2)wallfall=1;wallhit=12;owl_attack=0;}}
     else if(highguard!=2&&iabs(px-highguardx)<130&&iabs(py+1082)<70){tx=highguardx;ty=-1108;if(iabs(owl_x-tx)<18&&iabs(owl_y-ty)<20&&owl_attack>0){highguard=highguard==1?2:1;highguardhit=12;owl_attack=0;}}
     else if(endguard!=2&&iabs(px-2404)<130&&iabs(py+1272)<70){tx=2404;ty=-1298;if(iabs(owl_x-tx)<18&&iabs(owl_y-ty)<20&&owl_attack>0){endguard=endguard==1?2:1;if(endguard==2)endfall=1;endhit=12;owl_attack=0;}}
     else{int target=-1;for(int z=0;z<3;z++)if(lateboar[z]!=2&&iabs(px-latebx[z])<130&&iabs(py+(z==2?1230:1309))<70){target=z;break;}
      if(target>=0){tx=latebx[target];ty=target==2?-1256:-1335;if(iabs(owl_x-tx)<18&&iabs(owl_y-ty)<20&&owl_attack>0){lateboar[target]=lateboar[target]==1?2:1;latehit[target]=12;owl_attack=0;}}
      else{tx=px;ty=py-36;}
     }
    }else owl_mode=1;
    int oldx=owl_x;owl_x=approach(owl_x,tx,3);owl_y=approach(owl_y,ty,3);if(owl_x!=oldx)owl_face=owl_x<oldx?-1:1;
    owl_pose=(tick/5)%3;
   }
   if(!spell_age){
    if(boar1!=2){if((tick&3)==0){boar1x+=boar1dir;if(boar1x<=1880||boar1x>=2010)boar1dir=-boar1dir;}}
    if(boar2!=2){if((tick&3)==0){boar2x+=boar2dir;if(boar2x<=2028||boar2x>=2095)boar2dir=-boar2dir;}}
    if(surface==26){int d1=iabs(px-boar1x),d2=iabs(px-boar2x);
     if(boar1!=2&&d1<45&&attack==16&&((px<=boar1x&&face>0)||(px>boar1x&&face<0))){if(boar1==1)boar1=2;else boar1=1;boar1hit=8;}
     if(boar2!=2&&d2<45&&attack==16&&((px<=boar2x&&face>0)||(px>boar2x&&face<0))){if(boar2==1)boar2=2;else boar2=1;boar2hit=8;}
     if(!invuln&&((boar1!=2&&d1<20)||(boar2!=2&&d2<20))){hits++;invuln=40;}
    }
   }else{
    if(spell_age==110){if(spell_target==1){boar1=2;boar1hit=12;spell_hits++;}else if(spell_target==2){boar2=2;boar2hit=12;spell_hits++;}else if(spell_target==3){reach1=2;reach1fall=1;reach1hit=12;spell_hits++;}else if(spell_target==4){reach2=2;reach2hit=12;spell_hits++;}else if(spell_target==5){highguard=2;highguardhit=12;spell_hits++;}else if(spell_target==6){wallguard=2;wallhit=12;wallfall=1;spell_hits++;}else if(spell_target>=7&&spell_target<=9){lateboar[spell_target-7]=2;latehit[spell_target-7]=12;spell_hits++;}else if(spell_target==10){endguard=2;endhit=12;endfall=1;spell_hits++;}}
    if(++spell_age>180){spell_age=0;spell_target=0;}
   }
   if(orb==1){
    orb_x+=orb_vx;orb_y+=orb_vy;orb_age++;
    int bx=orb_x>>8,by=orb_y>>8,gy=floor_level(guard4x,7);
    if(guard4!=2&&iabs(bx-guard4x)<21&&iabs(by-(gy-24))<24){if(wounded)guard4=2;else{wounded=1;guard4=1;}orb=2;orb_age=0;impacts++;}
    else if(guard5!=2&&iabs(bx-1215)<19&&iabs(by+266)<24){guard5=2;orb=2;orb_age=0;impacts++;}
    else if(reach1!=2&&iabs(bx-reach1x)<18&&iabs(by+884)<24){if(reach1==1){reach1=2;reach1fall=1;}else reach1=1;reach1hit=12;orb=2;orb_age=0;impacts++;}
    else if(reach2!=2&&iabs(bx-reach2x)<18&&iabs(by+982)<24){if(reach2==1)reach2=2;else reach2=1;reach2hit=12;orb=2;orb_age=0;impacts++;}
    else if(wallguard!=2&&iabs(bx-1090)<18&&iabs(by+1196)<24){wallguard=wallguard==1?2:1;if(wallguard==2)wallfall=1;wallhit=12;orb=2;orb_age=0;impacts++;}
    else if(highguard!=2&&iabs(bx-highguardx)<18&&iabs(by+1108)<24){highguard=highguard==1?2:1;highguardhit=12;orb=2;orb_age=0;impacts++;}
    else if(endguard!=2&&iabs(bx-2404)<18&&iabs(by+1298)<24){endguard=endguard==1?2:1;if(endguard==2)endfall=1;endhit=12;orb=2;orb_age=0;impacts++;}
    else{for(int z=0;z<3;z++)if(orb==1&&lateboar[z]!=2&&iabs(bx-latebx[z])<24&&iabs(by+(z==2?1255:1334))<28){lateboar[z]=lateboar[z]==1?2:1;latehit[z]=12;orb=2;orb_age=0;impacts++;}
     if(orb==1&&(bx<20||bx>2490||orb_age>120)){orb=2;orb_age=0;impacts++;}
    }
   }else if(orb==2&&++orb_age>8)orb=0;
   if(hits>old_hits&&!did_respawn){health=clamp(health-(hits-old_hits),0,5);if(health==0){health=5;
    if(checkpoint){x=1170*256;y=-606*256;surface=20;safe_x=1170;safe_y=-606;safe_surface=20;respawns++;flash=15;checkpoint_flash=checkpoint_audio_delay=0;did_respawn=1;}
    else{x=safe_x*256;y=safe_y*256;surface=safe_surface;}
    ground=1;vy=0;charging=b_hold=orb=0;}}
   if(!tut_done&&tut_page<0&&mace==2&&surface==6&&px>=824){tut_page=0;mode=IDLE;charging=b_hold=attack=0;}
   for(int i=0;i<5;i++){
    Bird*b=&birds[i];int bx=b->x>>8,by=b->y>>8;
    if(b->state==0&&iabs(px-bx)<(i?20:28)&&iabs(py-by)<35){b->state=1;b->vx=px<bx?180:-180;}
    if(b->state==1){b->x+=b->vx;b->y-=180;if((b->y>>8)<(i>=3?-780:i==2?-555:-120))b->state=2;}
   }
   if(ground&&surface==50&&endguard==2){
    if(!clear_age){finish_frames=gameframes;endshot=0;}
    // Source defeat at 364.4, first victory 365.1, results 366.27.
    // 42 refreshes recovery + 70 refreshes victory. Keep earned time frozen.
    if(clear_age<112)clear_age++;
    attack=charging=b_hold=0;face=1;
   }
   // Actual source landing preparation lasts ~5 refreshes after foot
   // contact. Render only; do not change movement, collision or controls.
   if(!ground||did_respawn||climb||grab||clear_age||tut_page>=0)land_age=0;
   else if(!was_ground)land_age=5;
   if(tut_page>=0||clear_age)mode=IDLE;else if(spell_age)mode=CAST;else if(charging)mode=CHARGE;else if(attack>0){mode=ATTACK;attack--;}
   else if(grab)mode=GRAB;
   else if(climb)mode=CLIMB;
   else if(!ground)mode=AIR;
   else if(crawl)mode=CRAWL;
   else if(tiptoe)mode=TIPTOE;else if(dir)mode=WALK;
   else mode=IDLE;
   }
   px=x>>8;py=y>>8;
   int targetx=px>150||cx>0?clamp(px-(cliff&&face<0?150:75),0,2400):0;
   if(surface==36&&targetx<1188)targetx=1188;
   if(surface==33&&targetx<1487)targetx=1487;
   if(surface==50)targetx=2272;
   cx=approach(cx,targetx,6);cx&=~1;
   int look=cliff&&(surface==3||surface==13)?55:98;
   if(surface==29)look=px>2010?135:112;
   if(surface>=30&&surface<=32)look=116;
   if(surface==33)look=107;
   if(surface>=34)look=140;
   if(surface==38||surface==39)look=105;
   if(surface==37||surface==40||surface==41||surface==42)look=106;
   if(surface>=43)look=140;
   if(surface>=47)look=98;
   if(surface==50)look=104;
   cy=approach(cy,clamp(py-look,-1416,0),6);
   // Measure rendering using timer1 /64. This is separate from intro timer.
   if(drawn!=PLAY){WAITCNT=0x4000;REG_DISPCNT=0x1484;bridge_init();for(int i=0;i<256;i++)pool->oldpose[i]=0;drawn=PLAY;front=0;previous=0;}
   TM1CNT=0;TM1D=0;TM1CNT=0x0081;
   bridge_draw(cx,cy,front,gameframes);
   bridge_puzzle(cx,cy,front,lever);bridge_summit(cx,cy,front,gate_closed);
   if(tut_page>=0)bridge_ui(front,tut_page<5?tut_page:tut_page<9?12+tut_page-5:tut_page<17?17+tut_page-9:26+tut_page-17);
   else if(!spell_age){if(items&2||shots)bridge_ui(front,5+energy);if(items&1||hits)bridge_ui(front,11);if(skulls&8)bridge_ui(front,30);else if(skulls&4)bridge_ui(front,29);else if(skulls&2)bridge_ui(front,25);else if(skulls&1)bridge_ui(front,16);}
   unsigned elapsed=TM1D;TM1CNT=0;
   bd->draw_cycles=elapsed*64;if(bd->draw_cycles>bd->peak_cycles)bd->peak_cycles=bd->draw_cycles;
   if(bd->draw_cycles>280896)bd->overruns++;
   // World was rendered into hidden page; switch on next VBlank.
   // Dense earlier summit background has a different timing profile:
   // retain its verified immediate VBlank allocation path when needed.
   // The new busy wall/sack route uses deferred shadow OAM.
   int immediate=bd->draw_cycles>220000&&py>-1100;
   if(immediate)wait_vblank();
   obj_begin();pool->immediate=immediate;front^=1;
   // Gem slot reused: draw first uncollected visible gem. In this scope the
   // first and second gem cannot both appear simultaneously in normal route
   // after the initial pickup; both have same captured source art.
   if(!(gems&1))obj_show(1,&gem_obj,117,73,0,640,cx,cy);
   else obj_hide(1);
   if(!(gems&2))obj_show(6,&gem_obj,293,20,0,640,cx,cy);else obj_hide(6);
   if(!(gems&4))obj_show(7,&gem_obj,753,-85,0,640,cx,cy);else obj_hide(7);
   if(!(gems&8))obj_show(8,&gem_obj,777,-63,0,640,cx,cy);else obj_hide(8);
   if(!(gems&16))obj_show(9,&gem_obj,447,-101,0,640,cx,cy);else obj_hide(9);
   if(!(gems&32))obj_show(11,&gem_obj,493,-212,0,640,cx,cy);else obj_hide(11);
   if(!(gems&64))obj_show(12,&gem_obj,711,-257,0,640,cx,cy);else obj_hide(12);
   if(!(gems&128))obj_show(13,&gem_obj,895,-265,0,640,cx,cy);else obj_hide(13);
   if(!(items&1))obj_show(14,&heartitem_obj,753,-63,0,992,cx,cy);else obj_hide(14);
   if(!(extra_items&2))obj_show(20,&heartitem_obj,818,-705,0,992,cx,cy);else obj_hide(20);
   if(!(items&2))obj_show(15,&blueitem_obj,777,-85,0,960,cx,cy);else obj_hide(15);
   if(!(extra_items&1))obj_show(21,&blueitem_obj,770,-565,0,960,cx,cy);else obj_hide(21);
   const ObjPose*ball=orb==2?&orbhit_obj:orb==1||b_hold>=32?&orblarge_obj:&orbsmall_obj;
   if(orb||charging){
    if(orb_last!=ball){obj_tiles(ball,928);orb_last=ball;}
    obj_show(16,ball,orb?orb_x>>8:px+face*17,orb?orb_y>>8:py-25,0,928,cx,cy);
   }else if(!checkpoint&&px>=1000&&py<-550){
    const ObjPose*sp=tick&8?&spark1_obj:&spark2_obj;if(orb_last!=sp){obj_tiles(sp,928);orb_last=sp;}obj_show(16,sp,1170,-632,0,928,cx,cy);
   }else obj_hide(16);
if(!(gems&256))obj_show(17,&gem_obj,1365,-380,0,640,cx,cy);else obj_hide(17);
   if(!(gems&512))obj_show(18,&gem_obj,1110,-450,0,640,cx,cy);else obj_hide(18);
   if(!(gems&1024))obj_show(22,&gem_obj,683,-652,0,640,cx,cy);else obj_hide(22);
   if(!(gems&2048))obj_show(23,&gem_obj,732,-665,0,640,cx,cy);else obj_hide(23);
   if(!(gems&4096))obj_show(24,&gem_obj,1015,-669,0,640,cx,cy);else obj_hide(24);
   if(!(gems&8192))obj_show(25,&gem_obj,1307,-722,0,640,cx,cy);else obj_hide(25);
   if(!(gems&16384))obj_show(26,&gem_obj,1819,-769,0,0,cx,cy);else obj_hide(26);
   if(!heart3)obj_show(27,&heartitem_obj,2133,-675,0,0,cx,cy);else obj_hide(27);
   if(!(gems&32768))obj_show(28,&gem_obj,1850,-918,0,0,cx,cy);else obj_hide(28);
   if(!(gems&65536))obj_show(29,&gem_obj,1636,-918,0,0,cx,cy);else obj_hide(29);
   if(!(gems&131072))obj_show(30,&gem_obj,1485,-1014,0,0,cx,cy);else obj_hide(30);
   if(!(gems&262144))obj_show(82,&gem_obj,1337,-871,0,0,cx,cy);else obj_hide(82);
   if(!(gems&524288))obj_show(83,&gem_obj,1030,-1178,0,0,cx,cy);else obj_hide(83);
   if(!(gems&1048576))obj_show(90,&gem_obj,1034,-1280,0,0,cx,cy);else obj_hide(90);
   if(!blue4)obj_show(31,(tick&8)?&bluewinga_obj:&bluewingb_obj,1997,-882,0,0,cx,cy);else obj_hide(31);
   int count=gem_count(gems);
   if(count&&!spell_age){obj_show(2,&hudgem_obj,95,14,0,672,0,0);
    const ObjPose*digit=count==22?&hud22_obj:count==21?&hud21_obj:count==20?&hud20_obj:count==19?&hud19_obj:count==18?&hud18_obj:count==17?&hud17_obj:count==16?&hud16_obj:count==15?&hudfifteen_obj:count==14?&hudfourteen_obj:count==13?&hudthirteen_obj:count==12?&hudtwelve_obj:count==11?&hudeleven_obj:count==10?&hudten_obj:count==9?&hudnine_obj:count==8?&hudeight_obj:count==7?&hudseven_obj:count==6?&hudsix_obj:count==5?&hudfive_obj:count==4?&hudfour_obj:count==3?&hudthree_obj:count==2?&hudtwo_obj:&hudone_obj;
    if(shown_gems!=count){obj_tiles(digit,704);shown_gems=count;}
    obj_show(3,digit,count>=10?121:129,27,0,704,0,0);
   }else{obj_hide(2);obj_hide(3);}
   // Every world actor has a stable OAM slot and its own position/state.
   // Render by actual camera bounds, not by player region; no disappearing
   // guards, statues, skulls or birds when two share the same screen.
   int finish_only=cy<=-1210&&cx>=1600;
   if(finish_only&&!finish_only_last){for(int j=32;j<47;j++)obj_hide(j);for(int j=48;j<=58;j++)obj_hide(j);for(int j=60;j<=61;j++)obj_hide(j);for(int j=63;j<=69;j++)obj_hide(j);for(int j=76;j<=81;j++)obj_hide(j);for(int j=84;j<=89;j++)obj_hide(j);for(int j=91;j<=115;j++)obj_hide(j);}
   finish_only_last=finish_only;
   if(!finish_only){
   for(int i=0;i<5;i++){
    Bird*b=&birds[i];const ObjPose*bp=b->state==0?&birdrest_obj:(tick&8?&birdflya_obj:&birdflyb_obj);
    if(b->state==2)obj_hide(48+i);
    else obj_show(48+i,bp,b->x>>8,b->y>>8,b->vx<0,0,cx,cy);
   }
   if(!(skulls&1))obj_show(53,tick&8?&skulla_obj:&skullb_obj,827,-640,0,0,cx,cy);else obj_hide(53);
   if(checkpoint)obj_show(54,&statue_obj,1170,-606,0,0,cx,cy);else obj_hide(54);
   obj_hide(4);obj_hide(5);obj_hide(10);
   obj_show(32,guard==2?&guarddown_obj:guard==1?guard_attack_pose(guardtimer):&guard_obj,guard==2?392:394,-79,0,0,cx,cy);
   obj_show(33,guard2==2?&guarddown_obj:guard2==1?guard_attack_pose(guardtimer2):&guard_obj,guard2==2?414:406,-174,1,0,cx,cy);
   obj_show(34,mace==2?&macedown_obj:mace==1?&maceraise_obj:&maceidle_obj,793,-218,mace==0,0,cx,cy);
   obj_show(35,guard4==2?&guarddown_obj:guard4==1?guard_attack_pose(gt4):(tick&8?&guardwalk_obj:&guard_obj),guard4x,floor_level(guard4x,7),guard4dir<0,0,cx,cy);
   obj_show(36,guard5==2?&guarddown_obj:guard5==1?guard_attack_pose(gt5):&guard_obj,1215,-242,1,0,cx,cy);
   obj_show(37,guard6==2?&guarddown_obj:guard6==1?guard_attack_pose(gt6):(tick&8?&guardwalk_obj:&guard_obj),guard6x,floor_level(guard6x,14),guard6dir<0,0,cx,cy);
   obj_show(38,guard7==2?&guarddown_obj:guard7==1?guard_attack_pose(gt7):&guard_obj,775,-414,0,0,cx,cy);
   obj_show(39,(last_kill_pos==8&&hitfx)?&guardflash_obj:guard8==2?&guarddown_obj:guard8==1?guard_attack_pose(gt8):&guard_obj,748,-518,0,0,cx,cy);
   obj_show(40,(last_kill_pos==9&&hitfx)?&guardflash_obj:guard9==2?&guarddown_obj:guard9==1?guard_attack_pose(gt9):&guard_obj,945,-640,1,0,cx,cy);
   obj_show(41,drum_hit?&guardflash_obj:guard10==2?&drumdown_obj:guard10==1?&drumfront_obj:&drumidle_obj,guard10?1508:1507,guard10?-596:-627,0,0,cx,cy);
   obj_show(42,mace_hit?&guardflash_obj:guard11==2?&macedown_obj:guard11==1?&maceraise_obj:&maceidle_obj,1674,-684,0,0,cx,cy);
   obj_show(43,boar1==2?&boardown_obj:boar1dir<0?(tick&8?&boarleft_obj:&boarright_obj):(tick&8?&boarright_obj:&boarleft_obj),boar1x,-675,boar1!=2&&((boar1dir<0&&!(tick&8))||(boar1dir>0&&!(tick&8))),0,cx,cy);
   obj_show(44,boar2==2?&boardown_obj:boar2dir<0?(tick&8?&boarleft_obj:&boarright_obj):(tick&8?&boarright_obj:&boarleft_obj),boar2x,-675,boar2!=2&&((boar2dir<0&&!(tick&8))||(boar2dir>0&&!(tick&8))),0,cx,cy);
   const ObjPose*rp1=reach1hit?&reachstagger_obj:reach1==2?&reachfallen_obj:reach1timer>=25&&reach1timer<35?&reachextend_obj:reach1timer>=14&&reach1timer<25?&reachwind_obj:&reachidle_obj;
   if(reach1!=2||reach1fall<100){
    if(rp1==&reachextend_obj||rp1==&reachstagger_obj)obj_quad(45,76,rp1==&reachextend_obj?split_reachextend:split_reachstagger,reach1x,reach1y,0,cx,cy);
    else{obj_show(45,rp1,reach1x,reach1y,0,0,cx,cy);obj_clear_parts(76);}
   }else{obj_hide(45);obj_clear_parts(76);}
   const ObjPose*rp2=reach2hit?&reachstagger_obj:reach2==2?&reachfallen_obj:reach2timer>=25&&reach2timer<35?&reachextend_obj:reach2timer>=14&&reach2timer<25?&reachwind_obj:&reachidle_obj;
   if(rp2==&reachextend_obj||rp2==&reachstagger_obj)obj_quad(46,79,rp2==&reachextend_obj?split_reachextend:split_reachstagger,reach2x,-956,reach2dir<0,cx,cy);
   else{obj_show(46,rp2,reach2x,-956,reach2dir<0,0,cx,cy);obj_clear_parts(79);}
   if(skull_fx)obj_show(63,skull_fx>15?&skulldissolvea_obj:&skulldissolveb_obj,skull_fx_x,skull_fx_y,0,0,cx,cy);else obj_hide(63);
   if(!(skulls&2))obj_show(55,tick&8?&skulla_obj:&skullb_obj,2067,-829,0,0,cx,cy);else obj_hide(55);
   if(!(skulls&4))obj_show(84,tick&8?&skulla_obj:&skullb_obj,1295,-857,0,0,cx,cy);else obj_hide(84);
   if(highbird<2)obj_show(85,highbird?&ridgebirdfly_obj:&ridgebird_obj,highbirdx,highbirdy,0,0,cx,cy);else obj_hide(85);
   if(ridge_bird<2)obj_show(58,ridge_bird?&ridgebirdfly_obj:&ridgebird_obj,ridge_bx,ridge_by,0,0,cx,cy);else obj_hide(58);
   tree_pose=(tick/10)&3;if(tree_pose==3)tree_pose=1;
   
   const ObjPose*tr=tree_pose==0?&treetrunk0_obj:tree_pose==1?&treetrunk1_obj:&treetrunk2_obj;
   const ObjPose*const*tp=tree_pose==0?split_treetop0:tree_pose==1?split_treetop1:split_treetop2;
   obj_quad(56,64,tp,2159,-833,0,cx,cy);obj_show(57,tr,2159,-833,0,0,cx,cy);
   obj_quad(60,67,tp,1095,-631,0,cx,cy);obj_show(61,tr,1095,-631,0,0,cx,cy);
   }
   // Source dim starts ~256.733s; the first two small original swirls
   // appear at 257.067 and 257.133, followed by the larger source cels.
   const ObjPose*const* waterparts=0;int wx=px,wy=py-29,wflip=face<0;
   if(spell_age>=21&&spell_age<84){
     if(spell_age<25)waterparts=split_waterearlya;
     else if(spell_age<29)waterparts=split_waterearlyb;
     else if(spell_age<35)waterparts=split_waterswirl;
     else if(spell_age<47)waterparts=split_waterrisea;
     else if(spell_age<53)waterparts=split_waterriseb;
     else if(spell_age<59)waterparts=split_watera;
     else if(spell_age<65)waterparts=split_waterrisec;
     else if(spell_age<71)waterparts=split_waterb;
     else if(spell_age<77)waterparts=split_waterlift;
     else if(spell_age<81)waterparts=split_watercol;
     else waterparts=split_watertrails;
     if(spell_age>=71&&wy-cy>67)wy=cy+67;
   }
   if(spell_age>=100&&spell_target){
     // The actual impact was cropped by the recording's right edge;
     // retain the prior source-spirit approximation until clean footage.
     waterparts=(tick&8)?split_watera:split_waterb;wflip=0;
     wx=spell_target==10?2404:spell_target>=7?latebx[spell_target-7]:spell_target==6?1090:spell_target==5?highguardx:spell_target==4?reach2x:spell_target==3?reach1x:spell_target==2?boar2x:boar1x;
     wy=spell_target==10?-1272:spell_target==9?-1230:spell_target>=7?-1309:spell_target==6?-1170:spell_target==5?-1082:spell_target==4?-956:spell_target==3?-858:-675;
   }
   if(waterparts)obj_quad(59,73,waterparts,wx,wy,wflip,cx,cy);
   else{obj_hide(59);obj_clear_parts(73);}
   int climb_pose=0;const ObjPose*s=&idle_obj;
   if(mode==ATTACK){if(ladder_attack&&climb){s=&ladderattack_obj;anim_index=13;}else if(!ground){
     // Video 352.200 drawn-back sword, 352.233 broad arc, then source
     // swing follow-through. Hit test still uses original attack==16.
     s=attack>=16?&airwind_obj:attack>=10?&airarc_obj:&airslash_obj;
     anim_index=attack>=16?29:attack>=10?30:23;
    }
    else{s=attack>16?&swordwind_obj:attack>11?&attack_obj:attack>5?&slashfollow_obj:&swingb_obj;anim_index=attack>16?32:attack>11?5:attack>5?24:6;}}
   else if(mode==CAST){s=spell_age<12?&castprepare_obj:spell_age<21||spell_age>=174?&castgesture_obj:&castwater_obj;anim_index=22;}
   else if(mode==TIPTOE){s=tick&8?&tipa_obj:&tipb_obj;anim_index=14;}
   else if(mode==CHARGE){s=&charge_obj;anim_index=7;}
   else if(mode==GRAB&&grab>=2){s=pull>=8?&pullb_obj:pull>0?&pulla_obj:&hang_obj;anim_index=pull>=8?12:pull>0?11:10;}
   else if(mode==CLIMB){
     int top=(iabs(px-1292)<15)?-1082:(iabs(px-1245)<15)?-955:(iabs(px-1628)<15)?-953:(iabs(px-2130)<15)?-824:(iabs(px-1418)<15)?floor_level(1418,22):(iabs(px-775)<15)?-518:(iabs(px-395)<15)?-174:86;
     int d=py-top;
     if(d<9){s=&climbtopc_obj;climb_pose=6;}
     else if(d<19){s=&climbtopb_obj;climb_pose=5;}
     else if(d<30){s=&climbtopa_obj;climb_pose=4;}
     else{int phase=(iabs(py)/5)&3;s=phase==0?&climba_obj:phase==2?&climbc_obj:&climbb_obj;climb_pose=phase==0?1:phase==2?3:2;}
     anim_index=14+climb_pose;
   }else if(mode==GRAB)s=&climb_obj;else if(mode==AIR){s=vy<0?&jumpb_obj:&jump_obj;anim_index=vy<0?8:9;}else if(mode==CRAWL)s=tick&8?&crawla_obj:&crawlb_obj;else if(mode==WALK){int f=(tick>>2)&3;s=f==0?&walka_obj:f==1?&walkb_obj:f==2?&walkc_obj:&walk_obj;anim_index=f+1;}else {s=(tick&127)>=112?&idlealt_obj:&idle_obj;anim_index=0;}
   if(land_age>0&&ground&&!clear_age&&tut_page<0&&(mode==IDLE||mode==WALK)){
    s=&landpose_obj;anim_index=31;
   }
   if(previous!=s){obj_tiles(s,512);previous=s;}
   // Source recoil does not alter physics. First 12 invulnerability ticks
   // alternate the two observed ground reactions, then restore input pose.
   if(!clear_age&&tut_page<0&&ground&&!climb&&!grab&&!crawl&&!spell_age&&!charging&&invuln>=28){
    s=invuln>=34?&hurta_obj:&hurtb_obj;anim_index=invuln>=34?25:26;
   }
   if(clear_age>=42){s=clear_age<48?&victorystart_obj:&victory_obj;anim_index=clear_age<48?27:28;}
   // Lower corridor source top is near y=98 but grounded boot tips are
   // y=103-104. Align visual pivot only; collision remains at the measured
   // top and other terrain, ladders and save coordinates are untouched.
   int drawpy=py+(ground&&surface==49?5:0);
   if(s==&hurta_obj||s==&hurtb_obj)obj_quad(0,70,s==&hurta_obj?split_hurta:split_hurtb,px,drawpy,face<0,cx,cy);
   else if(s==&airwind_obj||s==&airarc_obj||s==&landpose_obj)
    obj_quad(0,70,s==&airwind_obj?split_airwind:s==&airarc_obj?split_airarc:split_landpose,px,drawpy,face<0,cx,cy);
   else if(s==&swordwind_obj)obj_quad(0,70,split_swordwind,px,drawpy,face<0,cx,cy);
   else if(s==&victorystart_obj)obj_quad(0,70,split_victorystart,px,drawpy,0,cx,cy);
   else
   if(s==&victory_obj)obj_quad(0,70,split_victory,px,drawpy,0,cx,cy);
   else if(s==&castwater_obj||s==&castprepare_obj||s==&castgesture_obj)obj_quad(0,70,s==&castprepare_obj?split_castprepare:s==&castgesture_obj?split_castgesture:split_castwater,px,drawpy,face<0,cx,cy);
   else if(s==&airslash_obj||s==&slashfollow_obj||s==&attack_obj||s==&jumpb_obj||s==&jump_obj){const ObjPose*const* pp=s==&airslash_obj?split_airslash:s==&slashfollow_obj?split_slashfollow:s==&attack_obj?split_attack:s==&jumpb_obj?split_jumpb:split_jump;obj_quad(0,70,pp,px,drawpy,face<0,cx,cy);}
   else{obj_show(0,s,px,drawpy,mode==CLIMB?0:(mode==GRAB&&grab>=2)?face>0:face<0,512,cx,cy);obj_clear_parts(70);}
   if(!finish_only){if(highguard==2&&!highguardhit){obj_show(86,&macedown_obj,highguardx,-1082,0,0,cx,cy);obj_clear_parts(87);}
   else obj_quad(86,87,highguardhit?split_guardflash:highguardtimer>=19&&highguardtimer<34?split_maceraise:split_maceidle,highguardx,-1082,highguarddir<0,cx,cy);}
   if(!owl_tut){obj_show(47,&owlrest_obj,1569,-845,0,0,cx,cy);obj_hide(62);}
   else if(owl_pose==0){obj_show(47,&owluptop_obj,owl_x,owl_y,owl_face>0,0,cx,cy);obj_show(62,&owlupbottom_obj,owl_x,owl_y,owl_face>0,0,cx,cy);}
   else if(owl_pose==1){obj_show(47,&owlfold_obj,owl_x,owl_y,owl_face>0,0,cx,cy);obj_hide(62);}
   else{obj_show(47,&owldowntop_obj,owl_x,owl_y,owl_face>0,0,cx,cy);obj_show(62,&owldownbottom_obj,owl_x,owl_y,owl_face>0,0,cx,cy);}
   if(!finish_only){if(!(skulls&8))obj_show(91,tick&8?&skulla_obj:&skullb_obj,1234,-1270,0,0,cx,cy);else obj_hide(91);
   // Each suspended object owns a stable independent OAM slot.
   for(int si=0;si<4;si++)obj_quad(92+si,104+si*3,sack_parts[sack_phase(tick,si)],sack_x[si],sack_y[si],0,cx,cy);
   for(int bi=0;bi<3;bi++){int bx=bi==0?1308:bi==1?1404:1424,by=bi==0?-1270:floor_level(bx,45);
    if(fb_age[bi]>=100)obj_hide(96+bi);else obj_show(96+bi,fb_age[bi]?&ridgebirdfly_obj:&ridgebird_obj,bx+fb_age[bi],by-fb_age[bi]*2,0,0,cx,cy);}
   if(wallguard==2&&!wallhit&&wallfall>=28){obj_hide(99);obj_clear_parts(100);}
   else if(wallguard==2){obj_quad(99,100,split_wallfallen,1090+wallfall/2,-1170+wallfall*2,0,cx,cy);}
   else if(walltimer>=28&&walltimer<41){obj_quad(99,100,split_wallextend,1090,-1170,0,cx,cy);}
   else if(walltimer>=16&&walltimer<28){obj_quad(99,100,split_wallwind,1090,-1170,0,cx,cy);}
   else obj_quad(99,100,split_wallidle,1090,-1170,0,cx,cy);
   if(wallshot)obj_show(103,&wallshot_obj,wallshotx>>8,wallshoty>>8,0,0,cx,cy);else obj_hide(103);}
   finaltree_pose=(tick/8)%4;if(finaltree_pose==3)finaltree_pose=1;
   // Slots 4/5 were unused, clear every frame, then draw independent
   // actual source impact stars over the tan boars (not replacing them).
   obj_hide(4);obj_hide(5);spark_mask=0;
   if(cy<-1130&&cx>=1260){
    for(int z=0;z<2;z++){
     const ObjPose*const* pp=lateboar[z]==2?split_tanboardown:(tick&8?split_tanboara:split_tanboarb);
     obj_quad(32+z,z?11:6,pp,latebx[z],floor_level(latebx[z],47),latebd[z]>0,cx,cy);
     if(latehit[z]>=5&&obj_show(4+z,&tanstars_obj,latebx[z]+(latebd[z]>0?13:-13),-1309-19,latebd[z]>0,0,cx,cy))spark_mask|=1u<<z;
    }
    if(lateboar[2]==2){obj_hide(34);obj_clear_parts(20);}
    else obj_quad(34,20,latehit[2]?split_darkboarflash:(tick&8?split_darkboara:split_darkboarb),latebx[2],-1230,latebd[2]>0,cx,cy);
    const ObjPose*const* tr=finaltree_pose==0?split_finaltree0:finaltree_pose==1?split_finaltree1:split_finaltree2;
    obj_quad(35,23,tr,1780,-1315,0,cx,cy);
    // Final island corpse remains on the platform, then blinks away
    // as in the actual 364.4-365.5 sequence (never sinks through rock).
    if(endguard==2&&(endfall>=66||(endfall>=32&&(endfall&4)))){obj_hide(36);obj_clear_parts(26);}
    else if(endguard==2)obj_quad(36,26,split_finalguarddown,2404,-1272,0,cx,cy);
    else if(endhit>=5)obj_quad(36,26,split_finalguardflash,2404,-1272,0,cx,cy);
    else if(endtimer>=28&&endtimer<41)obj_quad(36,26,split_wallextend,2404,-1272,0,cx,cy);
    else if(endtimer>=16&&endtimer<28)obj_quad(36,26,split_wallwind,2404,-1272,0,cx,cy);
    else obj_quad(36,26,split_finalguardidle,2404,-1272,0,cx,cy);
    if(!(gems&2097152))obj_show(37,&gem_obj,1938,-1318,0,0,cx,cy);else obj_hide(37);
    if(endshot)obj_show(38,&wallshot_obj,endshotx>>8,endshoty>>8,0,0,cx,cy);else obj_hide(38);
   }
   int dialogue_window=obj_dialogue(tut_page);
   obj_end(climb_pose,front,checkpoint_flash?checkpoint_brightness(flash):flash,spell_age,dialogue_window);
   // Only persist safe grounded positions, never midair or hanging/crawling
   // under damaging roots. Auto-checkpoint when the guard is defeated and
   // when the next upper shelf is first reached.
   if(ground&&surface>=0&&!(surface==3&&px>=582&&px<=665)&&!(surface==13&&!lever&&px<976)&&!(surface==13&&px>=910&&px<=1008)){safe_x=px;safe_y=py;safe_surface=surface;}
   int packed_guard=guard|(guard2<<2)|(mace<<4)|(guard4<<6)|(guard5<<8)|(guard6<<10)|(guard7<<12)|(guard8<<14)|(guard9<<16)|(guard10<<18)|(guard11<<20)|(boar1<<22)|(boar2<<24)|(reach1<<26)|(reach2<<28);
   int latepack=lateboar[0]|(lateboar[1]<<2)|(lateboar[2]<<4)|(endguard<<6);
   if(clear_age>=112&&active_slot>=0){
    int b=(birds[0].state?1:0)|(birds[1].state?2:0)|(birds[2].state?4:0)|(birds[3].state?8:0)|(birds[4].state?16:0)|(highguard<<5)|(highbird?128:0)|(wallguard<<8)|(finalbirds<<10)|(lateboar[0]<<13)|(lateboar[1]<<15)|(lateboar[2]<<17)|(endguard<<19);
    if(commit(active_slot,slots,&valid,safe_x,safe_y,safe_surface,gems,packed_guard,hits,cliff,b,finish_frames,campaign_flags(energy,health,items,tut_done,wounded,lever,lever_tut,checkpoint,cp_tut,extra_items,gate_closed,tip_tut,drum_wounds,magic_tut,heart3,ridge_bird,blue4,owl_tut)|LEVEL1_CLEARED,skulls)){
     menu_saved++;slot=active_slot;gameframes=finish_frames;game_audio_stop(&gameaudio);menu_audio_stop(&menu_audio);scene=RESULTS;results_audio_started=0;dirty=1;
    }else menu_error=1;
   }
   if(scene==PLAY&&(((guard==2&&(old_guard&3)!=2)||(guard2==2&&((old_guard>>2)&3)!=2)||(mace==2&&((old_guard>>4)&3)!=2))||((guard4==2&&((old_guard>>6)&3)!=2)||(guard5==2&&((old_guard>>8)&3)!=2))||((guard6==2&&((old_guard>>10)&3)!=2)||(guard7==2&&((old_guard>>12)&3)!=2))||((guard8==2&&((old_guard>>14)&3)!=2)||(guard9==2&&((old_guard>>16)&3)!=2))||((reach1==2&&((old_guard>>26)&3)!=2)||(reach2==2&&((old_guard>>28)&3)!=2))||((boar1==2&&((old_guard>>22)&3)!=2)||(boar2==2&&((old_guard>>24)&3)!=2))||(wallguard==2&&old_wallguard!=2)||(highguard==2&&old_highguard!=2)||gate_closed!=old_gate||((guard10==2&&((old_guard>>18)&3)!=2)||(guard11==2&&((old_guard>>20)&3)!=2))||checkpoint!=old_checkpoint||did_respawn||lever!=old_lever||(surface==5&&old_surface!=5)||(surface>=6&&old_surface!=surface)||latepack!=old_latepack)){
    int b=(birds[0].state?1:0)|(birds[1].state?2:0)|(birds[2].state?4:0)|(birds[3].state?8:0)|(birds[4].state?16:0)|(highguard<<5)|(highbird?128:0)|(wallguard<<8)|(finalbirds<<10)|(lateboar[0]<<13)|(lateboar[1]<<15)|(lateboar[2]<<17)|(endguard<<19);
    if(commit(active_slot,slots,&valid,safe_x,safe_y,safe_surface,gems,guard|(guard2<<2)|(mace<<4)|(guard4<<6)|(guard5<<8)|(guard6<<10)|(guard7<<12)|(guard8<<14)|(guard9<<16)|(guard10<<18)|(guard11<<20)|(boar1<<22)|(boar2<<24)|(reach1<<26)|(reach2<<28),hits,cliff,b,gameframes,campaign_flags(energy,health,items,tut_done,wounded,lever,lever_tut,checkpoint,cp_tut,extra_items,gate_closed,tip_tut,drum_wounds,magic_tut,heart3,ridge_bird,blue4,owl_tut),skulls))menu_saved++;
    else menu_error=1;
   }
   if(((packed_guard&0x2aaaaaaa)&~(old_guard&0x2aaaaaaa))||((latepack&0xaa)&~(old_latepack&0xaa))||(wallguard==2&&old_wallguard!=2)||(highguard==2&&old_highguard!=2))game_audio_effect(&gameaudio,SFX_HIT);
   else if(ground&&!was_ground&&!grab&&!did_respawn)game_audio_effect(&gameaudio,SFX_LAND);
   if(checkpoint_audio_delay>0&&!--checkpoint_audio_delay)game_audio_effect(&gameaudio,SFX_CHECKPOINT);
   if(spell_age==18)game_audio_effect(&gameaudio,SFX_WATER);
   game_audio_flush(&gameaudio);
   old_guard=packed_guard;old_latepack=latepack;old_highguard=highguard;old_wallguard=wallguard;old_surface=surface;old_lever=lever;old_checkpoint=checkpoint;old_gate=gate_closed;
   bd->camera_x=cx;bd->camera_y=(u32)cy;bd->gems=gems;bd->birds=(birds[0].state)|(birds[1].state<<4);if(!clear_age)gameframes++;bd->game_frames=gameframes;cd->guard=guard;cd->hits=hits;cd->crawl=crawl;cd->cliff=cliff;cd->ladder=surface==5;
  }
  for(int z=0;z<3;z++){en->boar[z]=lateboar[z];en->boar_x[z]=latebx[z];}
  en->guard=endguard;en->guard_hits=endguardhits;en->clear_age=clear_age;en->tree_pose=finaltree_pose;en->tan_spark=spark_mask;en->land_age=land_age;en->cleared=scene==RESULTS||(active_slot>=0&&(slots[active_slot].flags&LEVEL1_CLEARED));
  if(scene==RESULTS){LevelResult v=level_result(&slots[slot]);en->result_seconds=v.seconds;en->result_gems=v.gems;en->result_skulls=v.skull_pickups;en->result_skull_points=v.skull_points;en->result_health=v.health;en->result_energy=v.energy;en->result_rating=v.rating;en->result_defeats=v.defeats;en->guard=(slots[slot].birds>>19)&3;for(int z=0;z<3;z++)en->boar[z]=(slots[slot].birds>>(13+z*2))&3;}
  else{en->result_seconds=en->result_gems=en->result_skulls=en->result_skull_points=en->result_health=en->result_energy=en->result_rating=en->result_defeats=0;}
  fd->wallguard=wallguard;fd->guard_hits=wallhits;fd->shot=wallshot;fd->shot_x=wallshotx>>8;fd->shot_y=wallshoty>>8;fd->sack_hits=sackhits;for(int si=0;si<4;si++){int sp=sack_phase(tick,si);fd->sack_pose[si]=sp;fd->sack_bottom[si]=sack_y[si]+sack_len[sp];}fd->bird_flags=finalbirds;fd->highjump=cliffjump;
  hd->guard=highguard;hd->bird=highbird;hd->bird_x=highbirdx;hd->bird_y=highbirdy;hd->guard_x=highguardx;hd->guard_hits=highhits;hd->branch_climb=branch_climbs;hd->upper_climb=upper_climbs;
  yd->reach1=reach1;yd->reach2=reach2;yd->reach_phase=reach1timer;yd->reach2_phase=reach2timer;yd->blue=blue4;yd->companion=owl_tut;yd->owl_mode=owl_mode;yd->owl_x=(u32)owl_x;yd->owl_y=(u32)owl_y;yd->owl_commands=owl_commands;yd->owl_pose=owl_pose;yd->skull_fx=skull_fx;yd->reach_hits=reach_hits;yd->fall_saved=fall_saved;yd->reach2x=reach2x;
  rd->tutorial=magic_tut;rd->boar1=boar1;rd->boar2=boar2;rd->water_casts=water_casts;rd->spell_age=spell_age;rd->combo_step=combo_step;rd->heart=heart3;rd->tree_pose=tree_pose;rd->bg_x=(cx/2+gameframes/2+278u)%312u;rd->bg_y=clamp(60+cy/16,0,64);rd->bird=ridge_bird;rd->spell_hits=spell_hits;rd->boar1x=boar1x;rd->boar2x=boar2x;
  sd->tutorial=tip_tut;sd->gate=gate_closed;sd->drummer=guard10;sd->mace=guard11;sd->tiptoe=tiptoe;sd->blocks=blocks;sd->wall_hits=wall_hits;sd->ceiling_hits=ceiling_hits;sd->drum_wounds=drum_wounds;sd->gate_uses=gate_uses;sd->surface=(u32)surface;sd->contact_y=surface>=0?(u32)floor_level(x>>8,surface):999;
  kd->checkpoint=checkpoint;kd->tutorial=cp_tut;kd->skulls=skulls;kd->extra_items=extra_items;kd->respawns=respawns;kd->guard8=guard8;kd->guard9=guard9;kd->flash=flash;kd->ladder_attack=ladder_attack;kd->checkpoint_uses=checkpoint_uses;
  ld->lever=lever;ld->lever_tutorial=lever_tut;ld->grab=grab;ld->pull=pull;ld->guard6=guard6;ld->guard7=guard7;ld->bird3=birds[2].state;ld->thorn_hits=thorn_hits;ld->lever_uses=lever_uses;
  game_audio_debug(&gameaudio);
  ed->energy=energy;ed->health=health;ed->item_flags=items;ed->tutorial=tut_done;ed->page=(u32)tut_page;ed->charge=charging;ed->orb=orb;ed->guard4=guard4;ed->guard5=guard5;ed->shots=shots;ed->impacts=impacts;ed->anim=anim_index;ed->game_audio=gameaudio.running;ed->effects=gameaudio.effects;
  ud->guard2=guard2;ud->mace=mace;ud->upper=surface==5||surface==6;ud->loading_count=loading_count;
  md->selection=pick;md->slot=active_slot>=0?(u32)active_slot:(u32)slot;md->valid=valid;md->flags=settings.flags;md->saved=menu_saved;md->error=menu_error;md->menu_audio=menu_audio;md->options_return=op_return;
  for(int i=0;i<3;i++){md->save_seq[i]=slots[i].seq;md->save_gems[i]=slots[i].gems;}
  md->safe_x=safe_x;md->safe_y=safe_y;
  debug->magic=0x53494132;debug->tick=tick;debug->screen=scene;
  debug->x=x>>8;debug->y=y>>8;debug->mode=mode;debug->gem=gem_count(gems);debug->face=face>0;debug->grounded=ground;debug->attack=attack;
 }
}
