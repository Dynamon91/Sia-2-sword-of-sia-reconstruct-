/* Mountain Tops source opening. Source-registered cliff and separate far
 * mountain; all movement is native gameplay. Unseen mechanics are fitted. */
extern const u16 mountain_palette[],mountain_dialogues[];
extern const u8 mountain_near[],mountain_far[],mountain_nestbird[],mountain_nestbird_runs[];
extern const u16 mountain_near_runs[],mountain_near_offs[],mountain_nestbird_offs[],mountain_flight_offs[];
extern const u8 mountain_flight[],mountain_flight_runs[];
extern const u8 mountain49_near[],mountain49_far[],mountain49_guard[],mountain49_guard_runs[],mountain49_skullhud[],mountain49_skullhud_runs[];
extern const u16 mountain49_near_runs[],mountain49_near_offs[],mountain49_guard_offs[],mountain49_skullhud_offs[],mountain49_marker_offs[];
extern const u8 mountain49_marker[],mountain49_marker_runs[];
#define MTN_NEAR_W 2304
#define MTN_NEAR_H 1120
#define MTN_EXT_NEAR_W 3584
#define MTN_EXT_STRIP_W (MTN_EXT_NEAR_W-1024)
#define MTN_EXT_FAR_W 2560
#define MTN_FAR_W 1664
#define MTN_FAR_H 384
#define MTN_MAX_X 3352
#define MTN_LEGACY_MAX_X 1490
#define MTN_CAM_X 3122
#define MTN_LEGACY_CAM_X 1404
#define MTN_CAM_Y 940
#define MTN_VOID_Y 985
#define MTN_PLATFORMS 52
static inline int mtn_is_exterior(int p){return p>=27&&(p<=46||p>=50);}
#define MTN_STATUE_HOME 28
#define MTN_STATUE_X 1393
#define MTN_GEM_LEGACY_MASK 262143u
#define MTN_GEM_MASK 33554431u
_Static_assert(MTN_CAM_X+24+240<=MTN_EXT_NEAR_W,"near horizontal extent");
_Static_assert(MTN_CAM_Y+160<=MTN_NEAR_H,"near row-offset sentinel");
_Static_assert(MTN_CAM_X*2/3+24+240<=MTN_EXT_FAR_W,"far horizontal extent");
_Static_assert(MTN_CAM_Y/5+160<=MTN_FAR_H,"far vertical extent");
typedef struct {u32 magic,parent,bayou,seq,platform,gems,hp,lives,flags,crc,checkpoint_gems,checkpoint_flags,extra_flags,checkpoint_extra_flags,elapsed_ticks;} MountainSave;
_Static_assert(__builtin_offsetof(MountainSave,extra_flags)==48,"Legacy Mountain journal prefix");
_Static_assert(sizeof(MountainSave)==60,"Extended Mountain journal slot");
#define MTN_MAGIC 0x4D544E31u
#define MTN_MAGIC_V2 0x4D544E32u
#define MTN_SRAM ((volatile u8*)0x0E000A00)
#define MTN_SRAM_V2 ((volatile u8*)0x0E000C00)
#define MTN_EXT_SKULL4 1u
#define MTN_EXT_NEST5_DEAD 2u
#define MTN_EXT_FLY6_DEAD 4u
#define MTN_EXT_CLEAR 8u
#define MTN_EXT_EARLY_WHIP_DEAD 16u
#define MTN_EXT_EARLY_ARCH_DEAD 32u
#define MTN_EXT_LOW71_GUARD 64u
#define MTN_EXT_LOW71_ARCH 128u
#define MTN_EXT_LOW71_HEART 256u
#define MTN_EXT_FLAG_MASK (MTN_EXT_LOW71_GUARD|MTN_EXT_LOW71_ARCH|MTN_EXT_LOW71_HEART|MTN_EXT_SKULL4|MTN_EXT_NEST5_DEAD|MTN_EXT_FLY6_DEAD|MTN_EXT_CLEAR|MTN_EXT_EARLY_WHIP_DEAD|MTN_EXT_EARLY_ARCH_DEAD)
#define MTN_DIALOGUE 1u
#define MTN_BIRD_DEAD 2u
#define MTN_FLY_DEAD 4u
#define MTN_GUARD_DEAD 8u
#define MTN_SKULL 16u
#define MTN_BIRD2_DEAD 32u
#define MTN_GUARD2_DEAD 64u
#define MTN_BLUE 128u
#define MTN_GUARD3_DEAD 256u
#define MTN_SKULL2 512u
#define MTN_HEART 1024u
#define MTN_ARCHER_DEAD 2048u
#define MTN_MACE_DEAD 4096u
#define MTN_ARCHER2_DEAD 8192u
#define MTN_RETRY_PENDING 16384u
#define MTN_ARCHER3_DEAD 32768u
#define MTN_NEST3_DEAD 65536u
#define MTN_GREEN4_DEAD 131072u
#define MTN_ARCHER4_DEAD 262144u
#define MTN_MACE2_DEAD 524288u
#define MTN_ARCHER5_DEAD 1048576u
#define MTN_BLUE2 2097152u
#define MTN_STATUE 4194304u
#define MTN_NEST4_DEAD 8388608u
#define MTN_HEART2 16777216u
#define MTN_ARCHGUARD_DEAD 33554432u
#define MTN_LOWGUARD_DEAD 67108864u
#define MTN_SKULL3 134217728u
#define MTN_ARCHER6_DEAD 268435456u
#define MTN_ARCHER7_DEAD 536870912u
#define MTN_CABLEGUARD_DEAD 1073741824u
#define MTN_BLUE3 0x80000000u
#define MTN_FLAG_MASK 0xffffffffu
extern const u8 mountain71_lower_near[],mountain71_lift[],mountain71_lift_runs[];
extern const u16 mountain71_lower_near_runs[],mountain71_lower_near_offs[],mountain71_lift_offs[];
extern const u8 mountain71_base_packed[];extern const u32 mountain71_base_addr[];
extern const u8 mountain70_base_near[],mountain70_base_far[],mountain70_whip[],mountain70_whip_runs[];
extern const u16 mountain70_base_near_offs[],mountain70_base_near_runs[],mountain70_whip_offs[];
extern const u8 mountain69_near[],mountain69_far[],mountain73_fog[];
extern const u16 mountain73_fog_runs[],mountain73_fog_offs[],mountain73_fog_palette[];
extern const u16 mountain69_near_runs[],mountain69_near_offs[];
extern const u8 mountain68_near[],mountain68_far[],mountain68_spin[],mountain68_spin_runs[];
extern const u16 mountain68_near_runs[],mountain68_near_offs[],mountain68_spin_offs[];
extern const u8 mountain72_guard[],mountain72_guard_runs[];
extern const u16 mountain72_guard_offs[];
extern const u8 mountain67_near[],mountain67_far[],mountain67_empty_nest[],mountain67_empty_nest_runs[];
extern const u16 mountain67_near_runs[],mountain67_near_offs[],mountain67_empty_nest_offs[];
extern const u8 mountain66_near[],mountain66_far[],mountain66_board[],mountain66_board_runs[],mountain66_nest_preview[],mountain66_nest_preview_runs[];
extern const u16 mountain66_near_runs[],mountain66_near_offs[],mountain66_board_offs[],mountain66_nest_preview_offs[];
extern const u8 mountain65_near[],mountain65_guard[],mountain65_guard_runs[];
extern const u16 mountain65_near_runs[],mountain65_near_offs[],mountain65_guard_offs[];
extern const u8 mountain64_near[],mountain64_far[],mountain64_board[],mountain64_board_runs[],mountain64_archer[],mountain64_archer_runs[],mountain64_arrow[],mountain64_arrow_runs[];
extern const u16 mountain64_near_runs[],mountain64_near_offs[],mountain64_board_offs[],mountain64_archer_offs[],mountain64_arrow_offs[];
extern const u8 mountain63_near[],mountain63_far[],mountain63_archer[],mountain63_archer_runs[];
extern const u16 mountain63_near_runs[],mountain63_near_offs[],mountain63_archer_offs[];
extern const u8 mountain62_near[],mountain62_far[];
extern const u16 mountain62_near_runs[],mountain62_near_offs[];
extern const u8 mountain60_near[],mountain60_far[],mountain60_legacy[],mountain60_lift[],mountain60_lift_runs[],mountain60_wheel[],mountain60_wheel_runs[],mountain60_guard[],mountain60_guard_runs[];
extern const u16 mountain60_near_runs[],mountain60_near_offs[],mountain60_legacy_runs[],mountain60_legacy_offs[],mountain60_lift_offs[],mountain60_wheel_offs[],mountain60_guard_offs[];
extern const u8 mountain59_legacy[];
extern const u16 mountain59_legacy_runs[],mountain59_legacy_offs[];
extern const u8 mountain59_near[],mountain59_far[],mountain59_guard[],mountain59_guard_runs[];
extern const u16 mountain59_near_runs[],mountain59_near_offs[],mountain59_guard_offs[];
extern const u8 mountain58_near[],mountain58_far[],mountain58_board[],mountain58_board_runs[];
extern const u16 mountain58_near_runs[],mountain58_near_offs[],mountain58_board_offs[];
extern const u8 mountain57_near[],mountain57_far[],mountain57_statue[],mountain57_statue_runs[],mountain57_sparkle[],mountain57_sparkle_runs[];
extern const u16 mountain57_near_runs[],mountain57_near_offs[],mountain57_statue_offs[],mountain57_sparkle_offs[];
extern const u8 mountain56_far[],mountain56_near[],mountain56_green[],mountain56_green_runs[],mountain56_archer[],mountain56_archer_runs[],mountain56_mace[],mountain56_mace_runs[];
extern const u16 mountain56_near_runs[],mountain56_near_offs[],mountain56_green_offs[],mountain56_archer_offs[],mountain56_mace_offs[];
extern const u8 mountain55_near[],mountain55_far[],mountain55_archer[],mountain55_archer_runs[],mountain55_nest[],mountain55_nest_runs[],mountain55_guard[],mountain55_guard_runs[];
extern const u16 mountain55_near_runs[],mountain55_near_offs[],mountain55_archer_offs[],mountain55_nest_offs[],mountain55_guard_offs[];
extern const u8 mountain54_far[],mountain54_perch[],mountain54_perch_runs[];
extern const u16 mountain54_perch_offs[];
extern const u8 mountain54_death[],mountain54_death_runs[],mountain54_arrow[],mountain54_arrow_runs[],mountain54_life[],mountain54_life_runs[],mountain54_archer[],mountain54_archer_runs[];
extern const u16 mountain54_death_offs[],mountain54_arrow_offs[],mountain54_life_offs[],mountain54_archer_offs[];
extern const u8 mountain53_near[],mountain53_far[],mountain53_mace[],mountain53_mace_runs[],mountain53_archer[],mountain53_archer_runs[],mountain53_stars[],mountain53_stars_runs[];
extern const u16 mountain53_near_runs[],mountain53_near_offs[],mountain53_mace_offs[],mountain53_archer_offs[],mountain53_stars_offs[];
extern const u8 mountain52_near[],mountain52_far[],mountain52_archer[],mountain52_archer_runs[],mountain52_arrow[],mountain52_arrow_runs[];
extern const u16 mountain52_near_runs[],mountain52_near_offs[],mountain52_archer_offs[],mountain52_arrow_offs[];
extern const u8 mountain51_near[],mountain51_far[],mountain51_guard[],mountain51_guard_runs[];
extern const u16 mountain51_near_runs[],mountain51_near_offs[],mountain51_guard_offs[];
extern const u8 mountain50_near[],mountain50_guard[],mountain50_guard_runs[];
extern const u16 mountain50_near_runs[],mountain50_near_offs[],mountain50_guard_offs[];
// Two disjoint, compatible journal generations. The old 48-byte
// bank remains byte-for-byte untouched until genuine new cave content
// requires a larger record. New generation has an independent magic and
// CRC over all 60 bytes; the older valid bank remains a fallback.
static u32 mtn_crc(const MountainSave*r){
 if(r->magic==MTN_MAGIC&&!(r->flags&MTN_STATUE))return bayou_hash(r,36);
 MountainSave a=*r;a.crc=0;return bayou_hash(&a,r->magic==MTN_MAGIC?48u:sizeof(a));
}
static volatile u8*mtn_bank_ptr(int slot,int bank){
 return bank<2?MTN_SRAM+slot*96+bank*48:MTN_SRAM_V2+slot*120+(bank-2)*60;
}
static int mtn_load(int slot,u32 parent,u32 bayou,MountainSave*r){
 int best=-1;
 for(int bank=0;bank<4;bank++){
  MountainSave a={0};u8*d=(u8*)&a;volatile u8*p=mtn_bank_ptr(slot,bank);
  unsigned n=bank<2?48u:sizeof(a),mask=bank<2?MTN_GEM_LEGACY_MASK:MTN_GEM_MASK;
  for(unsigned i=0;i<n;i++)d[i]=p[i];
  if(a.magic!=(bank<2?MTN_MAGIC:MTN_MAGIC_V2)||a.parent!=parent||a.bayou!=bayou||a.platform>=(bank<2?44u:MTN_PLATFORMS)||(a.gems&~mask)||a.hp>5||a.lives>3||(a.flags&~MTN_FLAG_MASK)||(a.extra_flags&~MTN_EXT_FLAG_MASK)||a.elapsed_ticks>5184000u||a.crc!=mtn_crc(&a))continue;
  if((a.flags&MTN_STATUE)&&((a.checkpoint_gems&~mask)||(a.checkpoint_flags&~MTN_FLAG_MASK)||(a.checkpoint_extra_flags&~MTN_EXT_FLAG_MASK)||!(a.checkpoint_flags&MTN_STATUE)||(a.checkpoint_flags&MTN_RETRY_PENDING)))continue;
  if((a.extra_flags&MTN_EXT_CLEAR)&&a.platform!=46)continue;
  if(a.checkpoint_extra_flags&MTN_EXT_CLEAR)continue;
  if(!(a.flags&MTN_STATUE))a.checkpoint_gems=a.checkpoint_flags=a.checkpoint_extra_flags=0;
  if(best<0||(int)(a.seq-r->seq)>0){*r=a;best=bank;}
 }
 if(best<0)*r=(MountainSave){MTN_MAGIC,parent,bayou,0,0,0,5,3,0,0,0,0,0,0,0};
 return best;
}
static void mtn_save(int slot,MountainSave*r,int*bank){
 int ext=*bank>=2||r->platform>=44||((r->gems|r->checkpoint_gems)&~MTN_GEM_LEGACY_MASK)||r->extra_flags||r->checkpoint_extra_flags;
 int dst=ext?(*bank>=2?*bank^1:2):(*bank<0?0:*bank^1);r->magic=ext?MTN_MAGIC_V2:MTN_MAGIC;r->seq++;r->crc=mtn_crc(r);
 volatile u8*p=mtn_bank_ptr(slot,dst);const u8*q=(const u8*)r;unsigned n=ext?sizeof(*r):(r->flags&MTN_STATUE)?48u:40u;
 for(unsigned i=0;i<4;i++)p[i]=0;
 for(unsigned i=4;i<n;i++)p[i]=q[i];
 for(unsigned i=0;i<4;i++)p[i]=q[i];
 *bank=dst;
}
static const int mtn_lo[MTN_PLATFORMS]={4,48,1,1,205,100,3,3,70,158,3,265,76,356,451,587,659,717,888,1023,1190,1202,1264,1264,1157,1262,1280,1244,1341,1441,1874,1812,1765,1696,1653,1686,1674,1801,1865,1921,2004,2122,2115,2206,2440,2541,3292,143,298,421,2424,2320},mtn_hi[MTN_PLATFORMS]={112,129,94,189,296,151,46,235,123,211,235,312,418,429,551,625,716,887,1022,1128,1245,1263,1480,1476,1471,1427,1475,1340,1440,1594,2010,1863,1809,1753,1699,1763,1785,1856,1920,2003,2060,2178,2169,2269,2730,2772,3352,255,372,478,2639,2386};
static const int mtn_home[MTN_PLATFORMS]={31,77,70,26,238,126,24,90,104,181,64,285,242,392,480,606,681,722,930,1055,1196,1233,1392,1433,1248,1278,1375,1298,1393,1558,1918,1837,1787,1726,1675,1750,1748,1828,1900,1952,2032,2150,2146,2235,2446,2568,3320,206,330,450,2610,2353};
static int mtn_feet(int p,int x){
 if(p==0)return 98+clamp((x-86)/3,0,9);
 if(p==1)return 159+clamp((x-105)/5,0,5);
 if(p==2)return 252;
 if(p==3)return 373+clamp((x-43)/4,0,30);
 if(p==4)return 475+clamp((x-244)/10,0,5);
 if(p==5)return 490;
 if(p==6)return 500;
 if(p==7)return 566+clamp(x/6,0,13);
 if(p==8||p==9)return 681;
 if(p==11)return 696;
 if(p==13)return 770;
 if(p==14)return 885+clamp((x-478)/17,0,4);
 if(p==15)return 890;
 if(p==16)return 891;
 if(p==17){
  // F1850/1870/1880/1920 source crest/feet. Rise at the lip and
  // gradual descent to the attached board, no flat substitute floor.
  if(x<=730)return 891-(x-717)*2/13;
  if(x<=755)return 889+(x-730)*4/25;
  if(x<=804)return 893+(x-755)*9/49;
  if(x<=845)return 902+(x-804)*4/41;
  return 906+(x-845)/42;
 }
 if(p==18){
  if(x<=955)return 907+(x-888)*2/67;
  if(x<=1007)return 909-(x-955)*2/52;
  return 907-(x-1007)*9/15;
 }
 if(p==19){
  if(x<=1040)return 898-(x-1023)*8/17;
  if(x<=1067)return 890+(x-1040)/27;
  return 891+clamp((x-1067)/9,0,6);
 }
 if(p==20)return 990;
 if(p==21){
  if(x<=1230)return 899+(x-1202)*3/28;
  if(x<=1250)return 902-(x-1230)*2/20;
  return 900-(x-1250)*6/13;
 }
 if(p==22){
  // F8970–9015 actual cave deck rises to fifth ladder.
  if(x<=1282)return 894-(x-1264)*6/18;
  if(x<=1320)return 888+(x-1282)*7/38;
  if(x<=1350)return 895-(x-1320)/30;
  if(x<=1365)return 894-(x-1350)*2/15;
  if(x<=1400)return 892-(x-1365)*14/35;
  if(x<=1433)return 878-(x-1400)*10/33;
  return 868+(x-1433)*11/47;
 }
 if(p==23){
  // Source upper ledge, lip west and actual ladder top.
  if(x<=1303)return 765+(x-1264)*9/39;
  if(x<=1345)return 774+(x-1303)*9/42;
  if(x<=1433)return 783+(x-1345)/88;
  return 784+(x-1433)*3/43;
 }
 if(p==24){
  // F9110–9220 registered upper deck: west slope and eastern
  // source archer plateau, not a single flat collision rectangle.
  if(x<=1200)return 661-(x-1157)*15/43;
  if(x<=1260)return 646+(x-1200)*4/60;
  if(x<=1288)return 650+(x-1260)*8/28;
  if(x<=1318)return 658-(x-1288)/30;
  if(x<=1350)return 657+(x-1318)*10/32;
  if(x<=1400)return 667+(x-1350)*12/50;
  return 679+(x-1400)/71;
 }
 if(p==25){
  // F9260/9360/9400 source rocky lip and seventh ladder foot.
  if(x<=1303)return 590-(x-1262)*10/41;
  if(x<=1365)return 580+(x-1303)*5/62;
  if(x<=1395)return 585-(x-1365)*3/30;
  return 582;
 }
 if(p==26){
  // F9440–9500 real board and upper guard/ladder deck.
  if(x<=1345)return 472+(x-1280)*3/65;
  if(x<=1395)return 475+(x-1345)/50;
  return 476+(x-1395)*3/80;
 }
 if(p==27){ // F9520–9540, top of actual eighth hanging ladder
  if(x<=1276)return 369-(x-1244)*9/32;
  if(x<=1318)return 360+(x-1276)*2/42;
  return 362+(x-1318)*4/22;
 }
 if(p==28){ // F9550–9575, real sagging wooden bridge
  if(x<=1378)return 366+(x-1341)*7/37;
  if(x<=1415)return 373;
  return 373-(x-1415)*7/25;
 }
 if(p==29){ // F9590–9770, nest rock and connected fixed board
  if(x<=1470)return 356-(x-1441)*5/29;
  if(x<=1510)return 351+(x-1470)*3/40;
  return 354+(x-1510)*2/84;
 }
 if(p==30){ // F9890–9970 fixed board sag and pink arch shelf.
  if(x<=1890)return 460-(x-1874)*2/16;
  if(x<=1925)return 458+(x-1890)*5/35;
  if(x<=1965)return 463+(x-1925)*3/40;
  return 466-(x-1965)*6/45;
 }
 if(p==31)return 505+clamp((x-1840)/8,0,3); // F9985 rock crest, foot contact
 if(p==32)return 534+clamp((x-1787)/6,0,2); // source spike-rock base
 if(p==33)return 535+clamp((x-1735)/8,0,3); // F10030 plain lower island
 if(p==34)return 560+clamp((x-1674)/7,0,3); // next spiked source island
 if(p==35)return x<1725?734+clamp((x-1686)/12,0,3):737-clamp((x-1725)/12,0,3); // source lower sign ledge
 if(p==36){ // lower wooden deck, F10280/F10320 actual sag
  if(x<=1702)return 797+(x-1674)*2/28;
  if(x<=1730)return 799+(x-1702)/28;
  if(x<=1758)return 800-(x-1730)*3/28;
  return 797+(x-1758)*2/27;
 }
 if(p==37)return 831+clamp((x-1828)/9,0,3); // F10355–10395 lower source island
 if(p==38)return 907+((x<1874||x>1916)?1:0); // directly visible native crest
 if(p==39){ // F10430 source continuous sagging bridge
  if(x<=1944)return 904+(x-1921)*6/23;
  if(x<=1970)return 910+(x-1944)/26;
  if(x<=1990)return 911-(x-1970)*2/20;
  return 909-(x-1990)*5/13;
 }
 if(p==40){ // measured opaque rock crest, not the tall sign
  if(x<=2020)return 893+(x-2004)*6/16;
  if(x<=2035)return 899+(x-2020)/15;
  if(x<=2050)return 900+(x-2035)*6/15;
  return 906+(x-2050)*14/10;
 }
 if(p==41)return 940+((x<2129||x>2173)?2:0); // directly visible source crest
 if(p==42)return 778+((x<2121||x>2165)?3:(x>2155?1:0)); // directly sampled cable island crest
 if(p==43)return 822+clamp((x-2236)/10,0,2); // source spike rock is unsafe
 if(p==44){ // F12240, F12260 and F12290 source left lip / sloping cave floor
  if(x<=2455)return 743;
  if(x<=2470)return 743+(x-2455)*2/15;
  if(x<=2490)return 745+(x-2470)*4/20;
  if(x<=2510)return 749+(x-2490)*8/20;
  if(x<=2538)return 757+(x-2510)*7/28;
  if(x<=2568)return 764+(x-2538)*6/30;
  if(x<=2630)return 770;
  if(x<=2663)return 770-(x-2630)*3/33;
  return 767+clamp((x-2663)/20,0,3);
 }
 if(p==45){ // measured upper shelf F12360–12550, source right pole
  if(x<=2568)return 661+(x-2541)*2/27;
  if(x<=2600)return 663-(x-2568)*3/32;
  if(x<=2640)return 660+(x-2600)/40;
  if(x<=2690)return 661-(x-2640)*2/50;
  if(x<=2720)return 659-(x-2690)*5/30;
  if(x<=2760)return 654+(x-2720)/40;
  return 655+(x-2760)*2/12;
 }
 if(p==46){ // actual source final rock shelf, raised rear rock is not solid
  if(x<=3296)return 646-(x-3292)*7/4;
  if(x<=3300)return 639-(x-3296)*3/4;
  if(x<=3308)return 636-(x-3300)*3/8;
  if(x<=3311)return 633;
  if(x<=3328)return 633-((x-3311)/5>1?1:(x-3311)/5);
  if(x<=3338)return 632+(x-3328)*4/10;
  return 636+(x-3338)*5/22;
 }
 // Source F2360/2605 upper cliff/wood, F2465 static suspended board,
 // F2510/2540 isolated archer island. These are legacy-camera terrain.
 if(p==47){if(x<179)return 210+(x-143)*3/36;return 214+(x-179)/76;}
 if(p==48)return 223+((x<303||x>367)?1:0);
 if(p==49)return 291+((x<426||x>473)?1:0);
 if(p==50){ // tracked source lower cave ledge and fixed wooden deck
  if(x<=2450)return 881+(x-2424)*3/26;
  if(x<=2480)return 884+(x-2450)*6/30;
  if(x<=2510)return 890+(x-2480)*12/30;
  if(x<=2530)return 902+(x-2510)*5/20;
  if(x<=2572)return 907-(x-2530)*11/42;
  return 896;
 }
 if(p==51)return 884+((x<2325||x>2381)?1:0);
 if(p==12){
  // F1400/F1420 lower left rock crest, F1280/F1270 spike slope.
  if(x<=100)return 883;
  if(x<=145)return 883-(x-100)*15/45;
  if(x<=220)return 868;
  if(x<=277)return 868-(x-220)*18/57;
  if(x<=392)return 850+(x-277)*2/115;
  return 852+(x-392)*2/26;
 }
 // Source slope crest sampled at actual screen landmarks.
 if(x<22)return 727;
 if(x<120)return 727+(x-22)*34/98;
 return 761+(x-120)*14/115;
}
// Source right-hand silhouette of lower left wall, sampled at
// 10-world-pixel vertical intervals from registered near art.
static int mtn_wall60(int y){
 static const short edge[28]={1576,1563,1571,1579,1586,1590,1585,1579,1578,1578,1575,1566,1535,1527,1525,1523,1525,1526,1529,1532,1537,1540,1545,1544,1538,1532,1526,1520};
 if(y<470||y>740)return 1450;
 int i=(y-470)/10;return edge[i];
}
static const int mtn_ladder_platform[10]={1,2,7,13,23,24,26,27,45,44};
static const int mtn_ladderx[10]={76,20,105,392,1433,1288,1395,1298,2568,2630},mtn_laddertop[10]={159,252,579,770,784,658,476,361,663,770},mtn_ladderend[10]={252,308,638,852,868,720,582,437,770,869};
static int mtn_select(int enabled){
 int page=0,run=0;unsigned held=(~REG_KEYINPUT)&1023;
 for(;;){
  BLDCNT=0;BLDY=0;mountain_map_draw(page);debug->screen=page?20:19;debug->mode=page;
  mountain_map_audio_start(page,enabled,&run);
  for(;;){
   wait_vblank();mountain_map_audio_tick(page,&run);
   unsigned k=(~REG_KEYINPUT)&1023,press=k&~held;held=k;
   if(press&(KA|KSTART)){page++;break;}if(press&KB){page--;break;}
  }
  if(page>=2){
   debug->screen=23;
   for(int f=0;f<6;f++){
    debug->mode=f;mountain_map_zoom_draw(f);
    for(int j=0;j<4;j++){wait_vblank();mountain_map_audio_tick(1,&run);}
   }
   for(int f=0;f<=16;f+=4){wait_vblank();BLDCNT=0x00FF;BLDY=f;mountain_map_audio_tick(1,&run);}
   menu_audio_stop(&run);BLDCNT=0;BLDY=0;return 1;
  }
  menu_audio_stop(&run);if(page<0)return 0;
  for(int f=0;f<=16;f+=2){wait_vblank();BLDCNT=0x00FF;BLDY=f;}BLDCNT=0;BLDY=0;
  if(page>=2)return 1;
 }
}
// Compose a disjoint half-open screen span. The previous/next span
// supplies the other half of an odd boundary pair; every destination
// pixel is written exactly once. Native ROM and RAM alignment checked.
__attribute__((section(".iwram"),noinline,long_call))
static void mtn_copy_span(volatile u16*row,const u8*src,int l,int r){
 if(l>=r)return;
 if(l&1){by_pixel(row,l,src[l]);l++;}
 if(r&1){r--;by_pixel(row,r,src[r]);}
 if(r-l>=16)by_dma16(src+l,row+(l>>1),(r-l)/2);
 else for(int i=l;i<r;i+=2)row[i>>1]=*(const u16*)(src+i);
}
static inline int mtn_fog_camera(int cx,int cy,int exterior){return exterior&&cx>=2200&&cx<2764&&cy>=700&&cy<=MTN_CAM_Y;}
__attribute__((section(".iwram"),noinline,long_call))
static void mtn_draw(int cx,int cy,int front,int exterior){
 volatile u16*dst=(volatile u16*)(front?0x06000000:0x0600A000);
 int sx=cx+24,fx=((cx*2)/3+24)&~1,fy=cy/5;
 const u16*mainoffs=exterior?mountain69_near_offs:mountain70_base_near_offs;
 const u16*mainruns=exterior?mountain69_near_runs:mountain70_base_near_runs;
 // Source fit: independent foreground cloud field, 1.45x and 1.20y.
 // Keep even pixel parity for halfword VRAM writes. Clamp only at
 // the ends of the observed field; coverage mask preserves geometry.
 int fogx=clamp(cx+(((cx-2372)*45/100)&~1)-2080,0,620);
 int fogy=clamp(cy+(cy-800)/5-715,0,285);
 int fog=mtn_fog_camera(cx,cy,exterior);
 for(int y=0;y<160;y++){
  volatile u16*row=dst+y*120;const u8*far=exterior?mountain69_far+(fy+y)*MTN_EXT_FAR_W+fx:mountain70_base_far+(fy+y)*1280+fx;
  int wy=cy+y;
  // Legacy bank now stores only occupied pixels. Compose its far gaps
  // and packed near spans once, not full far plus a second foreground
  // pass. Each packed origin preserves world X parity for native DMA.
  if(!exterior){
   int cursor=0,limit=clamp(1604,sx,sx+240);
   for(unsigned k=mainoffs[wy];k<mainoffs[wy+1];k++){
    int origin=mainruns[k*2];int l=clamp(origin,sx,limit)-sx,r=clamp(mainruns[k*2+1],sx,limit)-sx;
    if(r<=l)continue;
    if(l>cursor)mtn_copy_span(row,far,cursor,l);
    const u8*n=mountain71_base_packed+mountain71_base_addr[k]+(sx+l-origin);
    int a=l,z=r;
    if(a&1){by_pixel(row,a,*n);a++;n++;}
    if(z&1){z--;by_pixel(row,z,n[z-a]);}
    if(z-a>=16)by_dma16(n,row+(a>>1),(z-a)/2);
    else for(int j=a;j<z;j+=2)row[j>>1]=*(const u16*)(n+j-a);
    cursor=r;
   }
   if(sx+240>1604){
    const u8*bank=mountain59_legacy+wy*100;
    for(unsigned k=mountain59_legacy_offs[wy];k<mountain59_legacy_offs[wy+1];k++){
     int l=clamp(mountain59_legacy_runs[k*2]+1604,sx,sx+240)-sx,r=clamp(mountain59_legacy_runs[k*2+1]+1604,sx,sx+240)-sx;
     if(r<=l)continue;
     if(l>cursor)mtn_copy_span(row,far,cursor,l);
     const u8*n=bank+(sx+l-1604);int a=l,z=r;
     if(a&1){by_pixel(row,a,*n);a++;n++;}
     if(z&1){z--;by_pixel(row,z,n[z-a]);}
     if(z-a>=16)by_dma16(n,row+(a>>1),(z-a)/2);
     else for(int j=a;j<z;j+=2)row[j>>1]=*(const u16*)(n+j-a);
     cursor=r;
    }
   }
   if(cursor<240)mtn_copy_span(row,far,cursor,240);
   continue;
  }
  if(exterior&&(cx>=2000)&&wy>=445&&wy<1100){
   // Source cave wall is usually one long opaque span. Only write the
   // actual uncovered far gaps; this avoids the old redundant full
   // 240px far draw under the dense foreground. Earlier route keeps
   // its existing renderer and byte-exact terrain.
   const u8*nr=mountain69_near+(wy-445)*MTN_EXT_STRIP_W+(sx-1024);int cursor=0;
   if(fog&&wy>=800){
    const u8*cloud=mountain73_fog+(fogy+y)*860+fogx;
    const u32*cmd=(const u32*)mountain73_fog_runs+mountain73_fog_offs[wy];
    const u32*end=(const u32*)mountain73_fog_runs+mountain73_fog_offs[wy+1];
    for(;cmd<end;cmd++){
     unsigned mark=*cmd;int l=(mark&0x3fff)-sx,r=(mark>>16)-sx;
     if(r<=0)continue;
     if(l>=240)break;
     if(l<0)l=0;
     if(r>240)r=240;
     mtn_copy_span(row,(mark&0x8000)?cloud:(mark&0x4000)?far:nr,l,r);
    }
   }else{
    for(unsigned k=mainoffs[wy];k<mainoffs[wy+1];k++){
     int l=clamp(mainruns[k*2],sx,sx+240)-sx,r=clamp(mainruns[k*2+1],sx,sx+240)-sx;
     if(r<=l)continue;
     if(l>cursor)mtn_copy_span(row,far,cursor,l);
     mtn_copy_span(row,nr,l,r);cursor=r;
    }
    if(cursor<240)mtn_copy_span(row,far,cursor,240);
   }
   continue;
  }
  if(fx&2)by_dma16(far,row,120);else by_dma32(far,(volatile u32*)row,60);
  // Exterior strip begins at x1024. The changed source indices start
  // beyond x1486, so when sx<1024 the ENTIRE 240px view is identical
  // to the old bank. Preserve one sparse pass, and never form an
  // out-of-array pointer for the strip's absolute run coordinates.
  int rowshift=(exterior&&sx>=1024&&wy>=445&&wy<1100)?1024:0;
  const u8*nearrow=rowshift?mountain69_near+(wy-445)*MTN_EXT_STRIP_W:mountain71_base_packed;
  // The lower exterior loop overlaps the earlier cave in world x/y.
  // Keep the previous cave's rightmost strip byte-exact whenever the
  // exterior route is not active. No second full atlas is needed.
  int legacy=!exterior&&sx+240>1604;
  for(int pass=0;pass<(legacy?2:1);pass++){
   const u8*bank=pass?mountain59_legacy+wy*100:nearrow;
   int packed=!pass&&!rowshift;
   const u16*o=pass?mountain59_legacy_offs:packed?mountain70_base_near_offs:mainoffs;
   const u16*rs=pass?mountain59_legacy_runs:packed?mountain70_base_near_runs:mainruns;
   int off=pass?1604:0,limit=legacy&&!pass?clamp(1604,sx,sx+240):sx+240;
   for(unsigned k=o[wy];k<o[wy+1];k++){
    int left=rs[k*2]+off;
    int l=clamp(left,sx,limit),r=clamp(rs[k*2+1]+off,sx,limit);
    const u8*n=packed?mountain71_base_packed+mountain71_base_addr[k]:bank;
    int pixoff=packed?left:pass?1604:rowshift;
    if(r>l){
     if(l&1){by_pixel(row,l-sx,n[l-pixoff]);l++;}
     if(r&1){--r;by_pixel(row,r-sx,n[r-pixoff]);}
     if(r-l>=16)by_dma16(n+(l-pixoff),row+((l-sx)>>1),(r-l)/2);
     else for(int i=l;i<r;i+=2)row[(i-sx)>>1]=*(const u16*)(n+(i-pixoff));
    }
   }
  }
 }
}
static inline int mtn_box(int al,int at,int ar,int ab,int bl,int bt,int br,int bb){
 return al<br&&bl<ar&&at<bb&&bt<ab;
}
static inline int mtn_blade(int px,int py,int face,int ex,int ey){
 return mtn_box(face>0?px+10:px-34,py-40,face>0?px+34:px-10,py-5,ex-10,ey-40,ex+10,ey);
}
static inline int mtn_body(int px,int py,int ex,int ey,int eh){
 return mtn_box(px-8,py-36,px+8,py-2,ex-9,ey-eh,ex+9,ey-1);
}
// The supplied footage shows a nonfinal life retry, not Game Over.
// Reuse the established interactive fallback but label the source-style
// full-level reset accurately instead of implying Mountain gems persist.
// The source ten glyph right-hand tile is the actual zero.
static const unsigned int mtn_zero_tiles[32]={520093696,31,3508469760,8142,888022272,8175,2955634719,2087319,567290655,2045392,2250340045,2045215,2092579,2045215,2091811,2045215,2155829,2045215,2216236,2042911,539094586,2088144,3522085585,2084404,3257658880,11280304,3510489088,8143,522125312,32031,0,0};
static const ObjPose mtn_zero_obj={mtn_zero_tiles,8,16,2,0,-1,-2,0,0,8,15};
static inline int mtn_exterior_void(int platform,int x){
 if(platform>=50)return 1000;
 if(platform>=45&&x>2772)return 785;
 if(platform>=42&&x>=2181&&x<=2772)return 977;
 if(platform>=37&&x>=1857&&x<=2180)return 977;
 return (x>=1674&&x<=1856)?920:820;
}
static int mtn_gem_count(unsigned gems){int n=0;for(gems&=MTN_GEM_MASK;gems;gems>>=1)n+=gems&1;return n;}
static int mtn_full_gameover(unsigned gems,int checkpoint,int enabled,int legacy){
 int num=mtn_gem_count(gems),pick=0,count=10,running=0,ticks=0;
 unsigned held=(~REG_KEYINPUT)&1023;volatile u32*q=(volatile u32*)0x02000480;
 mountain_continue_draw(count,0,pick);debug->screen=15;debug->mode=pick;debug->gem=num;q[343]=count;q[344]=0;
 mountain_continue_audio(0,enabled,&running);
 for(;;){
  wait_vblank();mountain_continue_audio_tick(0,&running);unsigned k=(~REG_KEYINPUT)&1023,press=k&~held;held=k;ticks++;
  if(ticks%60==0){count--;q[343]=count;mountain_continue_draw(count,0,pick);if(!count){menu_audio_stop(&running);return 0;}}
  if(press&(KUP|KDOWN)){pick^=1;mountain_continue_draw(count,0,pick);debug->mode=pick;}
  if(press&KB){menu_audio_stop(&running);return 0;}
  if(press&(KA|KSTART)){
   if(pick){menu_audio_stop(&running);return 0;}
   mountain_continue_audio(1,enabled,&running);
   // The observed dice reaction and return to the source map. The old
   // legacy fall-resume path keeps the established quick retry response.
   int frames=legacy?12:44;
   for(int f=0;f<frames;f++){int phase=legacy?1+f/3:1+f/11;if(f==0||(legacy?f%3==0:f%11==0)){mountain_continue_draw(count,phase,0);q[344]=phase;}wait_vblank();mountain_continue_audio_tick(1,&running);}
   menu_audio_stop(&running);
   if(!legacy){mountain_map_draw(1);debug->screen=20;debug->mode=1;mountain_map_audio_start(1,enabled,&running);
    for(int f=0;f<24;f++){wait_vblank();mountain_map_audio_tick(1,&running);}
    for(int j=0;j<6;j++){mountain_map_zoom_draw(j);debug->screen=23;debug->mode=j;wait_vblank();wait_vblank();}
    menu_audio_stop(&running);
   }
   (void)checkpoint;return 1;
  }
 }
}
typedef struct {int hp,x,phase,face,flash,death,deathdir,hits,wounds,arrowage,arrowx,arrowy,arrowdir,arrowshots,arrowhits,tip,patrol;} MtnUpperEnemy;
static const unsigned upperflag[4]={MTN_GREEN4_DEAD,MTN_ARCHER4_DEAD,MTN_MACE2_DEAD,MTN_ARCHER5_DEAD};
static const int upperinitial[4]={1322,1405,1355,1429},upperplat[4]={24,24,25,26};
static const int upperlo[4]={1306,1405,1325,1429},upperhi[4]={1345,1405,1378,1429};
// Source F12942 onward results; actual collected state, never the
// recorded walkthrough's fixed numbers. Units fitted to supplied score.
static LevelResult mtn_level_result(const MountainSave*s){
 LevelResult v={0};u32 f=s->elapsed_ticks>4294967u?4294967u:s->elapsed_ticks;
 v.seconds=(f*1000u)/59728u;if(v.seconds>5999)v.seconds=5999;
 v.gems=mtn_gem_count(s->gems);v.skull_pickups=((s->flags&MTN_SKULL)!=0)+((s->flags&MTN_SKULL2)!=0)+((s->flags&MTN_SKULL3)!=0)+((s->extra_flags&MTN_EXT_SKULL4)!=0);v.skull_points=v.skull_pickups*5;
 v.health=5*clamp(s->hp,0,5);v.energy=(s->flags&(MTN_BLUE|MTN_BLUE2|MTN_BLUE3))?25:0;
 v.rating=v.gems+v.skull_points+v.health+v.energy;return v;
}
static void mtn_show_results(const MountainSave*s,int enabled){
 LevelResult v=mtn_level_result(s);int running=0,started=0;
 BLDCNT=0;BLDY=0;mountain_results_draw(&v);
 debug->magic=0x53494132;debug->screen=24;debug->mode=0;debug->gem=v.gems;
 volatile u32*q=(volatile u32*)0x02000480;q[315]=v.seconds;q[316]=v.gems;q[317]=v.skull_points;q[318]=v.health;q[319]=v.energy;q[320]=v.rating;q[321]=s->elapsed_ticks;q[322]=s->seq;q[323]=1;
 // Same exact user-supplied result cue as Bayou. Source Level3 matching
 // excerpt at 431.418 sec confirms the shared cue; source recording ends
 // early, so use the existing complete supplied excerpt without synthesis.
 unsigned held=(~REG_KEYINPUT)&1023;
 for(;;){wait_vblank();bayou_results_audio_update(enabled,&running,&started);unsigned k=(~REG_KEYINPUT)&1023,press=k&~held;held=k;if(press&(KA|KB|KSTART)){menu_audio_stop(&running);return;}}
}
static void mountain_run(int slot,u32 parent,u32 bayou,int enabled){
 MountainSave saved;int bank=mtn_load(slot,parent,bayou,&saved);
 if(bank<0&&!mtn_select(enabled))return;
 if(saved.extra_flags&MTN_EXT_CLEAR){mtn_show_results(&saved,enabled);return;}
retry_stage:
 ;int stage_retry=(saved.flags&MTN_RETRY_PENDING)!=0;
 // Live retry and interrupted cold retry share the same initialization.
 // Journal debit is already durable: never debit again while recovering.
 if(saved.flags&MTN_RETRY_PENDING){
  if(!saved.lives){if(!mtn_full_gameover(saved.gems,(saved.flags&MTN_STATUE)!=0,enabled,0))return;saved.lives=3;}
  if(saved.flags&MTN_STATUE){saved.platform=MTN_STATUE_HOME;saved.gems=saved.checkpoint_gems;saved.flags=saved.checkpoint_flags;saved.extra_flags=saved.checkpoint_extra_flags;}
  else {saved.platform=0;saved.gems=0;saved.flags=0;saved.extra_flags=0;}
  saved.hp=5;saved.elapsed_ticks=0;
  mtn_save(slot,&saved,&bank);
 }
 debug->screen=11;wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(bayou_loading,VRAM,19200);for(int i=0;i<(stage_retry?((saved.flags&MTN_STATUE)?150:176):171);i++)wait_vblank();
 unsigned held=(~REG_KEYINPUT)&1023;
 if(!(saved.flags&MTN_DIALOGUE)){
  for(int page=0;page<4;page++){
   wait_vblank();REG_DISPCNT=0x0403;copy_words(mountain_dialogues+page*38400,VRAM,19200);
   debug->screen=21;debug->mode=page;
   for(;;){wait_vblank();unsigned k=(~REG_KEYINPUT)&1023,press=k&~held;held=k;if(press&(KA|KB|KSTART))break;}
  }
  saved.flags|=MTN_DIALOGUE;mtn_save(slot,&saved,&bank);
 }
 int platform=saved.platform,x=mtn_home[platform]*256,y=mtn_feet(platform,x>>8)*256,vy=0,ground=1,climb=0,face=1,attack=0,front=0;
 int flyhp=(saved.flags&MTN_FLY_DEAD)?0:2,flyage=0,flydeath=0,flyx=218,flyy=325,flyhits=0,flywounds=0;
 int guardhp=(saved.flags&MTN_GUARD_DEAD)?0:2,guardphase=0,guarddeath=0,guardhits=0,guardwounds=0,skullage=0,skullhits=0,bird2hp=(saved.flags&MTN_BIRD2_DEAD)?0:2,bird2death=0;
 int cx=clamp(((x>>8)-85)&~1,0,MTN_CAM_X),cy=clamp((y>>8)-100,0,MTN_CAM_Y),health=saved.hp,lives=saved.lives,birdhp=(saved.flags&MTN_BIRD_DEAD)?0:2,birddeath=0,hit=0,invuln=0,death=0,falls=0,knock=0;
 int guard2hp=(saved.flags&MTN_GUARD2_DEAD)?0:2,guard2phase=0,guard2flash=0,guard2hits=0,guard2wounds=0,blueage=0;
 int guard3hp=(saved.flags&MTN_GUARD3_DEAD)?0:2,guard3x=164,guard3phase=0,guard3flash=0,guard3death=0,guard3hits=0,guard3wounds=0,skull2age=0,skull2hits=0,gem4air=0;
 int heartheal=0,heartage=0,gem5air=0,gem6air=0,archerhp=(saved.flags&MTN_ARCHER_DEAD)?0:2,archerphase=0,archerflash=0,archerdeath=0,archerhits=0,arrowage=0,arrowx=0,arrowy=0,arrowdir=0,arrowshots=0,arrowhits=0;
 int macehp=(saved.flags&MTN_MACE_DEAD)?0:3,macex=866,macephase=0,maceface=-1,maceflash=0,macedeath=0,macehits=0,macewounds=0,macedeathdir=1;
 int archer2hp=(saved.flags&MTN_ARCHER2_DEAD)?0:2,archer2phase=0,archer2flash=0,archer2death=0,archer2hits=0,arrow2age=0,arrow2x=0,arrow2y=0,arrow2dir=0,arrow2shots=0,arrow2hits=0,archer2deathdir=1;
 int starage=0,starx=0,stary=0,seams=0,hitcause=0,archer2bodyhits=0,owl53age=0,owl53x=0,owl53y=0,owl53pose=0;
 int diagphase=0,diagage=0,diagx=0,diagy=0,diagprevx=0,diagprevy=0,diagshots=0,diaghits=0,diagmisses=0,deathseq=0,deathpose=0,deathface=1,fallseq=0;
 int arch3hp=(saved.flags&MTN_ARCHER3_DEAD)?0:2,arch3flash=0,arch3death=0,arch3hits=0,arch3wounds=0,arch3face=-1,arch3deathdir=1;
 int nest3hp=(saved.flags&MTN_NEST3_DEAD)?0:3,nest3phase=0,nest3flash=0,nest3fly=0,nest3death=0,nest3hits=0,nest3wounds=0,nest3x=1347,nest3y=822,nest3dir=1;
 int grab55=0,pull55=0,grabcount=0,pullcount=0,gem7air=0,gem8air=0,ladder55tops=0;
 int grabtarget=21,grabedge=1202,grab56count=0,pull56count=0,ladder56catches=0,ladder56tops=0,ladder56drops=0,ladder57tops=0,gem9air=0,blue2age=0,blue2gets=0;
 int mtn_exterior=mtn_is_exterior(platform),ladder8catches=0,ladder8tops=0,ladder8drops=0,statue_delay=0,statue_flash=0,statue_uses=0;
 // The dynamic board uses a single world pose for art, collision and
 // carry. Safe journal anchor remains the last static board (p29).
 int boardx=1627,boardy=352,boarddir=1,boardactive=0,boardrider=0,boardland=0,boardturns=0,boardcarry=0,boardheart=0,boardgem1=0,boardgem2=0;
 // Independent lower source elevators; actual descents measured against
 // a static spike-rock registration. Endpoint dwell/reversal fitted.
 int liftY[2]={556,683},liftDir[2]={1,-1},liftPause[2]={0,0},liftLand[2]={0,0},liftCarry[2]={0,0},liftTurns[2]={0,0};
 static const int liftX[2]={1617,1678},liftMin[2]={556,652},liftMax[2]={646,715};
 int liftAge=0,liftRide=0,spike60hits=0,wheel60hits=0,wall60blocks=0;
 int skull3age=0,skull3hits=0,gem14gets=0,gem15gets=0;
 int gem16gets=0,arch6hp=(saved.flags&MTN_ARCHER6_DEAD)?0:1,arch6phase=0,arch6death=0,arch6hits=0,arch6wounds=0,arch6dir=-1,arch6deathdir=1;
 int arrow6age=0,arrow6x=0,arrow6y=0,arrow6dir=0,arrow6shots=0,arrow6hits=0;
 int board64y=810,board64dir=1,board64pause=0,board64active=0,board64ride=0,board64land=0,board64carry=0,board64turns=0,gem17gets=0;
 int cablex=2225,cabley=741,cabledir=-1,cablepause=0,cableactive=0,cableride=0,cableland=0,cablecarry=0,cableturns=0,gem18gets=0,blue3gets=0,blue3age=0;
 int gem19gets=0,gem20gets=0,skull4age=0,skull4hits=0,cavegrabs=0,cavepulls=0,nest5hp=(saved.extra_flags&MTN_EXT_NEST5_DEAD)?0:3,nest5flash=0,nest5fly=0,nest5death=0,nest5hits=0,nest5wounds=0,nest5x=2463,nest5y=674,nest5dir=1,nest5lower=0,nest5dive=0,nest5retreat=0;
 int ladder9catches=0,ladder9tops=0,ladder9downs=0,ladder10catches=0,ladder10tops=0,ladder10bottom=0,fly6hp=(saved.extra_flags&MTN_EXT_FLY6_DEAD)?0:3,fly6phase=0,fly6flash=0,fly6death=0,fly6hits=0,fly6wounds=0,fly6face=-1,fly6x=2600,fly6y=618,fly6spin=0;
 // Three source ending cable decks, with independent phase, dwell and carry.
 static const int finalMin[3]={2804,2970,3186},finalMax[3]={2892,3108,3330};
 int finalX[3]={2804,3012,3236},finalY[3]={633,611,613},finalDir[3]={1,-1,-1},finalPause[3]={90,0,0};
 int clear_age=0;
 // Independent source below-cave vertical decks. Source positions fixed
 // in X; descent and pauses are fitted to registered capture frames.
 static const int lowerX[2]={2665,2404},lowerMin[2]={896,921},lowerMax[2]={978,975};
 int lowerY[2]={918,945},lowerDir[2]={-1,1},lowerPause[2]={0,0},lowerActive[2]={0,0},lowerLand[2]={0,0},lowerCarry[2]={0,0},lowerTurns[2]={0,0},lowerRide=0,lowerDrop=0,lowerGrab=0,lowerPull=0,lowerHeart=0;
 int lowerGuardHp=(saved.extra_flags&MTN_EXT_LOW71_GUARD)?0:2,lowerGuardX=2455,lowerGuardDir=-1,lowerGuardFlash=0,lowerGuardDeath=0,lowerGuardHits=0,lowerGuardWounds=0,lowerGuardWalk=0;
 int lowerArchHp=(saved.extra_flags&MTN_EXT_LOW71_ARCH)?0:1,lowerArchDir=1,lowerArchPhase=0,lowerArchDeath=0,lowerArchHits=0,lowerArchWounds=0,lowerArrowAge=0,lowerArrowX=0,lowerArrowY=0,lowerArrowDX=0,lowerArrowDY=0,lowerArrowShots=0,lowerArrowHits=0;

 int earlyWhipHp=(saved.extra_flags&MTN_EXT_EARLY_WHIP_DEAD)?0:3,earlyWhipX=333,earlyWhipFace=-1,earlyWhipPhase=0,earlyWhipFlash=0,earlyWhipDeath=0,earlyWhipHits=0,earlyWhipWounds=0,earlyWhipArcHits=0;
 int earlyArchHp=(saved.extra_flags&MTN_EXT_EARLY_ARCH_DEAD)?0:2,earlyArchFace=-1,earlyArchPhase=0,earlyArchFlash=0,earlyArchDeath=0,earlyArchHits=0,earlyArchWounds=0,earlyArrowAge=0,earlyArrowX=0,earlyArrowY=0,earlyArrowDX=0,earlyArrowDY=0,earlyArrowShots=0,earlyArrowHits=0;
 int earlyGem[2]={0,0},earlyGrabs=0,earlyPulls=0;

 int finalActive[3]={0,0,0},finalLand[3]={0,0,0},finalCarry[3]={0,0,0},finalTurns[3]={0,0,0},finalRide=0,finalGem[3]={0,0,0};
 int arch7hp=(saved.flags&MTN_ARCHER7_DEAD)?0:1,arch7phase=0,arch7death=0,arch7hits=0,arch7wounds=0,arch7dir=-1,arch7deathdir=1,lethal7=0;
 int arrow7age=0,arrow7x=0,arrow7y=0,arrow7dx=0,arrow7dy=0,arrow7shots=0,arrow7hits=0,arrow7steep=0;
 int cableguardhp=(saved.flags&MTN_CABLEGUARD_DEAD)?0:2,cableguardflash=0,cableguarddeath=0,cableguardhits=0,cableguardwounds=0,cableguarddir=-1,cableguarddeathdir=1,spike65hits=0;
 int lowguardhp=(saved.flags&MTN_LOWGUARD_DEAD)?0:2,lowguardx=1714,lowguarddir=-1,lowguardflash=0,lowguarddeath=0,lowguardhits=0,lowguardwounds=0,lowguarddeathdir=1;
 int archguardhp=(saved.flags&MTN_ARCHGUARD_DEAD)?0:2,archguardflash=0,archguarddeath=0,archguardhits=0,archguardwounds=0,archguarddir=-1,archguarddeathdir=1,spike59hits=0,lowergem1=0,lowergem2=0,archguardx=1963;
 int nest4hp=(saved.flags&MTN_NEST4_DEAD)?0:3,nest4phase=0,nest4flash=0,nest4fly=0,nest4death=0,nest4hits=0,nest4wounds=0,nest4x=1493,nest4y=336,nest4dir=1;
 MtnUpperEnemy upper[4]={0};
 for(int j=0;j<4;j++){upper[j].hp=(saved.flags&upperflag[j])?0:(j==2?3:2);upper[j].x=upperinitial[j];upper[j].face=-1;upper[j].patrol=1;}

 int fog_palette_active=0;unsigned t=0,catches=0,top=0,birdhits=0,releases=0;GameAudio audio={0};audio.level=3;
 wait_vblank();REG_DISPCNT=0x1484;reset_objs();copy_words(mountain_palette,(volatile u16*)0x05000000,128);
 held=(~REG_KEYINPUT)&1023;
 for(;;){
  unsigned k=(~REG_KEYINPUT)&1023,press=k&~held;held=k;t++;
  int dir=((k&KRIGHT)!=0)-((k&KLEFT)!=0),px=x>>8,py=y>>8,prev=py,arrow2tip=(arrow2x>>8)+arrow2dir*18;
  if(deathseq){
   // Source F2030–2130: still normal scene, empty heart, impact,
   // intermittent blink, kneel, collapse, prone, then life count.
   game_audio_update(&audio,enabled);
   if(++deathseq>=(fallseq?160:202)){game_audio_stop(&audio);goto retry_stage;}
   dir=0;goto render_mountain;
  }
  if(clear_age){game_audio_update(&audio,enabled);if(++clear_age>=64){game_audio_stop(&audio);mtn_show_results(&saved,enabled);return;}dir=0;goto render_mountain;}
  if(saved.elapsed_ticks<5184000u)saved.elapsed_ticks++;
  if(press&KSTART){saved.hp=health;saved.lives=lives;mtn_save(slot,&saved,&bank);game_audio_stop(&audio);return;}
  if(!lives&&!lethal7){
   game_audio_stop(&audio);if(!mtn_full_gameover(saved.gems,0,enabled,1))return;
   lives=3;health=5;saved.lives=lives;saved.hp=health;mtn_save(slot,&saved,&bank);held=(~REG_KEYINPUT)&1023;
   wait_vblank();reset_objs();copy_words(mountain_palette,(volatile u16*)0x05000000,128);fog_palette_active=0;
  }
  game_audio_update(&audio,enabled);
  if(birddeath>0)birddeath--;
  if(bird2death>0)bird2death--;
  if(guarddeath>0)guarddeath--;
  if(skullage>0)skullage--;
  if(guard2flash>0)guard2flash--;
  if(blueage>0)blueage--;
  if(guard3flash>0)guard3flash--;
  if(guard3death>0)guard3death--;
  if(skull2age>0)skull2age--;
  if(skull3age>0)skull3age--;
  if(heartage>0)heartage--;
  if(archerflash>0)archerflash--;
  if(archerdeath>0)archerdeath--;
  // Source archer draws, looses an independent arrow, then recovers.
  // Timing and HP are fitted from the supplied video.
  if(archerhp&&(x>>8)>=540&&(x>>8)<=840&&(y>>8)>780){
   archerphase=(archerphase+1)%96;
   if(archerphase==30&&!arrowage){
    arrowdir=(x>>8)<696?-1:1;arrowx=(696+arrowdir*22)*256;
    arrowy=860;arrowage=70;arrowshots++;
   }
  }else if(!archerhp||(x>>8)<520)archerphase=0;
  if(arrowage){arrowage--;arrowx+=arrowdir*3*256;if((arrowx>>8)<450||(arrowx>>8)>MTN_MAX_X+16)arrowage=0;}
  // Observed patrol and windup. This second archer has its own clock,
  // arrow and durable flag; defeating one does not mutate the other.
  if(maceflash>0)maceflash--;
  if(macedeath>0)macedeath--;
  if(starage>0)starage--;
  if(macehp&&(x>>8)>=750&&(x>>8)<=1040&&(y>>8)>800){
   maceface=(x>>8)<macex?-1:1;
   macephase=(macephase+1)%84;
   if(!maceflash&&(macephase<28||macephase>=56)&&iabs((x>>8)-macex)>24)
    macex=clamp(macex+maceface,825,946);
  }
  if(archer2flash>0)archer2flash--;
  if(archer2death>0)archer2death--;
  if(archer2hp&&(x>>8)>=826&&(x>>8)<=1128&&(y>>8)>800){
   archer2phase=(archer2phase+1)%96;
   if(archer2phase==30&&!arrow2age){
    arrow2dir=(x>>8)<1001?-1:1;
    arrow2x=(1001+arrow2dir*22)*256;
    arrow2y=879;arrow2age=85;arrow2shots++;
   }
  }else if(!archer2hp||(x>>8)<806)archer2phase=0;
  if(arrow2age){arrow2age--;arrow2x+=arrow2dir*3*256;if((arrow2x>>8)<760||(arrow2x>>8)>1150)arrow2age=0;}

  // Archer on the visible lower right rock (F8930/F8940).
  // Source diagonal shot anchor is leading point, never the feather.
  // The actual bow is below the short board; shots are independent of
  // both upper archers. Early source gap and existing route unaffected.
  if(arch3flash>0)arch3flash--;
  if(arch3death>0)arch3death--;
  if(arch3hp&&(x>>8)>=1070&&(x>>8)<=1128&&(y>>8)>=800){
   diagphase=(diagphase+1)%124;
   if(diagphase==40&&!diagage){diagx=1194*256;diagy=942*256;diagage=66;diagshots++;}
  }else if(arch3hp&&(x>>8)>=1180&&(x>>8)<=1255&&(y>>8)>=940)diagphase=(diagphase+1)%124;
  else if(!diagage)diagphase=0;
  if(diagage){
   diagprevx=diagx;diagprevy=diagy;diagx-=896;diagy-=538;
   if(!--diagage||(diagx>>8)<980)diagage=0;
  }
  if(nest3flash>0)nest3flash--;
  if(nest3death>0){nest3death--;nest3y+=2;}
  if(nest3hp&&(x>>8)>=1260&&(x>>8)<=1480){
   nest3phase++;
   // The supplied bird rises from its nest and traverses the cave.
   if(nest3fly){
    nest3fly++;
    if(nest3x>=1450)nest3dir=-1;else if(nest3x<=1287)nest3dir=1;
    nest3x+=nest3dir*2;
    nest3y=810+((nest3fly%80)<40?(nest3fly%80)/2:(80-nest3fly%80)/2);
   }
  }
  if(blue2age>0)blue2age--;
  if(blue3age>0)blue3age--;
  if(skull4age>0)skull4age--;
  if(nest5flash>0)nest5flash--;
  if(nest5death>0){nest5death--;nest5y+=2;}
  if(fly6flash>0)fly6flash--;if(fly6death>0){fly6death--;fly6y+=2;}
  for(int j=0;j<4;j++){
   MtnUpperEnemy*e=&upper[j];int fy0=mtn_feet(upperplat[j],e->x);
   if(e->flash>0)e->flash--;
   if(e->death>0)e->death--;
   // Source F9110 the upper green guard is still facing away
   // while Sia is below the deck, and F9120 turns as she tops out.
   // Do not wind up a weapon through the lower hanging ladder.
   int awake=iabs((x>>8)-e->x)<145&&iabs((y>>8)-fy0)<90;
   if(j<2&&platform<24&&(y>>8)>fy0+15)awake=0;
   if(e->hp&&awake){
    e->face=(x>>8)<e->x?-1:1;
    e->phase=(e->phase+1)%96;
    if(j==0||j==2){
     if(!e->flash&&(e->phase<28||e->phase>=60)){
      if(j==2&&platform<25){
       // Source F9260–9340 the mace guard patrols the upper
       // ledge while Sia hangs. Wait for a real opening to pull.
       if(e->x>=upperhi[j])e->patrol=-1;
       if(e->x<=upperlo[j])e->patrol=1;
       e->x=clamp(e->x+e->patrol,upperlo[j],upperhi[j]);
      }else if(iabs((x>>8)-e->x)>(j==2?33:27))e->x=clamp(e->x+e->face,upperlo[j],upperhi[j]);
     }
    }else if(e->phase==30&&!e->arrowage&&!e->flash){
     e->arrowdir=e->face;e->arrowx=(e->x+e->arrowdir*22)*256;e->arrowy=fy0-27;e->arrowage=65;e->arrowshots++;
    }
   }else if(!e->arrowage)e->phase=0;
   if(e->arrowage){e->arrowage--;e->arrowx+=e->arrowdir*3*256;e->tip=(e->arrowx>>8)+e->arrowdir*18;if(e->tip<1150||e->tip>1530)e->arrowage=0;}
  }
  if(guard3hp&&(y>>8)>820&&iabs((x>>8)-guard3x)<100){
   guard3phase=(guard3phase+1)%64;
   if(guard3phase<18&&iabs((x>>8)-guard3x)>27)guard3x=clamp(guard3x+((x>>8)>guard3x?1:-1),145,205);
  }
  if(guard2hp && (y>>8)>660 && iabs((x>>8)-22)<110)guard2phase=(guard2phase+1)%64;
  if(guardhp && platform>=4 && iabs((x>>8)-126)<110)guardphase=(guardphase+1)%64;
  if(flydeath>0){flydeath--;flyy+=3;}
  if(flyhp){
   if(platform==3&&((x>>8)>=149||(flyage&&(x>>8)>=140)))flyage++;
   else if((x>>8)<140||platform!=3)flyage=0;
   if(flyage){
    int phase=flyage%112;
    flyx=phase<56?225-phase:169+(phase-56);
    // Source bird follows a shallow dive, then climbs back along the cliff.
    flyy=phase<28?322+phase:phase<56?350+(phase-28)/2:phase<84?364-(phase-56):336-(phase-84)/2;
   }
  }
  if(hit>0)hit--;
  if(invuln>0)invuln--;
  if(attack>0)attack--;
  if(death||lethal7){k=0;press=0;}
  dir=((k&KRIGHT)!=0)-((k&KLEFT)!=0);px=x>>8;py=y>>8;prev=py;
  if(dir&&(attack==0||platform<24))face=dir;
  if(!grab55&&!climb && (k&(KUP|KDOWN)))for(int j=0;j<10;j++){
   if(j>=8&&!mtn_exterior)continue;
   if(iabs(px-mtn_ladderx[j])<=9&&py>=mtn_laddertop[j]-5&&py<=mtn_ladderend[j]+5&&(((k&KDOWN)&&py<mtn_ladderend[j]-1)||((k&KUP)&&py>mtn_laddertop[j]+1))){
    climb=j+1;ground=0;vy=0;x=mtn_ladderx[j]*256;catches++;if(j==5)ladder56catches++;if(j==7){ladder8catches++;mtn_exterior=1;}if(j==8)ladder9catches++;if(j==9)ladder10catches++;break;
   }
  }
  // The moving board begins its downhill crossing near the launch.
  // Source measured ~1 world pixel/native tick; reversal is fitted.
  int oldboardx=boardx,oldboardy=boardy;
  if(mtn_exterior&&px>=1580)boardactive=1;
  if(boardactive){
   boardx+=boarddir;
   if(boardx>=1833||boardx<=1627){boardx=clamp(boardx,1627,1833);boarddir=-boarddir;boardturns++;}
   boardy=352+(boardx-1627)*3/10;
  }
  if(boardrider&&ground&&!climb&&!grab55){
   x+=(boardx-oldboardx)*256;y=boardy*256;boardcarry++;
  }else boardrider=0;
  // Lower boards remain at their observed starting heights until
  // the player approaches the lower route. Each has its own phase.
  int oldLiftY[2]={liftY[0],liftY[1]};
  if(mtn_exterior&&py>=500&&px<=1710&&px>=1550)liftAge++;
  else if(liftAge)liftAge++;
  if(liftAge)for(int j=0;j<2;j++){
   if((!j&&liftAge<20)||(j&&liftAge<115))continue;
   if(liftPause[j]){liftPause[j]--;continue;}
   liftY[j]+=liftDir[j];
   if(liftY[j]<=liftMin[j]||liftY[j]>=liftMax[j]){
    liftY[j]=clamp(liftY[j],liftMin[j],liftMax[j]);liftDir[j]=-liftDir[j];liftTurns[j]++;
    liftPause[j]=j?(liftY[j]==liftMin[j]?60:32):(liftY[j]==liftMax[j]?64:12);
   }
  }
  if(liftRide&&ground&&!climb&&!grab55){
   y=liftY[liftRide-1]*256;liftCarry[liftRide-1]++;
  }else liftRide=0;
  // Actual independent vertical deck x2065..2118: measured ~1
  // px/native tick, lower dwell ~100, upper endpoint/dwell fitted.
  int oldBoard64Y=board64y;
  if(mtn_exterior&&platform>=39&&px>=1990&&py>=740)board64active=1;
  if(board64active){
   if(board64pause)board64pause--;
   else {board64y+=board64dir;
    if(board64y<=810||board64y>=900){board64y=clamp(board64y,810,900);board64dir=-board64dir;board64turns++;board64pause=100;}}
  }
  if(board64ride&&ground&&!climb&&!grab55){y=board64y*256;board64carry++;}
  else board64ride=0;
  // Source second suspended cable board. Near stop x2193/foot750,
  // far stop x2346/foot707; actual source travel roughly one pixel per
  // native tick, left dwell about 100 and fitted return. Independent
  // swept deck collision and rider carry; no rope collision.
  int oldCableX=cablex,oldCableY=cabley;
  if(mtn_exterior&&platform>=42&&px>=2115)cableactive=1;
  if(cableactive){
   if(cablepause)cablepause--;
   else{cablex+=cabledir;if(cablex<=2193||cablex>=2346){cablex=clamp(cablex,2193,2346);cabledir=-cabledir;cableturns++;cablepause=100;}}
   cabley=750-(cablex-2193)*43/153;
  }
  if(cableride&&ground&&!climb&&!grab55){x+=(cablex-oldCableX)*256;y=cabley*256;cablecarry++;}
  else cableride=0;
  // Source cable deck positions drive both rendered pulley and physical feet.
  int oldFinalX[3]={finalX[0],finalX[1],finalX[2]},oldFinalY[3]={finalY[0],finalY[1],finalY[2]};
  if(mtn_exterior&&platform>=45&&px>=2720)finalActive[0]=1;
  if(mtn_exterior&&px>=2830)finalActive[1]=1;
  if(mtn_exterior&&px>=3030)finalActive[2]=1;
  for(int j=0;j<3;j++)if(finalActive[j]){
   if(finalPause[j])finalPause[j]--;
   else{finalX[j]+=finalDir[j];if(finalX[j]<=finalMin[j]||finalX[j]>=finalMax[j]){
    finalX[j]=clamp(finalX[j],finalMin[j],finalMax[j]);finalDir[j]=-finalDir[j];finalTurns[j]++;finalPause[j]=(j==2?80:60);
   }}
   finalY[j]=j==0?633-(finalX[j]-2804)*27/88:j==1?597+(finalX[j]-2970)*45/138:629-(finalX[j]-3186)*45/144;
  }
  if(finalRide&&ground&&!climb&&!grab55){int j=finalRide-1;x+=(finalX[j]-oldFinalX[j])*256;y=finalY[j]*256;finalCarry[j]++;}
  else finalRide=0;
  int oldLowerY[2]={lowerY[0],lowerY[1]};
  if(mtn_exterior&&px>=2570&&py>=850)lowerActive[0]=1;
  if(mtn_exterior&&px>=2320&&px<=2460&&py>=840)lowerActive[1]=1;
  for(int j=0;j<2;j++)if(lowerActive[j]){
   if(lowerPause[j])lowerPause[j]--;
   else{lowerY[j]+=lowerDir[j];if(lowerY[j]<=lowerMin[j]||lowerY[j]>=lowerMax[j]){lowerY[j]=clamp(lowerY[j],lowerMin[j],lowerMax[j]);lowerDir[j]=-lowerDir[j];lowerTurns[j]++;lowerPause[j]=j?92:72;}}
  }
  if(lowerRide&&ground&&!climb&&!grab55){y=lowerY[lowerRide-1]*256;lowerCarry[lowerRide-1]++;}else lowerRide=0;
  if(grab55){
   dir=0;attack=0;knock=0;face=(grabtarget==37||grabtarget==48||grabtarget==51)?-1:1;
   if(!pull55&&(k&KDOWN)){grab55=0;ground=0;vy=96;}
   else{
    if(!pull55&&(k&(KUP|KA)))pull55=1;
    if(pull55){
     pull55++;
     y=(mtn_feet(grabtarget,grabedge)+37-(pull55*37/16))*256;
     x=(grabedge+face*(-9+pull55*16/16))*256;
     if(pull55>=16){grab55=pull55=0;platform=grabtarget;x=(grabedge+face*7)*256;y=mtn_feet(platform,grabedge+face*7)*256;ground=1;vy=0;pullcount++;if(platform==25)pull56count++;if(platform==44)cavepulls++;if(platform==48)earlyPulls++;if(platform==51)lowerPull++;}
    }
   }
  }else if(climb){
   int j=climb-1,dy=((k&KDOWN)!=0)-((k&KUP)!=0);
   y+=dy*384;
   if(j==9&&dy>0&&!ladder10bottom&&y>=830*256){y=830*256;ladder10bottom=1;}
   if(y<=mtn_laddertop[j]*256 && dy<0){platform=mtn_ladder_platform[j];y=mtn_feet(platform,mtn_ladderx[j])*256;ground=1;climb=0;top++;if(j==4)ladder55tops++;else if(j==5)ladder56tops++;else if(j==6)ladder57tops++;else if(j==7)ladder8tops++;else if(j==8)ladder9tops++;else if(j==9)ladder10tops++;}
   else if(y>=mtn_ladderend[j]*256&&dy>0){y=mtn_ladderend[j]*256;if(j==9){climb=0;ground=0;vy=64;lowerDrop++;releases++;}else{climb=0;if(!j){platform=2;ground=1;}else if(j==4||j==6||j==8){platform=j==4?22:j==6?25:44;ground=1;y=mtn_feet(platform,mtn_ladderx[j])*256;if(j==8)ladder9downs++;}else{ground=0;vy=64;releases++;if(j==5)ladder56drops++;if(j==7)ladder8drops++;}}}
   else if(press&KA){climb=0;ground=0;vy=-1200;releases++;}
  }else{
   int edgejump55=ground&&(platform==21||platform==23||platform>=24)&&(press&KA);
   if(knock){x=clamp(x+knock,3*256,(mtn_exterior?MTN_MAX_X:MTN_LEGACY_MAX_X)*256);knock=approach(knock,0,96);}
   else if(dir)x=clamp(x+dir*448,3*256,(mtn_exterior?MTN_MAX_X:MTN_LEGACY_MAX_X)*256);
   px=x>>8;
   if(mtn_exterior&&platform>=33&&py>=490&&py<=740){
    int wl=mtn_wall60(py-12),wu=mtn_wall60(py-31),wall=(wl>wu?wl:wu)+8;
    if(px<wall){x=wall*256;px=wall;wall60blocks++;}
   }
   if(boardrider&&ground&&(px<boardx-23||px>boardx+23)){
    ground=0;boardrider=0;vy=edgejump55?-1300:0;
   }
   if(liftRide&&ground&&iabs(px-liftX[liftRide-1])>24){ground=0;liftRide=0;vy=edgejump55?-1300:0;}
   if(board64ride&&ground&&(px<2065||px>2118)){ground=0;board64ride=0;vy=edgejump55?-1300:0;}
   if(cableride&&ground&&iabs(px-cablex)>25){ground=0;cableride=0;vy=edgejump55?-1300:0;}
   if(finalRide&&ground&&iabs(px-finalX[finalRide-1])>25){ground=0;finalRide=0;vy=edgejump55?-1300:0;}
   if(lowerRide&&ground&&iabs(px-lowerX[lowerRide-1])>25){ground=0;lowerRide=0;vy=edgejump55?-1300:0;}
   if(ground&&!boardrider&&!liftRide&&!board64ride&&!cableride&&!finalRide&&!lowerRide&&(px<mtn_lo[platform]||px>mtn_hi[platform])){
    // Only the source-contiguous right lip/slope/long board/sign join
    // seamlessly. None of the three earlier suspended gaps are solid.
    int next=platform+(px>mtn_hi[platform]?1:-1);
    if(platform>=16&&next>=16&&next<MTN_PLATFORMS&&px>=mtn_lo[next]&&px<=mtn_hi[next]&&
       iabs((y>>8)-mtn_feet(next,px))<=((platform>=27&&next>=27)?12:4)){platform=next;seams++;}
    else {ground=0;vy=edgejump55?-1300:0;}
   }
   if(ground){y=(boardrider?boardy:liftRide?liftY[liftRide-1]:board64ride?board64y:cableride?cabley:finalRide?finalY[finalRide-1]:lowerRide?lowerY[lowerRide-1]:mtn_feet(platform,px))*256;if(press&KA){ground=0;boardrider=0;liftRide=0;board64ride=0;cableride=0;finalRide=0;lowerRide=0;vy=-1300;}}
   if(!ground){
    prev=y>>8;vy=clamp(vy+46,-1300,1450);y+=vy;py=y>>8;
    // Source-style ledge catch on the underside of the actual right
    // board. Lower rock to board requires a real jump plus pull-up.
    if(platform==20&&vy<0&&iabs(px-1202)<=15&&py<=mtn_feet(21,1202)+38&&py>=mtn_feet(21,1202)+17&&(k&KUP)){
     grab55=1;grabtarget=21;grabedge=1202;pull55=0;grabcount++;ground=0;vy=0;x=1193*256;y=(mtn_feet(21,1202)+37)*256;face=1;
    }
    // Source F9240–9350 front lip hang on the next cave deck.
    if(platform==24&&vy<0&&iabs(px-1303)<=15&&py<=mtn_feet(25,1303)+38&&py>=mtn_feet(25,1303)+17&&(k&KUP)){
     grab55=1;grabtarget=25;grabedge=1303;pull55=0;grabcount++;grab56count++;ground=0;vy=0;x=1294*256;y=(mtn_feet(25,1303)+37)*256;face=1;
    }
    // Reverse right lip of the preceding island: native upward jump
    // and Up catches the higher ledge using the existing mirrored pull.
    if(platform==38&&vy<0&&iabs(px-1856)<=15&&py<=mtn_feet(37,1856)+38&&py>=mtn_feet(37,1856)+17&&(k&KUP)){
     grab55=1;grabtarget=37;grabedge=1856;pull55=0;grabcount++;ground=0;vy=0;x=1865*256;y=(mtn_feet(37,1856)+37)*256;face=-1;
    }
    // Source F2555–2590: jump back from the lower archer rock and
    // catch the right edge of the earlier static bridge using Up.
    if(!mtn_exterior&&platform==49&&iabs(px-372)<=15&&py<=mtn_feet(48,372)+38&&py>=mtn_feet(48,372)+17&&(k&KUP)){
     grab55=1;grabtarget=48;grabedge=372;pull55=0;grabcount++;earlyGrabs++;ground=0;vy=0;x=381*256;y=(mtn_feet(48,372)+37)*256;face=-1;
    }
    // Source F12250 hangs from the cave entrance lip before pulling up.
    // Up catches the actual lip from below while approaching from left.
    if(mtn_exterior&&platform>=42&&px<=2440&&iabs(px-2440)<=15&&py>=mtn_feet(44,2440)+17&&py<=mtn_feet(44,2440)+38&&(k&KUP)){
     grab55=1;grabtarget=44;grabedge=2440;pull55=0;grabcount++;cavegrabs++;ground=0;vy=0;x=2431*256;y=(mtn_feet(44,2440)+37)*256;face=1;
    }
    if(mtn_exterior&&platform>=50&&px>=2386&&iabs(px-2386)<=16&&py>=mtn_feet(51,2386)+17&&py<=mtn_feet(51,2386)+38&&(k&KUP)){
     grab55=1;grabtarget=51;grabedge=2386;pull55=0;grabcount++;lowerGrab++;ground=0;vy=0;x=2395*256;y=(mtn_feet(51,2386)+37)*256;face=-1;
    }
    if(!ground&&!grab55&&mtn_exterior&&vy>=0)for(int j=0;j<2;j++){
     if(lowerActive[j]&&iabs(px-lowerX[j])<=25&&prev<=oldLowerY[j]&&py>=lowerY[j]){
      platform=j?51:50;lowerRide=j+1;ground=1;y=lowerY[j]*256;vy=0;lowerLand[j]++;game_audio_effect(&audio,SFX_LAND);break;
     }
    }
    // Relative swept crossing against moving top (never land from
    // below or on the rope/pulley). Match the same board deck render.
    if(!ground&&!grab55&&mtn_exterior&&vy>=0&&px>=boardx-23&&px<=boardx+23&&prev<=oldboardy&&py>=boardy){
     platform=29;boardrider=1;ground=1;y=boardy*256;vy=0;boardland++;game_audio_effect(&audio,SFX_LAND);
    }
    // Separate one-way swept top for each lower lift. Landing from
    // below or while ascending is never allowed.
    if(!ground&&!grab55&&mtn_exterior&&vy>=0)for(int j=0;j<2;j++){
     if(iabs(px-liftX[j])<=24&&prev<=oldLiftY[j]&&py>=liftY[j]){
      platform=saved.platform;liftRide=j+1;ground=1;y=liftY[j]*256;vy=0;liftLand[j]++;game_audio_effect(&audio,SFX_LAND);break;
     }
    }
    if(!ground&&!grab55&&mtn_exterior&&board64active&&vy>=0&&px>=2065&&px<=2118&&prev<=oldBoard64Y&&py>=board64y){
     platform=saved.platform;board64ride=1;ground=1;y=board64y*256;vy=0;board64land++;game_audio_effect(&audio,SFX_LAND);
    }
    if(!ground&&!grab55&&mtn_exterior&&cableactive&&vy>=0&&iabs(px-cablex)<=25&&prev<=oldCableY&&py>=cabley){
     platform=saved.platform;cableride=1;ground=1;y=cabley*256;vy=0;cableland++;game_audio_effect(&audio,SFX_LAND);
    }
    if(!ground&&!grab55&&mtn_exterior&&vy>=0&&platform>=45)for(int j=0;j<3;j++){
     if(finalActive[j]&&iabs(px-finalX[j])<=25&&prev<=oldFinalY[j]&&py>=finalY[j]){
      finalRide=j+1;ground=1;y=finalY[j]*256;vy=0;finalLand[j]++;game_audio_effect(&audio,SFX_LAND);break;
     }
    }
    if(!ground&&!grab55&&vy>=0)for(int j=0;j<MTN_PLATFORMS;j++)if(!(mtn_exterior&&platform>=29&&py>530&&j<27)&&!(j>=50&&!mtn_exterior)&&px>=mtn_lo[j]&&px<=mtn_hi[j]&&prev<=mtn_feet(j,px)&&py>=mtn_feet(j,px)){
     platform=j;ground=1;y=mtn_feet(j,px)*256;vy=0;game_audio_effect(&audio,SFX_LAND);
     if(j!=32&&j!=34&&j!=43&&saved.platform!=(u32)j){saved.platform=j;saved.hp=health;saved.lives=lives;mtn_save(slot,&saved,&bank);}
     break;
    }
   }
  }
  px=x>>8;py=y>>8;
  if(ground&&!mtn_is_exterior(platform)&&climb!=8)mtn_exterior=0;
  if(ground&&mtn_is_exterior(platform))mtn_exterior=1;
  if(statue_delay&&!--statue_delay){statue_flash=40;game_audio_effect(&audio,SFX_CHECKPOINT);}
  else if(statue_flash)statue_flash--;
  if(!(saved.flags&MTN_STATUE)&&ground&&platform==28&&iabs(px-MTN_STATUE_X)<=12){
   saved.flags|=MTN_STATUE;saved.checkpoint_gems=saved.gems;saved.checkpoint_flags=saved.flags;saved.checkpoint_extra_flags=saved.extra_flags;
   saved.platform=platform;statue_uses++;statue_delay=4;mtn_save(slot,&saved,&bank);
  }
  if(ground&&!boardrider&&!liftRide&&!board64ride&&!cableride&&!finalRide&&!lowerRide&&platform!=32&&platform!=34&&platform!=43&&saved.platform!=(u32)platform){saved.platform=platform;saved.hp=health;saved.lives=lives;mtn_save(slot,&saved,&bank);}
  if(ground&&platform==46&&px>=3344&&!(saved.extra_flags&MTN_EXT_CLEAR)){saved.platform=46;saved.hp=health;saved.lives=lives;saved.extra_flags|=MTN_EXT_CLEAR;mtn_save(slot,&saved,&bank);clear_age=1;dir=0;face=1;attack=hit=invuln=knock=0;goto render_mountain;}
  if(press&KB){attack=22;game_audio_effect(&audio,SFX_SWORD);}
  // Actual early source board's two green gems (not the skull sign).
  // New independent high bits survive cold saves and checkpoint rollback.
  if(!mtn_exterior&&py<360){
   static const int egx[2]={321,347};
   for(int j=0;j<2;j++)if(!(saved.gems&(8388608u<<j))&&iabs(px-egx[j])<=14&&py+8>=170&&py-36<=182){saved.gems|=8388608u<<j;earlyGem[j]++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  }
  if(earlyWhipFlash)earlyWhipFlash--;
  if(earlyWhipDeath)earlyWhipDeath--;
  if(!mtn_exterior&&earlyWhipHp&&px>=260&&px<=410&&py<300){
   earlyWhipFace=px<earlyWhipX?-1:1;earlyWhipPhase=(earlyWhipPhase+1)%84;
   if(!earlyWhipFlash&&earlyWhipPhase<22&&t%3==0&&iabs(px-earlyWhipX)>20)earlyWhipX=clamp(earlyWhipX+earlyWhipFace,311,357);
   int gy=mtn_feet(48,earlyWhipX),extended=earlyWhipPhase>=44&&earlyWhipPhase<56;
   if(!earlyWhipFlash&&attack==18&&mtn_blade(px,py,face,earlyWhipX,gy)){
    earlyWhipHp--;earlyWhipHits++;earlyWhipFlash=16;starage=14;starx=earlyWhipX;stary=gy-24;game_audio_effect(&audio,SFX_HIT);
    if(!earlyWhipHp){earlyWhipDeath=48;saved.extra_flags|=MTN_EXT_EARLY_WHIP_DEAD;mtn_save(slot,&saved,&bank);}
   }
   int arc=extended&&mtn_box(px-8,py-36,px+8,py-2,earlyWhipFace<0?earlyWhipX-39:earlyWhipX+9,gy-39,earlyWhipFace<0?earlyWhipX-9:earlyWhipX+39,gy-17);
   if(earlyWhipHp&&!earlyWhipFlash&&!invuln&&(mtn_body(px,py,earlyWhipX,gy,40)||arc)){
    health--;earlyWhipWounds++;if(arc)earlyWhipArcHits++;hitcause=26;hit=21;invuln=60;attack=0;knock=px<earlyWhipX?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
  }
  if(earlyArchFlash)earlyArchFlash--;
  if(earlyArchDeath)earlyArchDeath--;
  if(!mtn_exterior&&earlyArchHp&&px>=290&&px<=510&&py<370){
   earlyArchFace=px<450?-1:1;earlyArchPhase=(earlyArchPhase+1)%96;
   if(earlyArchPhase==34&&!earlyArrowAge){earlyArrowX=(450+earlyArchFace*18)*256;earlyArrowY=258*256;earlyArrowDX=earlyArchFace*640;earlyArrowDY=py<255?-480:0;earlyArrowAge=75;earlyArrowShots++;}
   if(!earlyArchFlash&&attack==18&&mtn_blade(px,py,face,450,mtn_feet(49,450))){earlyArchHp--;earlyArchHits++;earlyArchFlash=16;starage=14;starx=450;stary=268;game_audio_effect(&audio,SFX_HIT);if(!earlyArchHp){earlyArchDeath=48;earlyArrowAge=0;saved.extra_flags|=MTN_EXT_EARLY_ARCH_DEAD;mtn_save(slot,&saved,&bank);}}
   if(earlyArchHp&&!earlyArchFlash&&!invuln&&mtn_body(px,py,450,mtn_feet(49,450),34)){health--;earlyArchWounds++;hitcause=27;hit=21;invuln=60;attack=0;knock=px<450?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
  }else if(px<280||py>430)earlyArchPhase=0;
  // Independent source arrow tip, swept through the actual frame delta.
  if(earlyArrowAge){int ox=earlyArrowX>>8,oy=earlyArrowY>>8;earlyArrowAge--;earlyArrowX+=earlyArrowDX;earlyArrowY+=earlyArrowDY;int tx=earlyArrowX>>8,ty=earlyArrowY>>8,hitTip=0;
   for(int j=0;j<=2;j++){int ax=ox+(tx-ox)*j/2,ay=oy+(ty-oy)*j/2;hitTip|=mtn_box(px-8,py-36,px+8,py-2,ax-3,ay-3,ax+3,ay+3);}
   if(!invuln&&!mtn_exterior&&hitTip){earlyArrowAge=0;earlyArrowHits++;health--;hitcause=28;hit=21;invuln=60;attack=0;knock=earlyArrowDX<0?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}else if(!ground){lethal7=1;lives=clamp(lives-1,0,3);saved.hp=0;saved.lives=lives;saved.flags|=MTN_RETRY_PENDING;mtn_save(slot,&saved,&bank);}}
  }
  if(lowerGuardFlash)lowerGuardFlash--;
  if(lowerGuardDeath)lowerGuardDeath--;
  if(mtn_exterior&&lowerGuardHp&&px>=2400&&px<=2600&&py>=830){
   lowerGuardDir=px<lowerGuardX?-1:1;
   if(!lowerGuardFlash&&iabs(px-lowerGuardX)>22){lowerGuardWalk++;if(t%3==0)lowerGuardX=clamp(lowerGuardX+lowerGuardDir,2438,2503);}else lowerGuardWalk=0;
   int gy=mtn_feet(50,lowerGuardX);
   if(!lowerGuardFlash&&attack==18&&mtn_blade(px,py,face,lowerGuardX,gy)){
    lowerGuardHp--;lowerGuardHits++;lowerGuardFlash=16;starage=14;starx=lowerGuardX;stary=gy-24;game_audio_effect(&audio,SFX_HIT);
    if(!lowerGuardHp){lowerGuardDeath=48;saved.extra_flags|=MTN_EXT_LOW71_GUARD;mtn_save(slot,&saved,&bank);}
   }
   if(lowerGuardHp&&!lowerGuardFlash&&!invuln&&mtn_body(px,py,lowerGuardX,gy,40)){health--;lowerGuardWounds++;hitcause=31;hit=21;invuln=60;attack=0;knock=px<lowerGuardX?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
  }
  if(lowerArchDeath)lowerArchDeath--;
  if(mtn_exterior&&lowerArchHp&&px>=2280&&px<=2500&&py>=830){
   lowerArchDir=px<2353?-1:1;lowerArchPhase=(lowerArchPhase+1)%120;
   if(lowerArchPhase==34&&!lowerArrowAge){lowerArrowX=(2353+lowerArchDir*18)*256;lowerArrowY=(884-32)*256;lowerArrowDX=lowerArchDir*900;lowerArrowDY=clamp((py-22-852)*12,-650,650);lowerArrowAge=70;lowerArrowShots++;}
   if(attack==18&&mtn_blade(px,py,face,2353,884)){lowerArchHp=0;lowerArchHits++;lowerArchDeath=48;lowerArrowAge=0;saved.extra_flags|=MTN_EXT_LOW71_ARCH;starage=14;starx=2353;stary=859;game_audio_effect(&audio,SFX_HIT);mtn_save(slot,&saved,&bank);}
   if(lowerArchHp&&!invuln&&mtn_body(px,py,2353,884,34)){health--;lowerArchWounds++;hitcause=32;hit=21;invuln=60;attack=0;knock=px<2353?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
  }
  if(lowerArrowAge){int ox=lowerArrowX>>8,oy=lowerArrowY>>8;lowerArrowAge--;lowerArrowX+=lowerArrowDX;lowerArrowY+=lowerArrowDY;int tx=lowerArrowX>>8,ty=lowerArrowY>>8,tiphit=0;
   for(int j=0;j<=2;j++){int ax=ox+(tx-ox)*j/2,ay=oy+(ty-oy)*j/2;tiphit|=mtn_box(px-8,py-36,px+8,py-2,ax-3,ay-3,ax+3,ay+3);}
   if(!invuln&&tiphit){lowerArrowAge=0;lowerArrowHits++;health--;hitcause=33;hit=21;invuln=60;attack=0;knock=lowerArrowDX<0?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}else if(!ground){lethal7=1;lives=clamp(lives-1,0,3);saved.hp=0;saved.lives=lives;saved.flags|=MTN_RETRY_PENDING;mtn_save(slot,&saved,&bank);}}
  }
  if(mtn_exterior&&!(saved.extra_flags&MTN_EXT_LOW71_HEART)&&iabs(px-2400)<=14&&py>=918&&py-36<=934){if(health<5)health++;saved.hp=health;saved.extra_flags|=MTN_EXT_LOW71_HEART;lowerHeart++;heartage=50;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  // Source exterior pickups: independent bits, real body/foot contact,
  // and ordinary saves roll back to the activated statue on life loss.
  if(mtn_exterior&&!(saved.flags&MTN_HEART2)&&iabs(px-1694)<=14&&py>=310&&py-38<=322){
   if(health<5){health++;}saved.flags|=MTN_HEART2;saved.hp=health;boardheart++;heartage=50;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);
  }
  if(mtn_exterior&&!(saved.gems&512)&&iabs(px-1751)<=14&&py+8>=383&&py-36<=395){saved.gems|=512;boardgem1++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(mtn_exterior&&!(saved.gems&1024)&&iabs(px-1824)<=14&&py+8>=408&&py-36<=420){saved.gems|=1024;boardgem2++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(mtn_exterior&&!(saved.gems&2048)&&iabs(px-1837)<=14&&py+8>=459&&py-36<=471){saved.gems|=2048;lowergem1++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(mtn_exterior&&!(saved.gems&4096)&&iabs(px-1725)<=14&&py+8>=488&&py-36<=500){saved.gems|=4096;lowergem2++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  // Actual lower source skull deck and two independent floating gems.
  // Source F10305–10330 shows a slash collectible, not a contact hazard.
  if(mtn_exterior&&!(saved.flags&MTN_SKULL3)&&attack==18&&mtn_blade(px,py,face,1725,mtn_feet(36,1725))){
   saved.flags|=MTN_SKULL3;skull3age=30;skull3hits++;game_audio_effect(&audio,SFX_HIT);mtn_save(slot,&saved,&bank);
  }
  if(mtn_exterior&&!(saved.gems&8192)&&iabs(px-1792)<=14&&py+8>=754&&py-36<=766){saved.gems|=8192;gem14gets++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(mtn_exterior&&!(saved.gems&16384)&&iabs(px-1852)<=14&&py+8>=794&&py-36<=806){saved.gems|=16384;gem15gets++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  // Actual F9890 guard; stationary ready and observed two-hit collapse.
  // Body collision, source flash and tumble; facing mirrors if approached
  // from the unobserved right. No invented firing or whip attack.
  if(archguardflash)archguardflash--;
  if(archguarddeath)archguarddeath--;
  if(archguardhp&&mtn_exterior){
   int ey=mtn_feet(30,archguardx);archguarddir=px<archguardx?-1:1;
   if(!archguardflash&&attack==18&&mtn_blade(px,py,face,archguardx,ey)){
    archguardhp--;archguardhits++;archguardflash=20;starage=20;starx=archguardx;stary=ey-23;game_audio_effect(&audio,SFX_HIT);
    if(!archguardhp){archguarddeath=72;archguarddeathdir=face;saved.flags|=MTN_ARCHGUARD_DEAD;mtn_save(slot,&saved,&bank);}
   }
   if(archguardhp&&!archguardflash&&!invuln&&mtn_body(px,py,archguardx,ey,42)){
    health--;archguardwounds++;hit=21;invuln=60;attack=0;knock=px<archguardx?-512:512;hitcause=13;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
  }
  // Individually source-traced spike tips, not a hitbox across open air.
  if(mtn_exterior&&!invuln){
   static const int sx59[4]={1775,1786,1798,1803},sy59[4]={500,503,512,500};
   int spike=0;for(int j=0;j<4;j++)spike|=mtn_box(px-8,py-34,px+8,py+1,sx59[j]-3,sy59[j],sx59[j]+4,534);
   if(spike){health--;spike59hits++;hit=21;invuln=60;attack=0;knock=px<1787?-512:512;hitcause=14;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
  }
  if(mtn_exterior&&!invuln){
   static const int sx60[4]={1660,1670,1681,1690},sy60[4]={540,535,538,534};
   int spike=0;for(int j=0;j<4;j++)spike|=mtn_box(px-8,py-34,px+8,py+1,sx60[j]-3,sy60[j],sx60[j]+4,559);
   if(spike){health--;spike60hits++;hit=21;invuln=60;attack=0;knock=px<1675?-512:512;hitcause=15;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
   // Actual source rotating star axle at x1541/y645. Damage only near
   // the visible ring, never across the full elevator gap.
   if(!invuln&&mtn_box(px-8,py-34,px+8,py-2,1533,637,1549,653)){health--;wheel60hits++;hit=21;invuln=60;attack=0;knock=512;hitcause=16;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
  }
  // F10425/F11600 source first lower bridge archer. The recorded
  // approach defeats it with one slash; the optional aim/loose interval
  // uses the same previously recovered archer cels and fitted timing.
  if(arch6death)arch6death--;
  if(mtn_exterior&&arch6hp&&px>=1900&&py>=850){
   arch6dir=px<1980?-1:1;
   arch6phase=(arch6phase+1)%96;
   if(arch6phase==44&&!arrow6age){
    arrow6dir=arch6dir;arrow6x=(1980+arrow6dir*6)*256;
    arrow6y=mtn_feet(39,1980)-29;arrow6age=55;arrow6shots++;
   }
   if(attack==18&&mtn_blade(px,py,face,1980,mtn_feet(39,1980))){
    arch6hp=0;arch6hits++;arch6death=48;arch6deathdir=face;
    saved.flags|=MTN_ARCHER6_DEAD;arrow6age=0;starage=14;starx=1980;stary=mtn_feet(39,1980)-25;
    game_audio_effect(&audio,SFX_HIT);mtn_save(slot,&saved,&bank);
   }
   if(arch6hp&&!invuln&&mtn_body(px,py,1980,mtn_feet(39,1980),32)){
    health--;arch6wounds++;hitcause=18;hit=21;invuln=60;attack=0;knock=px<1980?-512:512;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
  }else if(px<1880)arch6phase=0;
  if(arrow6age){
   arrow6age--;arrow6x+=arrow6dir*3*256;int tip=(arrow6x>>8)+arrow6dir*18;
   if(!invuln&&mtn_box(px-8,py-36,px+8,py-2,tip-4,arrow6y-3,tip+4,arrow6y+4)){
    arrow6age=0;arrow6hits++;health--;hitcause=19;hit=21;invuln=60;attack=0;knock=arrow6dir*512;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
  }
  if(mtn_exterior&&!(saved.gems&32768)&&iabs(px-1897)<=14&&py+8>=850&&py-36<=862){
   saved.gems|=32768;gem16gets++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);
  }
  // Separate source lower-right archer. Source aiming varies with
  // Sia's height; independent projectile leading tip, not shaft box.
  if(arch7death)arch7death--;
  if(mtn_exterior&&arch7hp&&px>=2044&&py>=750){
   arch7dir=px<2150?-1:1;
   arch7phase=(arch7phase+1)%144;
   if(arch7phase==30&&!arrow7age){
    arrow7dx=arch7dir*1126;arrow7x=(2150+arch7dir*18)*256;
    arrow7y=(mtn_feet(41,2150)-32)*256;
    int dist=iabs(px-(arrow7x>>8));if(dist<20)dist=20;
    int delta=py-22-(arrow7y>>8),rem=iabs(delta)*1126,quot=0;
    for(int bit=1024;bit;bit>>=1)if(rem>=dist*bit){rem-=dist*bit;quot+=bit;}
    arrow7dy=clamp(delta<0?-quot:quot,-1450,900);
    arrow7steep=iabs(arrow7dy)>650;arrow7age=65;arrow7shots++;
   }
   if(attack==18&&mtn_blade(px,py,face,2150,mtn_feet(41,2150))){
    arch7hp=0;arch7hits++;arch7death=48;arch7deathdir=face;
    saved.flags|=MTN_ARCHER7_DEAD;arrow7age=0;starage=14;starx=2150;stary=mtn_feet(41,2150)-25;
    game_audio_effect(&audio,SFX_HIT);mtn_save(slot,&saved,&bank);
   }
   if(arch7hp&&!invuln&&mtn_body(px,py,2150,mtn_feet(41,2150),34)){
    health--;arch7wounds++;hitcause=20;hit=21;invuln=60;attack=0;knock=px<2150?-512:512;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
  }else if(px<2038)arch7phase=0;
  if(arrow7age){
   int ox=arrow7x>>8,oy=arrow7y>>8;
   arrow7age--;arrow7x+=arrow7dx;arrow7y+=arrow7dy;int tx=arrow7x>>8,ty=arrow7y>>8,tiphit=0;
   for(int j=0;j<=2;j++){
    int sx=ox+(tx-ox)*j/2,sy=oy+(ty-oy)*j/2;
    tiphit|=mtn_box(px-8,py-36,px+8,py-2,sx-3,sy-3,sx+3,sy+3);
   }
   if(!invuln&&tiphit){
    arrow7age=0;arrow7hits++;health--;hitcause=21;hit=21;invuln=60;attack=0;knock=arrow7dx<0?-512:512;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
    else if(!ground){
     // Source airborne lethal hit drops to the rock first; journal the
     // life debit now, then display source collapse on actual landing.
     lethal7=1;lives=clamp(lives-1,0,3);saved.hp=0;saved.lives=lives;saved.flags|=MTN_RETRY_PENDING;mtn_save(slot,&saved,&bank);
    }
   }
  }
  if(!lethal7&&mtn_exterior&&!(saved.gems&65536)&&iabs(px-2068)<=14&&py+8>=828&&py-36<=840){
   saved.gems|=65536;gem17gets++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);
  }
  // Actual suspended-route gem and independently saved blue orb.
  // Body overlap on the moving board is valid: source collects both
  // while riding, not by requiring an artificial jump.
  if(!lethal7&&mtn_exterior&&!(saved.gems&131072u)&&iabs(px-2279)<=14&&py+8>=711&&py-36<=723){saved.gems|=131072u;gem18gets++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(!lethal7&&mtn_exterior&&!(saved.flags&MTN_BLUE3)&&iabs(px-2330)<=14&&py>=687&&py-36<=703){saved.flags|=MTN_BLUE3;blue3gets++;blue3age=175;game_audio_effect(&audio,SFX_ORB);mtn_save(slot,&saved,&bank);}
  // Actual source cave collectibles, including the first mid-air gem.
  if(!lethal7&&mtn_exterior&&!(saved.gems&262144u)&&iabs(px-2432)<=14&&py+8>=711&&py-36<=723){saved.gems|=262144u;gem19gets++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(!lethal7&&mtn_exterior&&platform>=45){
   static const int gx[3]={2880,3012,3253},gy[3]={596,602,588};
   for(int j=0;j<3;j++)if(!(saved.gems&(1048576u<<j))&&iabs(px-gx[j])<=14&&py+8>=gy[j]-6&&py-36<=gy[j]+6){saved.gems|=1048576u<<j;finalGem[j]++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  }
  if(!lethal7&&mtn_exterior&&!(saved.gems&524288u)&&iabs(px-2487)<=14&&py+8>=711&&py-36<=723){saved.gems|=524288u;gem20gets++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(mtn_exterior&&!(saved.extra_flags&MTN_EXT_SKULL4)&&attack==18&&mtn_blade(px,py,face,2458,mtn_feet(44,2458))){saved.extra_flags|=MTN_EXT_SKULL4;skull4age=30;skull4hits++;game_audio_effect(&audio,SFX_HIT);mtn_save(slot,&saved,&bank);}
  // F6580–6650: the same red nest bird launches and follows the
  // tenth ladder from above. F6725–6740: it dives at the first lower
  // moving board, wounds on real body contact, then exits left/up.
  // No second enemy or automatic health debit. Preserve the nest's
  // existing defeat flag and the earlier optional upper encounter.
  if(mtn_exterior&&nest5hp&&!nest5lower&&((climb==10&&py>=755)||(px>=2580&&px<=2635&&py>=735&&py<=800&&dir>0))){
   nest5lower=1;if(!nest5fly){nest5fly=1;nest5x=2463;nest5y=674;nest5dir=1;}
  }
  if(mtn_exterior&&nest5hp&&((px>=2400&&px<=2540)||nest5lower)&&nest5lower<4){
   if(nest5fly){
    nest5fly++;int tx,ty,sp=2;
    if(nest5lower==1){
     tx=clamp(px+22,2500,2685);ty=clamp(py-100,665,830);sp=py<820?5:3;
     if(lowerRide==1){nest5dive++;if(nest5dive>=22)nest5lower=2;}
     else nest5dive=0;
     if(py<730||px<2400||px>2780)nest5lower=3;
    }else if(nest5lower==2){
     tx=clamp(px+6,2580,2700);ty=clamp(py-28,845,948);sp=3;
     if(++nest5dive>=112||px<2560||px>2730||py<825)nest5lower=3;
    }else if(nest5lower>=3){tx=2500;ty=730;sp=4;nest5retreat++;}
    else{int ph=nest5fly%112;tx=ph<58?clamp(px+nest5dir*18,2420,2530):2463;ty=ph<26?665:ph<58?clamp(py-33,668,725):ph<80?674:691;}
    if(tx!=nest5x)nest5dir=tx>nest5x?1:-1;
    nest5x=approach(nest5x,tx,sp);nest5y=approach(nest5y,ty,sp);
    if(nest5lower==3&&nest5retreat>=65){nest5lower=4;}
   }
   int nx=nest5fly?nest5x:2463,ny=nest5fly?nest5y+21:695;
   if(nest5lower<4&&!nest5flash&&attack==18&&mtn_blade(px,py,face,nx,ny)){nest5hp--;nest5hits++;nest5flash=14;starage=14;starx=nx;stary=ny-24;game_audio_effect(&audio,SFX_HIT);if(!nest5hp){nest5death=42;if(!nest5fly){nest5x=nx;nest5y=ny-21;}saved.extra_flags|=MTN_EXT_NEST5_DEAD;mtn_save(slot,&saved,&bank);}else if(!nest5fly){nest5fly=1;nest5x=nx;nest5y=ny-21;nest5dir=face;}}
   if(nest5hp&&nest5lower<3&&(nest5lower==0||nest5lower==2)&&!climb&&!nest5flash&&!invuln&&mtn_body(px,py,nx,ny,nest5fly?37:30)){health--;nest5wounds++;if(nest5lower==2)nest5lower=3;hit=21;invuln=60;attack=0;knock=px<nx?-512:512;hitcause=24;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}if(!nest5fly){nest5fly=1;nest5x=nx;nest5y=ny-21;nest5dir=px<nx?-1:1;}}
  }
  // Actual F12350–12530 upper-shelf red flyer. Source wing and spin
  // poses, fitted pursuit, source observed airborne/body injuries and
  // last downward defeat. Independent of the lower perched nest.
  if(mtn_exterior&&fly6hp&&(fly6phase||(climb==9&&py<716)||(platform==45&&(dir||(press&(KA|KB)))))){
   fly6phase++;int ph=fly6phase%116;int tx=ph<38?clamp(px+(fly6face>0?24:-24),2548,2770):ph<77?clamp(px+(fly6face>0?-18:18),2548,2770):clamp(px+32,2548,2770);
   int ty=ph<25?610:ph<58?clamp(py-35,605,650):ph<84?610:632;
   if(tx!=fly6x)fly6face=tx>fly6x?1:-1;fly6x=approach(fly6x,tx,2);fly6y=approach(fly6y,ty,2);fly6spin=(ph>=26&&ph<40)||(ph>=88&&ph<102);
   int nx=fly6x,ny=fly6y+21;
   if(!fly6flash&&attack==18&&mtn_blade(px,py,face,nx,ny)){fly6hp--;fly6hits++;fly6flash=15;starage=14;starx=nx;stary=ny-24;game_audio_effect(&audio,SFX_HIT);if(!fly6hp){fly6death=42;saved.extra_flags|=MTN_EXT_FLY6_DEAD;mtn_save(slot,&saved,&bank);}}
   if(fly6hp&&!fly6flash&&!invuln&&!climb&&(mtn_body(px,py,nx,ny,37)||(fly6spin&&mtn_box(px-8,py-36,px+8,py-2,nx-25,ny-28,nx+25,ny-8)))){health--;fly6wounds++;hit=21;invuln=60;attack=0;knock=px<nx?-512:512;hitcause=25;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
  }
  // Source F11980/F11985 stationary whip guard, source two visible
  // strikes in F11990/F12010, repeated earlier same-species death cels.
  if(cableguardflash)cableguardflash--;
  if(cableguarddeath)cableguarddeath--;
  if(mtn_exterior&&cableguardhp&&px>=2080&&py<850){
   cableguarddir=px<2135?-1:1;
   if(!cableguardflash&&attack==18&&mtn_blade(px,py,face,2135,mtn_feet(42,2135))){
    cableguardhp--;cableguardhits++;cableguardflash=20;starage=14;starx=2135;stary=mtn_feet(42,2135)-24;
    game_audio_effect(&audio,SFX_HIT);
    if(!cableguardhp){cableguarddeath=60;cableguarddeathdir=face;saved.flags|=MTN_CABLEGUARD_DEAD;mtn_save(slot,&saved,&bank);}
   }
   if(cableguardhp&&!cableguardflash&&!invuln&&mtn_body(px,py,2135,mtn_feet(42,2135),40)){
    health--;cableguardwounds++;hitcause=22;hit=21;invuln=60;attack=0;knock=px<2135?-512:512;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
  }
  // Individually traced source spike heads; the rock beneath is
  // collision-capable but unsafe for a checkpoint save.
  if(mtn_exterior&&!invuln&&px>=2198&&py>=780&&py<=850){
   static const int tipx[7]={2214,2224,2234,2237,2241,2257,2263};
   static const int tipy[7]={792,793,799,810,791,794,798};
   for(int j=0;j<7;j++)if(mtn_box(px-8,py-34,px+8,py-2,tipx[j]-4,tipy[j],tipx[j]+5,820)){
    health--;spike65hits++;hitcause=23;hit=21;invuln=60;attack=0;knock=px<2236?-512:512;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}break;
   }
  }
  // The actual lower sign-ledge guard walks a short path (observed
  // source F10190–10210). Two hits fitted; no invented ranged weapon.
  if(lowguardflash)lowguardflash--;
  if(lowguarddeath)lowguarddeath--;
  if(lowguardhp&&mtn_exterior&&py>=590&&iabs(px-lowguardx)<180){
   if(!lowguardflash&&t%3==0){lowguardx+=lowguarddir;if(lowguardx<=1700||lowguardx>=1730){lowguardx=clamp(lowguardx,1700,1730);lowguarddir=-lowguarddir;}}
   int gy=mtn_feet(35,lowguardx);
   if(!lowguardflash&&attack==18&&mtn_blade(px,py,face,lowguardx,gy)){
    lowguardhp--;lowguardhits++;lowguardflash=20;starage=20;starx=lowguardx;stary=gy-23;game_audio_effect(&audio,SFX_HIT);
    if(!lowguardhp){lowguarddeath=62;lowguarddeathdir=face;saved.flags|=MTN_LOWGUARD_DEAD;mtn_save(slot,&saved,&bank);}
   }
   if(lowguardhp&&!lowguardflash&&!invuln&&mtn_body(px,py,lowguardx,gy,42)){health--;lowguardwounds++;hit=21;invuln=60;attack=0;knock=px<lowguardx?-512:512;hitcause=17;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
  }
  if(!(saved.gems&1)&&iabs(px-67)<=16&&iabs(py-328)<=26){saved.gems|=1;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(birdhp&&attack==18&&iabs(px-124)<45&&iabs(py-338)<45&&((face>0&&px<=124)||(face<0&&px>=124))){birdhp--;birdhits++;game_audio_effect(&audio,SFX_HIT);if(!birdhp){birddeath=26;saved.flags|=MTN_BIRD_DEAD;mtn_save(slot,&saved,&bank);}}
  if(birdhp&&!invuln&&iabs(px-124)<19&&iabs(py-338)<23){health--;hit=21;invuln=60;attack=0;knock=px<124?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
  if(flyhp&&flyage&&attack==18&&iabs(px-flyx)<44&&iabs(py-27-flyy)<36&&((face>0&&px<=flyx)||(face<0&&px>=flyx))){
   flyhp--;flyhits++;game_audio_effect(&audio,SFX_HIT);
   if(!flyhp){flydeath=30;saved.flags|=MTN_FLY_DEAD;mtn_save(slot,&saved,&bank);}
  }
  if(flyhp&&flyage&&!invuln&&iabs(px-flyx)<25&&iabs(py-23-flyy)<25){
   health--;flywounds++;hit=21;invuln=60;attack=0;knock=px<flyx?-512:512;game_audio_effect(&audio,SFX_HIT);
   if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  // Observed lower left gem, then the third gem over the lower ladder floor.
  if(!(saved.gems&2)&&iabs(px-41)<=17&&iabs(py-478)<=27){saved.gems|=2;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(!(saved.gems&4)&&iabs(px-86)<=17&&iabs(py-548)<=27){saved.gems|=4;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  // Fourth gem floats beneath the third rock lip. Ordinary airborne
  // overlap, never a floor/ladder reward.
  if(!(saved.gems&8)&&!ground&&!climb&&iabs(px-325)<=15&&iabs(py-736)<=22){saved.gems|=8;gem4air++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  // Source optional red heart above the arch; body overlap only.
  // Persist the healed HP and consumption bit together before landing.
  if(!(saved.flags&MTN_HEART)&&!ground&&!climb&&iabs(px-488)<=14&&py>=699&&py-40<=712){
   int before=health;health=clamp(health+1,0,5);heartheal=health-before;heartage=120;
   saved.hp=health;saved.lives=lives;saved.flags|=MTN_HEART;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);
  }
  if(!(saved.gems&16)&&!ground&&!climb&&iabs(px-580)<=15&&iabs(py-836)<=25){saved.gems|=16;gem5air++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(!(saved.gems&32)&&!ground&&!climb&&iabs(px-633)<=15&&iabs(py-840)<=25){saved.gems|=32;gem6air++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(arrowage&&!invuln&&iabs(px-(arrowx>>8))<=13&&py>=arrowy-3&&py-41<=arrowy+3){
   arrowage=0;arrowhits++;health--;hit=21;invuln=60;attack=0;knock=arrowdir*512;game_audio_effect(&audio,SFX_HIT);
   if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  if(archerhp&&attack==18&&iabs(px-696)<42&&iabs(py-891)<44&&((face>0&&px<=696)||(face<0&&px>=696))){
   archerhp--;archerhits++;archerflash=12;game_audio_effect(&audio,SFX_HIT);
   if(!archerhp){archerdeath=48;arrowage=0;saved.flags|=MTN_ARCHER_DEAD;mtn_save(slot,&saved,&bank);}
  }
  int macefloor=mtn_feet(macex<888?17:18,macex);
  if(macehp&&!maceflash&&attack==18&&mtn_blade(px,py,face,macex,macefloor)){
   macehp--;macehits++;maceflash=12;starage=14;starx=macex;stary=macefloor-25;
   game_audio_effect(&audio,SFX_HIT);
   if(!macehp){macedeath=60;macedeathdir=face;saved.flags|=MTN_MACE_DEAD;mtn_save(slot,&saved,&bank);}
  }
  int maceweapon=macephase>=39&&macephase<=48&&mtn_box(px-8,py-36,px+8,py-2,maceface<0?macex-23:macex+5,macefloor-39,maceface<0?macex-5:macex+23,macefloor-12);
  if(macehp&&!maceflash&&!invuln&&(maceweapon||mtn_body(px,py,macex,macefloor,38))){
   health--;macewounds++;hitcause=1;hit=21;invuln=60;attack=0;knock=px<macex?-512:512;game_audio_effect(&audio,SFX_HIT);
   if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  arrow2tip=(arrow2x>>8)+arrow2dir*18;
  if(arrow2age&&!invuln&&mtn_box(px-8,py-36,px+8,py-2,arrow2tip-4,arrow2y-3,arrow2tip+4,arrow2y+4)){
   arrow2age=0;arrow2hits++;health--;hitcause=2;hit=21;invuln=60;attack=0;knock=arrow2dir*512;game_audio_effect(&audio,SFX_HIT);
   if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  if(archer2hp&&!archer2flash&&attack==18&&mtn_blade(px,py,face,1001,907)){
   archer2hp--;archer2hits++;archer2flash=12;starage=14;starx=1001;stary=882;
   game_audio_effect(&audio,SFX_HIT);
   if(!archer2hp){archer2death=48;archer2deathdir=face;saved.flags|=MTN_ARCHER2_DEAD;mtn_save(slot,&saved,&bank);}
  }
  if(archer2hp&&!archer2flash&&!invuln&&mtn_body(px,py,1001,907,32)){
   archer2bodyhits++;health--;hitcause=3;hit=21;invuln=60;attack=0;knock=px<1001?-512:512;game_audio_effect(&audio,SFX_HIT);
   if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  // The actual source companion appears along the long-board jump
  // (F1935, F8860–8890). Reuse genuine source wing cels and fly out
  // rather than invent motion for the static recorded cloud/rope.
  if(px>=830&&px<=1110&&!ground&&py<940){
   if(!owl53age){owl53x=px+42;owl53y=py-100;}
   owl53age=105;
  }
  // In F6580–7360 the companion is absent from the lower cave.
  if(mtn_exterior&&py>=730&&(platform==44||platform>=50||climb==10))owl53age=0;
  else if(climb>=5||(platform>=23&&dir)){
   if(!owl53age){owl53x=px-30;owl53y=py-80;}
   owl53age=100;
  }
  if(owl53age){
   owl53age--;owl53pose=(t/6)%3;
   owl53x=approach(owl53x,px+42,3);
   owl53y=approach(owl53y,py-88+(int)((t/4)%7)-(owl53age<24?24-owl53age:0),3);
  }
  if(guardhp&&attack==18&&iabs(px-126)<43&&iabs(py-490)<46&&((face>0&&px<=126)||(face<0&&px>=126))){
   guardhp--;guardhits++;game_audio_effect(&audio,SFX_HIT);
   if(!guardhp){guarddeath=48;saved.flags|=MTN_GUARD_DEAD;mtn_save(slot,&saved,&bank);}
  }
  if(guardhp&&!invuln&&iabs(px-126)<28&&iabs(py-490)<30&&guardphase>=20&&guardphase<=34){
   health--;guardwounds++;hit=21;invuln=60;attack=0;knock=px<126?-512:512;game_audio_effect(&audio,SFX_HIT);
   if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  if(!(saved.flags&MTN_SKULL)&&attack==18&&iabs(px-22)<42&&iabs(py-500)<34&&((face>0&&px<=22)||(face<0&&px>=22))){
   saved.flags|=MTN_SKULL;skullage=30;skullhits++;game_audio_effect(&audio,SFX_HIT);mtn_save(slot,&saved,&bank);
  }
  // The repeated source nest uses the same observed creature species.
  if(bird2hp&&attack==18&&iabs(px-310)<45&&iabs(py-534)<45&&((face>0&&px<=310)||(face<0&&px>=310))){
   bird2hp--;game_audio_effect(&audio,SFX_HIT);if(!bird2hp){bird2death=26;saved.flags|=MTN_BIRD2_DEAD;mtn_save(slot,&saved,&bank);}
  }
  if(bird2hp&&!invuln&&iabs(px-310)<19&&iabs(py-534)<23){
   health--;hit=21;invuln=60;attack=0;knock=px<310?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  // Source spike bank at the ladder floor. The damage interval is fitted.
  if(platform==7&&ground&&!invuln&&px>=162&&px<=196){
   health--;hit=21;invuln=60;attack=0;knock=face<0?512:-512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  // Valid lower platforms are below v0.48's old y483 cap. Only a genuine
  // unsupported drop past the current source route or depleted HP costs life.
  // Source lower armored guard and floating blue energy pickup.
  if(guard2hp&&attack==18&&iabs(px-22)<43&&iabs(py-mtn_feet(10,22))<43&&((face>0&&px<=22)||(face<0&&px>=22))){
   guard2hp--;guard2hits++;guard2flash=12;game_audio_effect(&audio,SFX_HIT);
   if(!guard2hp){saved.flags|=MTN_GUARD2_DEAD;mtn_save(slot,&saved,&bank);}
  }
  if(guard2hp&&!invuln&&iabs(px-22)<24&&iabs(py-mtn_feet(10,22))<30&&guard2phase>=20&&guard2phase<=34){
   health--;guard2wounds++;hit=21;invuln=60;attack=0;knock=px<22?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  if(!(saved.flags&MTN_BLUE)&&iabs(px-13)<=18&&iabs(py-699)<=36){
   saved.flags|=MTN_BLUE;blueage=175;game_audio_effect(&audio,SFX_ORB);mtn_save(slot,&saved,&bank);
  }
  if(ground&&platform==10&&!invuln&&((px>=116&&px<=157)||(px>=184&&px<=234))){
   health--;hit=21;invuln=60;attack=0;knock=face<0?512:-512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  // Source dark armored guard moves within the lower left slope.
  if(guard3hp&&attack==18&&iabs(px-guard3x)<43&&iabs(py-mtn_feet(12,guard3x))<40&&((face>0&&px<=guard3x)||(face<0&&px>=guard3x))){
   guard3hp--;guard3hits++;guard3flash=12;game_audio_effect(&audio,SFX_HIT);
   if(!guard3hp){guard3death=48;saved.flags|=MTN_GUARD3_DEAD;mtn_save(slot,&saved,&bank);}
  }
  if(guard3hp&&!invuln&&iabs(px-guard3x)<24&&iabs(py-mtn_feet(12,guard3x))<28&&guard3phase>=19&&guard3phase<=35){
   health--;guard3wounds++;hit=21;invuln=60;attack=0;knock=px<guard3x?-512:512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  if(!(saved.flags&MTN_SKULL2)&&attack==18&&iabs(px-98)<42&&iabs(py-mtn_feet(12,98))<34&&((face>0&&px<=98)||(face<0&&px>=98))){
   saved.flags|=MTN_SKULL2;skull2age=30;skull2hits++;game_audio_effect(&audio,SFX_HIT);mtn_save(slot,&saved,&bank);
  }
  if(ground&&platform==12&&!invuln&&px>=286&&px<=365){
   health--;hit=21;invuln=60;attack=0;knock=face<0?512:-512;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
  }
  // Old upper gap remains a true invalid route. The new descent from
  // third lip engages expanded camera and valid lower supports.
  // Two actual source green gems at the west of the upper cave deck
  // (F9060/F9070): distinct ordinary airborne overlap, not auto-awards.
  if(!(saved.gems&64)&&!ground&&!climb&&!grab55&&iabs(px-1229)<=15&&py>=700&&py-36<=717){saved.gems|=64;gem7air++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(!(saved.gems&128)&&!ground&&!climb&&!grab55&&iabs(px-1234)<=15&&py>=751&&py-36<=766){saved.gems|=128;gem8air++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(!(saved.gems&256)&&!ground&&!climb&&!grab55&&iabs(px-1230)<=15&&py>=573&&py-36<=590){saved.gems|=256;gem9air++;game_audio_effect(&audio,SFX_GEM);mtn_save(slot,&saved,&bank);}
  if(!(saved.flags&MTN_BLUE2)&&!ground&&!climb&&!grab55&&iabs(px-1460)<=15&&py>=528&&py-36<=548){saved.flags|=MTN_BLUE2;blue2age=175;blue2gets++;game_audio_effect(&audio,SFX_ORB);mtn_save(slot,&saved,&bank);}
  for(int j=0;j<4;j++){
   MtnUpperEnemy*e=&upper[j];int fy0=mtn_feet(upperplat[j],e->x);
   int same=(platform==upperplat[j])||(j<2&&climb==6&&py<=fy0+8)||(j==2&&grab55&&grabtarget==25)||(j==3&&climb==7&&py<=fy0+8);
   if(same&&e->hp&&!e->flash&&attack==18&&mtn_blade(px,py,face,e->x,fy0)){
    e->hp--;e->hits++;e->flash=22;starage=22;starx=e->x;stary=fy0-25;game_audio_effect(&audio,SFX_HIT);
    if(!e->hp){e->death=48;e->deathdir=face;e->arrowage=0;saved.flags|=upperflag[j];mtn_save(slot,&saved,&bank);}
   }
   int weapon=(j==0||j==2)&&e->phase>=38&&e->phase<=51&&mtn_box(px-8,py-36,px+8,py-2,e->face<0?e->x-(j==2?38:24):e->x+5,fy0-41,e->face<0?e->x-5:e->x+(j==2?38:24),fy0-10);
   if(same&&e->hp&&!e->flash&&!invuln&&(weapon||(!grab55&&mtn_body(px,py,e->x,fy0,36)))){
    health--;e->wounds++;hit=21;invuln=60;attack=0;knock=px<e->x?-512:512;hitcause=7+j*2;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
   // The two actual upper archers own separate projectiles. Sweep their
   // actual rendered leading tip over the previous/current 3px motion.
   if(e->arrowage&&!invuln){
    int ok=0;
    for(int h=0;h<=3;h++)ok|=mtn_box(px-8,py-36,px+8,py-2,e->tip-e->arrowdir*h-3,e->arrowy-3,e->tip-e->arrowdir*h+4,e->arrowy+4);
    if(ok){e->arrowage=0;e->arrowhits++;health--;hit=21;invuln=60;attack=0;knock=e->arrowdir*512;hitcause=8+j*2;game_audio_effect(&audio,SFX_HIT);if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}}
   }
  }
  if(arch3hp){arch3face=px<1217?-1:1;
   if(!arch3flash&&attack==18&&mtn_blade(px,py,face,1217,990)){
    arch3hp--;arch3hits++;arch3flash=22;starage=22;starx=1217;stary=960;game_audio_effect(&audio,SFX_HIT);
    if(!arch3hp){arch3death=48;arch3deathdir=face;diagage=0;saved.flags|=MTN_ARCHER3_DEAD;mtn_save(slot,&saved,&bank);}
   }
   if(arch3hp&&!arch3flash&&!invuln&&mtn_body(px,py,1217,990,40)){
    health--;arch3wounds++;hit=21;invuln=60;attack=0;knock=px<1217?-512:512;hitcause=5;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
  }
  if(nest3hp){
   int nx=nest3fly?nest3x:1347,ny=nest3fly?nest3y+19:829;
   int blade=mtn_blade(px,py,face,nx,ny);
   if(!nest3flash&&attack==18&&blade){
    nest3hp--;nest3hits++;nest3flash=20;starage=22;starx=nx;stary=ny-24;game_audio_effect(&audio,SFX_HIT);
    if(!nest3hp){nest3death=36;saved.flags|=MTN_NEST3_DEAD;mtn_save(slot,&saved,&bank);}
    else if(!nest3fly){nest3fly=1;nest3x=1347;nest3y=807;nest3dir=px<1347?1:-1;}
   }
   if(nest3hp&&!nest3flash&&!invuln&&mtn_body(px,py,nx,ny,nest3fly?37:30)){
    health--;nest3wounds++;hit=21;invuln=60;attack=0;knock=px<nx?-512:512;hitcause=6;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
    if(!nest3fly){nest3fly=1;nest3x=1347;nest3y=807;nest3dir=px<1347?1:-1;}
   }
   if(!nest3fly&&nest3phase>=60&&px>=1390){nest3fly=1;nest3x=1347;nest3y=807;nest3dir=1;}
  }
  if(nest4flash)nest4flash--;
  if(nest4death){nest4death--;nest4y+=2;}
  if(nest4hp&&mtn_exterior&&py<440&&px>=1430){
   nest4phase++;
   if(!nest4fly&&nest4phase>=50){nest4fly=1;nest4x=1493;nest4y=323;nest4dir=px<1493?-1:1;}
   if(nest4fly){
    nest4fly++;int ph=nest4fly%112;
    int tx=ph<58?clamp(px+nest4dir*22,1448,1580):1493;
    int ty=ph<26?279:ph<58?clamp(py-33,290,337):ph<80?285:323;
    if(tx!=nest4x)nest4dir=tx>nest4x?1:-1;
    nest4x=approach(nest4x,tx,2);nest4y=approach(nest4y,ty,2);
   }
   int nx=nest4fly?nest4x:1493,ny=nest4fly?nest4y+21:351;
   if(!nest4flash&&attack==18&&mtn_blade(px,py,face,nx,ny)){
    nest4hp--;nest4hits++;nest4flash=12;starage=14;starx=nx;stary=ny-22;game_audio_effect(&audio,SFX_HIT);
    if(!nest4hp){nest4death=42;if(!nest4fly){nest4x=nx;nest4y=ny-21;}saved.flags|=MTN_NEST4_DEAD;mtn_save(slot,&saved,&bank);}
    else if(!nest4fly){nest4fly=1;nest4x=nx;nest4y=ny-21;nest4dir=face;}
   }
   if(nest4hp&&!nest4flash&&!invuln&&mtn_body(px,py,nx,ny,nest4fly?37:30)){
    health--;nest4wounds++;hit=21;invuln=60;attack=0;knock=px<nx?-512:512;hitcause=12;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
   }
  }
  if(diagage){
   // Sweep the short previous-to-current leading point segment.
   // Fixed 2-pixel tip radius and three sampled positions at <=2 px
   // spacing. Shaft and feather are intentionally not collision boxes.
   int tx=diagx>>8,ty=diagy>>8,ox=diagprevx>>8,oy=diagprevy>>8;
   int tiphit=0;
   for(int j=0;j<=2;j++){
    int sx=ox+(tx-ox)*j/2,sy=oy+(ty-oy)*j/2;
    tiphit|=mtn_box(px-8,py-36,px+8,py-2,sx-2,sy-2,sx+3,sy+3);
   }
   if(!invuln&&tiphit){
    diaghits++;hitcause=4;diagage=0;health--;hit=21;invuln=60;
    attack=0;knock=0;game_audio_effect(&audio,SFX_HIT);
    if(health>0){saved.hp=health;mtn_save(slot,&saved,&bank);}
    else if(ground){
     // Commit life debit and pending retry before displaying death.
     // Preserve old scene/count until the source loading transition.
     lives=clamp(lives-1,0,3);saved.hp=0;saved.lives=lives;saved.flags|=MTN_RETRY_PENDING;
     mtn_save(slot,&saved,&bank);deathseq=1;deathface=face;hit=0;invuln=0;knock=0;dir=0;
     arrowage=arrow2age=0;starage=0;owl53age=0;
     goto render_mountain;
    }
   }else if(!tiphit&&mtn_box(px-8,py-36,px+8,py-2,tx+5,ty+5,tx+30,ty+30)){
    // Confirm an actual opaque source shaft/feather pixel intersects
    // the protagonist body, rather than counting a broad empty box.
    int ol=clamp(px-8-(tx-5),10,40),or=clamp(px+8-(tx-5),10,40);
    int ot=clamp(py-36-(ty-5),10,40),ob=clamp(py-2-(ty-5),10,40),overlap=0;
    for(int sy=ot;sy<ob&&!overlap;sy++)for(int sx=ol;sx<or;sx++)if(mountain54_arrow[sy*40+sx]){overlap=1;break;}
    if(overlap)diagmisses++;
   }
  }
  // The repeated source archer encounters show the same grounded
  // collapse/life display on an exhausted heart. Apply the established
  // source retry to new grounded cave contacts, not the legacy void path.
  if(lethal7&&(ground||(platform>=47&&platform<=49&&px>295&&py>460)||(platform<50&&py>MTN_VOID_Y)||(platform>=29&&px>=1450&&py>mtn_exterior_void(platform,px)))){
   if(!ground){falls++;fallseq=1;deathseq=64;}else deathseq=1;
   deathface=face;hit=0;invuln=0;knock=0;attack=0;dir=0;
   arrowage=arrow2age=diagage=arrow6age=arrow7age=0;for(int j=0;j<4;j++)upper[j].arrowage=0;starage=0;owl53age=0;goto render_mountain;
  }
  if(!lethal7&&!ground&&!climb&&!grab55&&platform>=47&&platform<=49&&px>295&&py>460){
   falls++;lives=clamp(lives-1,0,3);health=0;saved.hp=0;saved.lives=lives;saved.flags|=MTN_RETRY_PENDING;mtn_save(slot,&saved,&bank);fallseq=1;deathseq=64;hit=0;invuln=0;knock=0;attack=0;dir=0;earlyArrowAge=0;game_audio_effect(&audio,SFX_HIT);goto render_mountain;
  }
  if(!lethal7&&health<=0&&ground&&platform>=20){
   lives=clamp(lives-1,0,3);saved.hp=0;saved.lives=lives;saved.flags|=MTN_RETRY_PENDING;
   mtn_save(slot,&saved,&bank);deathseq=1;deathface=face;hit=0;invuln=0;knock=0;attack=0;dir=0;
   arrowage=arrow2age=diagage=arrow6age=arrow7age=0;for(int j=0;j<4;j++)upper[j].arrowage=0;starage=0;owl53age=0;goto render_mountain;
  }
  if(!lethal7&&(saved.flags&MTN_STATUE)&&((!ground&&!climb&&!grab55&&((platform<50&&py>MTN_VOID_Y)||(platform>=29&&px>=1450&&py>mtn_exterior_void(platform,px))))||health<=0)){
   falls++;lives=clamp(lives-1,0,3);health=0;saved.hp=0;saved.lives=lives;saved.flags|=MTN_RETRY_PENDING;
   mtn_save(slot,&saved,&bank);fallseq=1;deathseq=64;hit=0;invuln=0;knock=0;attack=0;dir=0;
   arrowage=arrow2age=diagage=arrow6age=arrow7age=0;for(int j=0;j<4;j++)upper[j].arrowage=0;starage=0;owl53age=0;
   game_audio_effect(&audio,SFX_HIT);goto render_mountain;
  }
  if(!lethal7&&((!ground&&!climb&&!grab55&&py>((platform<=7&&px>315)?630:(platform>=50?1000:(px>=1185&&px<=1263?1040:MTN_VOID_Y))))||health<=0)){falls++;lives=clamp(lives-1,0,3);health=5;death=30;grab55=pull55=0;platform=saved.platform;x=mtn_home[platform]*256;y=mtn_feet(platform,x>>8)*256;ground=1;climb=0;vy=0;knock=0;attack=0;saved.hp=health;saved.lives=lives;mtn_save(slot,&saved,&bank);}
  if(death>0)death--;
  if(death==29){arrowage=0;archerphase=0;arrow2age=0;archer2phase=0;macephase=0;starage=0;}
render_mountain:
  px=x>>8;py=y>>8;int opening=platform<=3&&px<=189;
  if(mtn_exterior){cx=approach(cx,clamp((px-85)&~1,0,MTN_CAM_X),4);if(!fallseq)cy=approach(cy,clamp(((platform>=29&&px>=1450&&!ground&&py>mtn_exterior_void(platform,px))?mtn_exterior_void(platform,px):py)-100,180,MTN_CAM_Y),4);}
  else if(platform>=47||(platform<=1&&px>125&&py<275)){cx=approach(cx,clamp((px-70)&~1,0,405),4);cy=approach(cy,clamp(py-100,0,220),4);}
  else {cx=approach(cx,clamp((px-85)&~1,0,opening?48:((platform>=8||(platform==7&&py>630))?(px>=265||py>=800?((px>=1270&&py<550)?1292:(px>=1270&&py<650)?1308:MTN_LEGACY_CAM_X):112):252)),4);cy=approach(cy,clamp(py-100,(px>=1140&&py<750)?368:((px>=1200&&py>=650)?650:0),opening?314:MTN_CAM_Y),4);}
  if(mtn_exterior&&px>2772&&cy>539&&!ground)cy=539;
  mtn_draw(cx,cy,front,mtn_exterior);
  volatile u16*target=(volatile u16*)(front?0x06000000:0x0600A000);
  if(mtn_exterior&&cy+160>830&&cx+240>2300&&cx<2740){
   for(int j=0;j<2;j++)by_sparse_fast(target,mountain71_lift,mountain71_lift_runs,mountain71_lift_offs,64,24,0,lowerX[j]-32-cx,lowerY[j]-8-cy);
   if(lowerGuardHp||lowerGuardDeath){
    // F6860 walking sword, F6865 ready, F6875 white flash,
    // F6891 settling, F6893 prone; corpse leaves at F6905.
    int pose=lowerGuardHp?(lowerGuardFlash&&((lowerGuardFlash>>1)&1)?2:((lowerGuardWalk/10)&1)):lowerGuardDeath>30?3:4;
    if(lowerGuardDir>0)pose+=5;
    by_sparse_fast(target,mountain72_guard,mountain72_guard_runs,mountain72_guard_offs,80,80,pose,lowerGuardX-40-cx,mtn_feet(50,lowerGuardX)-64-cy);
   }
   if(lowerArchHp||lowerArchDeath||(saved.extra_flags&MTN_EXT_LOW71_ARCH)){
    int pose=lowerArchHp?(lowerArchPhase>=20&&lowerArchPhase<34?0:lowerArchPhase>=34&&lowerArchPhase<48?1:2):lowerArchDeath>31?3:4;
    if(lowerArchDir>0)pose+=5;
    by_sparse_fast(target,mountain64_archer,mountain64_archer_runs,mountain64_archer_offs,80,80,pose,2353-40-cx,884-64-cy);
   }
   if(lowerArrowAge)by_sparse_fast(target,mountain52_arrow,mountain52_arrow_runs,mountain52_arrow_offs,48,16,lowerArrowDX>0,(lowerArrowX>>8)-(lowerArrowDX>0?42:6)-cx,(lowerArrowY>>8)-8-cy);
  }
  // Independent source branch actors, no baked creature in near atlas.
  if(!mtn_exterior&&cx+240>=280&&cx<400&&cy<330&&(earlyWhipHp||earlyWhipDeath||(saved.extra_flags&MTN_EXT_EARLY_WHIP_DEAD))){
   int pose=!earlyWhipHp?3:earlyWhipPhase>=44&&earlyWhipPhase<56?2:earlyWhipPhase>=24&&earlyWhipPhase<44?1:0;
   if(!earlyWhipFlash||((earlyWhipFlash>>1)&1))by_sparse_fast(target,mountain70_whip,mountain70_whip_runs,mountain70_whip_offs,80,80,pose+(earlyWhipFace>0?4:0),earlyWhipX-40-cx,mtn_feet(48,earlyWhipX)-64-cy);
  }
  if(!mtn_exterior&&cx+240>=410&&cx<500&&cy<380&&(earlyArchHp||earlyArchDeath||(saved.extra_flags&MTN_EXT_EARLY_ARCH_DEAD))){
   int pose=!earlyArchHp?(earlyArchDeath>31?3:4):earlyArchPhase>=20&&earlyArchPhase<34?0:earlyArchPhase>=34&&earlyArchPhase<48?1:2;
   if(!earlyArchFlash||((earlyArchFlash>>1)&1))by_sparse_fast(target,mountain64_archer,mountain64_archer_runs,mountain64_archer_offs,80,80,pose+(earlyArchFace>0?5:0),450-40-cx,mtn_feet(49,450)-64-cy);
  }
  if(earlyArrowAge){int tx=earlyArrowX>>8,ty=earlyArrowY>>8;if(earlyArrowDY<0)by_sparse_fast(target,mountain64_arrow,mountain64_arrow_runs,mountain64_arrow_offs,40,40,earlyArrowDX>0,tx-(earlyArrowDX>0?39:0)-cx,ty-cy);else by_sparse_fast(target,mountain52_arrow,mountain52_arrow_runs,mountain52_arrow_offs,48,16,earlyArrowDX>0,tx-(earlyArrowDX>0?42:6)-cx,ty-8-cy);}
  // The recurring source dark glyph remains world-stationary across revisits. Its original function is unconfirmed.
  by_sparse_fast(target,mountain49_marker,mountain49_marker_runs,mountain49_marker_offs,24,24,0,208-cx,369-cy);
  if((flyhp&&flyage)||flydeath){
   int pose=flydeath?(flydeath>14?2:3):(((flyage/7)&1)+((flyage%112)>=56?4:0));
   by_sparse_fast(target,mountain_flight,mountain_flight_runs,mountain_flight_offs,96,96,pose,flyx-48-cx,flyy-48-cy);
  }
  if(birdhp||birddeath)by_sparse_fast(target,mountain_nestbird,mountain_nestbird_runs,mountain_nestbird_offs,64,64,birddeath?2:(t/15)&1,94-cx,299-cy);
  if(bird2hp||bird2death)by_sparse_fast(target,mountain_nestbird,mountain_nestbird_runs,mountain_nestbird_offs,64,64,bird2death?2:(t/15)&1,280-cx,495-cy);
  if(guardhp||guarddeath){
   int pose=guarddeath?2:(guardphase>=14&&guardphase<38?1:0);
   if(!guarddeath&&px<126)pose+=3;
   by_sparse_fast(target,mountain49_guard,mountain49_guard_runs,mountain49_guard_offs,80,80,pose,86-cx,426-cy);
  }
  if(guard2hp||guard2flash){
   int pose=guard2flash?2:(guard2phase>=14&&guard2phase<38?1:0);
   if(!guard2flash&&px<22)pose+=3;
   by_sparse_fast(target,mountain50_guard,mountain50_guard_runs,mountain50_guard_offs,80,80,pose,22-40-cx,mtn_feet(10,22)-64-cy);
  }
  if(guard3hp||guard3death){
   int pose=guard3death?2:(guard3flash?3:(guard3phase<18?0:1));
   if(px<guard3x)pose=pose==2?6:pose==3?3:pose+4;
   by_sparse_fast(target,mountain51_guard,mountain51_guard_runs,mountain51_guard_offs,80,80,pose,guard3x-40-cx,mtn_feet(12,guard3x)-64-cy);
  }
  if(archerhp||archerdeath){
   int pose=archerdeath?2:archerphase>=12&&archerphase<30?0:1;
   if(px>696)pose+=3;
   if(!archerflash||((archerflash>>1)&1))by_sparse_fast(target,mountain52_archer,mountain52_archer_runs,mountain52_archer_offs,80,80,pose,696-40-cx,891-64-cy);
  }
  if(arrowage)by_sparse_fast(target,mountain52_arrow,mountain52_arrow_runs,mountain52_arrow_offs,48,16,arrowdir>0,(arrowx>>8)-24-cx,arrowy-8-cy);
  if(macehp||macedeath){
   int pose=macedeath?(macedeath>44?3:4):maceflash>7?5:(macephase>=28&&macephase<56?2:((macephase/8)&1));
   if(maceface>0)pose+=6;
   int mx=macex+(macedeath?macedeathdir*clamp((60-macedeath)/2,0,20):0);
   int my=mtn_feet(mx<888?17:18,mx)-(macedeath>44?5:0);
   by_sparse_fast(target,mountain53_mace,mountain53_mace_runs,mountain53_mace_offs,80,80,pose,mx-40-cx,my-64-cy);
  }
  if(archer2hp||archer2death){
   int pose=archer2death?(archer2death>32?3:4):archer2phase>=12&&archer2phase<30?0:archer2phase>=30&&archer2phase<46?1:2;
   if(archer2death?archer2deathdir<0:px>1001)pose+=5;
   int ax=1001+(archer2death?archer2deathdir*clamp((48-archer2death)/2,0,20):0);
   int ay=907-(archer2death>32?6:0);
   if(archer2death||!archer2flash||((archer2flash>>1)&1))by_sparse_fast(target,mountain53_archer,mountain53_archer_runs,mountain53_archer_offs,80,80,pose,ax-40-cx,ay-64-cy);
  }
  if(arrow2age)by_sparse_fast(target,mountain52_arrow,mountain52_arrow_runs,mountain52_arrow_offs,48,16,arrow2dir>0,(arrow2x>>8)-24-cx,arrow2y-8-cy);
  if((arch3hp||arch3death)&&cx+240>=1182&&cy+160>=926){
   int pose=arch3death?(arch3death>32?2:3):(diagphase>=16&&diagphase<40?0:1);
   if(arch3death?arch3deathdir<0:arch3face>0)pose+=4;
   int ax=1217+(arch3death?arch3deathdir*clamp((48-arch3death)/2,0,16):0);
   if(arch3death||!arch3flash||((arch3flash>>1)&1))by_sparse_fast(target,mountain55_archer,mountain55_archer_runs,mountain55_archer_offs,80,80,pose,ax-40-cx,990-64-cy-(arch3death>32?4:0));
  }
  if((nest3hp||nest3death)&&cx+240>=1280&&cy+160>=750){
   if(nest3fly||nest3death){
    int pose=nest3death?(nest3death>18?2:3):(((nest3fly/7)&1)+(nest3dir>0?4:0));
    if(nest3death||!nest3flash||((nest3flash>>1)&1))by_sparse_fast(target,mountain_flight,mountain_flight_runs,mountain_flight_offs,96,96,pose,nest3x-48-cx,nest3y-48-cy);
   }else by_sparse_fast(target,mountain55_nest,mountain55_nest_runs,mountain55_nest_offs,80,80,nest3flash?2:(nest3phase/18)&1,1347-40-cx,829-64-cy);
  }
  // Farther source whip guard, separate actual bow/body cels, visible
  // but not reachable until the following cave route milestone.
  if(cx+240>=1530&&cy+160>=800)by_sparse_fast(target,mountain55_guard,mountain55_guard_runs,mountain55_guard_offs,80,80,(t/24)&1,1562-40-cx,850-64-cy);
  for(int j=0;j<4;j++){
   MtnUpperEnemy*e=&upper[j];
   if(e->hp||e->death){
    int ax=e->x+(e->death?e->deathdir*clamp((48-e->death)/2,0,16):0);
    int fy0=mtn_feet(upperplat[j],e->x)-(e->death>32?5:0);
    int right=e->death?e->deathdir<0:e->face>0;
    if(e->death||!e->flash||((e->flash>>1)&1)){
     if(j==0){int pose=e->death?(e->death>32?2:3):(e->phase>=28&&e->phase<55?1:0);if(right)pose+=4;
      by_sparse_fast(target,mountain56_green,mountain56_green_runs,mountain56_green_offs,80,80,pose,ax-40-cx,fy0-64-cy);}
     else if(j==2){int pose=e->death?(e->death>32?2:3):(e->phase>=28&&e->phase<55?1:0);if(right)pose+=4;
      by_sparse_fast(target,mountain56_mace,mountain56_mace_runs,mountain56_mace_offs,80,80,pose,ax-40-cx,fy0-64-cy);}
     else{int pose=e->death?(e->death>32?3:4):e->phase>=12&&e->phase<30?0:e->phase>=30&&e->phase<46?1:2;if(right)pose+=5;
      by_sparse_fast(target,mountain56_archer,mountain56_archer_runs,mountain56_archer_offs,80,80,pose,ax-40-cx,fy0-64-cy);}
    }
   }
   if(e->arrowage)by_sparse_fast(target,mountain52_arrow,mountain52_arrow_runs,mountain52_arrow_offs,48,16,e->arrowdir>0,(e->arrowx>>8)-24-cx,e->arrowy-8-cy);
  }
  if(mtn_exterior&&(archguardhp||archguarddeath)){
   int gx=archguardhp?archguardx:archguardx+archguarddeathdir*clamp((72-archguarddeath)*2,0,23);
   int gy=mtn_feet(30,gx);int pose=archguardhp?(archguardflash&&((archguardflash>>1)&1)?1:0):(archguarddeath>52?2:3);
   int flip=archguardhp?archguarddir>0:archguarddeathdir<0;
   by_sparse_fast(target,mountain59_guard,mountain59_guard_runs,mountain59_guard_offs,80,80,pose+(flip?4:0),gx-40-cx,gy-64-cy);
  }
  if(mtn_exterior){
   for(int j=0;j<2;j++)by_sparse_fast(target,mountain60_lift,mountain60_lift_runs,mountain60_lift_offs,64,32,j,liftX[j]-32-cx,liftY[j]-5-cy);
   by_sparse_fast(target,mountain60_wheel,mountain60_wheel_runs,mountain60_wheel_offs,24,24,(t/5)%3,1541-12-cx,645-12-cy);
   if(lowguardhp||lowguarddeath){
    int gx=lowguardx+(lowguardhp?0:lowguarddeathdir*clamp((62-lowguarddeath)*2,0,18)),gy=mtn_feet(35,gx);
    int pose=lowguardhp?(lowguardflash&&((lowguardflash>>1)&1)?2:lowguarddir<0?1:0):(lowguarddeath>48?4:3);
    int flip=lowguardhp?(pose==2&&lowguarddir<0):(lowguarddeathdir<0);
    by_sparse_fast(target,mountain60_guard,mountain60_guard_runs,mountain60_guard_offs,80,80,pose+(flip?5:0),gx-40-cx,gy-64-cy);
   }
  }
  if(mtn_exterior&&(arch6hp||arch6death)&&cx+240>=1940){
   int pose=arch6death?(arch6death>31?3:4):arch6phase>=12&&arch6phase<44?0:arch6phase>=44&&arch6phase<60?1:2;
   int ax=1980+(arch6death?arch6deathdir*clamp((48-arch6death)/2,0,18):0);
   int ay=mtn_feet(39,1980)-(arch6death>31?5:0);
   if(arch6death?arch6deathdir<0:arch6dir>0)pose+=5;
   by_sparse_fast(target,mountain63_archer,mountain63_archer_runs,mountain63_archer_offs,80,80,pose,ax-40-cx,ay-64-cy);
  }
  if(mtn_exterior&&arrow6age)by_sparse_fast(target,mountain52_arrow,mountain52_arrow_runs,mountain52_arrow_offs,48,16,arrow6dir>0,(arrow6x>>8)-24-cx,arrow6y-8-cy);
  if(mtn_exterior&&cx+240>=2063)by_sparse_fast(target,mountain64_board,mountain64_board_runs,mountain64_board_offs,64,24,0,2063-cx,board64y-4-cy);
  if(mtn_exterior&&cx+240>=cablex-32&&cx<cablex+32)by_sparse_fast(target,mountain66_board,mountain66_board_runs,mountain66_board_offs,64,64,0,cablex-32-cx,cabley-44-cy);
  // Source upper flying creature; actual spin is independent of wing
  // cels. The next cable board remains a visible source preview.
  if(mtn_exterior&&(fly6hp||fly6death)&&(fly6phase||platform==45)&&cx+240>=fly6x-48&&cx<fly6x+48){
   if(fly6death||!fly6flash||((fly6flash>>1)&1)){
    if(fly6hp&&fly6spin)by_sparse_fast(target,mountain68_spin,mountain68_spin_runs,mountain68_spin_offs,96,96,fly6face<0,fly6x-48-cx,fly6y-48-cy);
    else{int pose=fly6death?(fly6death>18?2:3):(((fly6phase/7)&1)+(fly6face>0?4:0));by_sparse_fast(target,mountain_flight,mountain_flight_runs,mountain_flight_offs,96,96,pose,fly6x-48-cx,fly6y-48-cy);}
   }
  }
  if(mtn_exterior)for(int j=0;j<3;j++)if(cx+240>=finalX[j]-32&&cx<finalX[j]+32)by_sparse_fast(target,mountain66_board,mountain66_board_runs,mountain66_board_offs,64,64,0,finalX[j]-32-cx,finalY[j]-44-cy);
  // Source nest and the independent same-species optional flight.
  if(mtn_exterior&&cx+240>=2423){
   if(nest5fly||!nest5hp)by_sparse_fast(target,mountain67_empty_nest,mountain67_empty_nest_runs,mountain67_empty_nest_offs,80,80,0,2463-40-cx,718-64-cy);
   else by_sparse_fast(target,mountain66_nest_preview,mountain66_nest_preview_runs,mountain66_nest_preview_offs,80,80,(t/20)&1,2463-40-cx,718-64-cy);
   if(((nest5hp&&nest5fly&&nest5lower<4)||nest5death)&&cx+240>=nest5x-48&&cx<nest5x+48&&cy+160>=nest5y-48&&cy<nest5y+48){int pose=nest5death?(nest5death>18?2:3):(((nest5fly/7)&1)+(nest5dir>0?4:0));if(nest5death||!nest5flash||((nest5flash>>1)&1))by_sparse_fast(target,mountain_flight,mountain_flight_runs,mountain_flight_offs,96,96,pose,nest5x-48-cx,nest5y-48-cy);}
  }
  if(mtn_exterior&&(arch7hp||arch7death)&&cx+240>=2110){
   int pose=arch7death?(arch7death>31?3:4):arch7phase>=12&&arch7phase<30?0:arch7phase>=30&&arch7phase<46?1:2;
   int ax=2150+(arch7death?arch7deathdir*clamp((48-arch7death)/2,0,18):0);
   int ay=mtn_feet(41,2150)-(arch7death>31?5:0);
   if(arch7death?arch7deathdir<0:arch7dir>0)pose+=5;
   by_sparse_fast(target,mountain64_archer,mountain64_archer_runs,mountain64_archer_offs,80,80,pose,ax-40-cx,ay-64-cy);
  }
  if(mtn_exterior&&arrow7age){
   int tx=arrow7x>>8,ty=arrow7y>>8;
   if(arrow7steep)by_sparse_fast(target,mountain64_arrow,mountain64_arrow_runs,mountain64_arrow_offs,40,40,arrow7dx>0,tx-(arrow7dx>0?39:0)-cx,ty-cy);
   else by_sparse_fast(target,mountain52_arrow,mountain52_arrow_runs,mountain52_arrow_offs,48,16,arrow7dx>0,tx-(arrow7dx>0?42:6)-cx,ty-8-cy);
  }
  if(mtn_exterior&&(cableguardhp||cableguarddeath)&&cx+240>=2095){
   int pose=cableguardhp?(cableguardflash&&((cableguardflash>>1)&1)?1:0):(cableguarddeath>42?2:3);
   int ax=2135+(cableguardhp?0:cableguarddeathdir*clamp((60-cableguarddeath)/2,0,20));
   int ay=mtn_feet(42,2135)-(cableguarddeath>42?5:0);
   if(cableguardhp?cableguarddir>0:cableguarddeathdir<0)pose+=4;
   by_sparse_fast(target,mountain65_guard,mountain65_guard_runs,mountain65_guard_offs,80,80,pose,ax-40-cx,ay-64-cy);
  }
  if(mtn_exterior)by_sparse_fast(target,mountain58_board,mountain58_board_runs,mountain58_board_offs,64,64,0,boardx-32-cx,boardy-39-cy);
  if((saved.flags&MTN_STATUE))by_sparse_fast(target,mountain57_statue,mountain57_statue_runs,mountain57_statue_offs,80,80,0,MTN_STATUE_X-40-cx,mtn_feet(28,MTN_STATUE_X)-64-cy);
  else by_sparse_fast(target,mountain57_sparkle,mountain57_sparkle_runs,mountain57_sparkle_offs,32,32,(t/7)&1,MTN_STATUE_X-16-cx,345-16-cy);
  if(nest4hp||nest4death){
   if(nest4fly||nest4death){int pose=nest4death?(nest4death>18?2:3):(((nest4fly/7)&1)+(nest4dir>0?4:0));
    if(nest4death||!nest4flash||((nest4flash>>1)&1))by_sparse_fast(target,mountain_flight,mountain_flight_runs,mountain_flight_offs,96,96,pose,nest4x-48-cx,nest4y-48-cy);
   }else by_sparse_fast(target,mountain55_nest,mountain55_nest_runs,mountain55_nest_offs,80,80,nest4flash?2:(nest4phase/18)&1,1493-40-cx,351-64-cy);
  }
  if(diagage)by_sparse_fast(target,mountain54_arrow,mountain54_arrow_runs,mountain54_arrow_offs,40,40,0,(diagx>>8)-5-cx,(diagy>>8)-5-cy);
  if(deathseq){
   deathpose=deathseq<8?0:deathseq<16?1:deathseq<20?2:deathseq<28?3:deathseq<36?4:deathseq<44?5:deathseq<52?6:deathseq<58?7:deathseq<64?8:9;
   // The supplied footage intermittently blinks only during the collapse.
   if(!fallseq&&!(deathseq>=32&&deathseq<64&&!((deathseq/4)&1)))
    by_sparse_fast(target,mountain54_death,mountain54_death_runs,mountain54_death_offs,80,80,deathpose+(deathface<0?10:0),px-40-cx,py-64-cy);
   if(deathseq>=64&&deathseq<202)
    by_sparse_fast(target,mountain54_life,mountain54_life_runs,mountain54_life_offs,40,40,0,3,13);
  }
  if(starage&&((starage>>1)&1))by_sparse_fast(target,mountain53_stars,mountain53_stars_runs,mountain53_stars_offs,48,48,0,starx-24-cx,stary-24-cy);
  unsigned skullcount=((saved.flags&MTN_SKULL)!=0)+((saved.flags&MTN_SKULL2)!=0)+((saved.flags&MTN_SKULL3)!=0)+((saved.extra_flags&MTN_EXT_SKULL4)!=0);
  if(skullcount==1&&!deathseq)by_sparse_fast(target,mountain49_skullhud,mountain49_skullhud_runs,mountain49_skullhud_offs,64,48,0,190,0);
  obj_begin();for(int i=0;i<116;i++)obj_hide(i);
  if(skullcount==2&&!deathseq)obj_show(11,&ropehud2_obj,196,14,0,0,0,0);
  if(skullcount==3&&!deathseq)obj_show(11,&bayou_hudskull3_obj,196,14,0,0,0,0);
  if(skullcount==4&&!deathseq)obj_show(11,&bayou_hudskull4_obj,196,14,0,0,0,0);
  if(clear_age){if(clear_age<8)obj_quad(0,70,split_victorystart,px,py,0,cx,cy);else{obj_show(0,&by_victory45_obj,px,py,0,0,cx,cy);obj_clear_parts(70);}}
  else if(deathseq){if(deathseq>=64&&deathseq<202)obj_show(1,lives?by_digit[lives]:&mtn_zero_obj,49,46,0,0,0,0);}
  else if(hit){const ObjPose*const*pose=hit>=15?(((hit>>1)&1)?split_flash_hurta:split_hurta):split_hurtb;obj_quad(0,70,pose,px,py,face<0,cx,cy);}
  else if(invuln&&((invuln>>2)&1))obj_hide(0);
  else if(grab55){const ObjPose*p=pull55>=8?&pullb_obj:pull55?&pulla_obj:&hang_obj;obj_show(0,p,px,py,face<0,0,cx,cy);}
  else if(climb){const ObjPose*p=(iabs(py)/5)&1?&climba_obj:&climbb_obj;obj_show(0,p,px,py,0,0,cx,cy);}
  else if(attack>17)obj_quad(0,70,split_swordwind,px,py,face<0,cx,cy);
  else if(attack)obj_quad(0,70,split_attack,px,py,face<0,cx,cy);
  else if(!ground)obj_quad(0,70,vy<0?split_jump:split_jumpb,px,py,face<0,cx,cy);
  else {const ObjPose*p=dir?((t/6)&1?&walka_obj:&walkb_obj):&idle_obj;obj_show(0,p,px,py,face<0,0,cx,cy);}
  if(!(saved.gems&1))obj_show(4,&gem_obj,67,328,0,0,cx,cy);
  if(!(saved.gems&2))obj_show(5,&gem_obj,41,478,0,0,cx,cy);
  if(!(saved.gems&4))obj_show(6,&gem_obj,86,548,0,0,cx,cy);
  if(!(saved.gems&8))obj_show(10,&gem_obj,325,736,0,0,cx,cy);
  if(!(saved.gems&16))obj_show(13,&gem_obj,580,836,0,0,cx,cy);
  if(!(saved.gems&32))obj_show(14,&gem_obj,633,840,0,0,cx,cy);
  if(!(saved.flags&MTN_HEART))obj_show(15,&heartitem_obj,488,704+((t/8)&1),0,0,cx,cy);
  if(!(saved.gems&64))obj_show(17,&gem_obj,1229,708,0,0,cx,cy);
  if(!(saved.gems&128))obj_show(18,&gem_obj,1234,758,0,0,cx,cy);
  if(!(saved.gems&256))obj_show(19,&gem_obj,1230,580,0,0,cx,cy);
  if(!(saved.flags&MTN_BLUE2))obj_show(20,bayou_blue_poses[(t/6)&3],1460,537,0,0,cx,cy);
  if(!(saved.flags&MTN_HEART2))obj_show(22,&heartitem_obj,1694,316+((t/8)&1),0,0,cx,cy);
  if(!(saved.gems&512))obj_show(23,&gem_obj,1751,389+((t/8)&1),0,0,cx,cy);
  if(!(saved.gems&1024))obj_show(24,&gem_obj,1824,414+((t/8)&1),0,0,cx,cy);
  if(!(saved.gems&2048))obj_show(25,&gem_obj,1837,465+((t/8)&1),0,0,cx,cy);
  if(!(saved.gems&4096))obj_show(26,&gem_obj,1725,494+((t/8)&1),0,0,cx,cy);
  if(mtn_exterior){
   if(!(saved.gems&8192))obj_show(27,&gem_obj,1792,760+((t/8)&1),0,0,cx,cy);
   if(!(saved.gems&16384))obj_show(28,&gem_obj,1852,800+((t/8)&1),0,0,cx,cy);
   if(!(saved.gems&32768))obj_show(30,&gem_obj,1897,856+((t/8)&1),0,0,cx,cy);
   if(!(saved.gems&65536))obj_show(31,&gem_obj,2068,834+((t/8)&1),0,0,cx,cy);
   if(!(saved.gems&131072u))obj_show(32,&gem_obj,2279,717+((t/8)&1),0,0,cx,cy);
   if(!(saved.flags&MTN_BLUE3))obj_show(33,bayou_blue_poses[(t/6)&3],2330,695,0,0,cx,cy);
   if(!(saved.gems&262144u))obj_show(34,&gem_obj,2432,718+((t/8)&1),0,0,cx,cy);
   if(!(saved.gems&524288u))obj_show(35,&gem_obj,2487,718+((t/8)&1),0,0,cx,cy);
   if(!(saved.extra_flags&MTN_EXT_LOW71_HEART)&&cy+160>910)obj_show(42,&heartitem_obj,2400,925+((t/8)&1),0,0,cx,cy);
   if(!(saved.extra_flags&MTN_EXT_SKULL4))obj_show(36,(t/10)&1?&skulla_obj:&skullb_obj,2458,mtn_feet(44,2458),0,0,cx,cy);
   else if(skull4age)obj_show(36,skull4age>15?&skulldissolvea_obj:&skulldissolveb_obj,2458,mtn_feet(44,2458),0,0,cx,cy);
   if(!(saved.gems&1048576u)&&cx+240>=2864)obj_show(37,&gem_obj,2880,596+((t/8)&1),0,0,cx,cy);
   if(!(saved.gems&2097152u)&&cx+240>=2996)obj_show(38,&gem_obj,3012,602+((t/8)&1),0,0,cx,cy);
   if(!(saved.gems&4194304u)&&cx+240>=3237)obj_show(39,&gem_obj,3253,588+((t/8)&1),0,0,cx,cy);
   if(!(saved.flags&MTN_SKULL3))obj_show(29,(t/10)&1?&skulla_obj:&skullb_obj,1725,mtn_feet(36,1725),0,0,cx,cy);
   else if(skull3age)obj_show(29,skull3age>15?&skulldissolvea_obj:&skulldissolveb_obj,1725,mtn_feet(36,1725),0,0,cx,cy);
  }
  if(!mtn_exterior&&cy<260){if(!(saved.gems&8388608u))obj_show(40,&gem_obj,321,176+((t/8)&1),0,0,cx,cy);if(!(saved.gems&16777216u))obj_show(41,&gem_obj,347,176+((t/8)&1),0,0,cx,cy);}
  unsigned ng=mtn_gem_count(saved.gems);
  if(ng&&!deathseq){obj_show(2,&hudgem_obj,95,14,0,0,0,0);obj_show(3,by_digit[ng],121,27,0,0,0,0);}
  if(!(saved.flags&MTN_SKULL))obj_show(7,(t/10)&1?&skulla_obj:&skullb_obj,22,500,0,0,cx,cy);
  else if(skullage)obj_show(7,skullage>15?&skulldissolvea_obj:&skulldissolveb_obj,22,500,0,0,cx,cy);
  if(!(saved.flags&MTN_SKULL2))obj_show(12,(t/10)&1?&skulla_obj:&skullb_obj,98,mtn_feet(12,98),0,0,cx,cy);
  else if(skull2age)obj_show(12,skull2age>15?&skulldissolvea_obj:&skulldissolveb_obj,98,mtn_feet(12,98),0,0,cx,cy);
  if(!(saved.flags&MTN_BLUE))obj_show(8,bayou_blue_poses[(t/6)&3],13,699,0,0,cx,cy);
  if(blueage||blue2age||blue3age)obj_show(9,&bayou_energy_obj,2,130,0,0,0,0);
  if((health<5||hit||heartage)&&deathseq<110)obj_show(deathseq>=64?16:1,bayou_heart_poses[clamp(health,0,5)],212,137,0,0,0,0);
  // The source companion flies upward from the starting perch. It remains
  // a separate animated actor; later route commands require source audit.
  if(owl53age){
   int ox=owl53x,oy=owl53y;
   if(owl53pose==0){obj_show(47,&owluptop_obj,ox,oy,0,0,cx,cy);obj_show(62,&owlupbottom_obj,ox,oy,0,0,cx,cy);}
   else if(owl53pose==1)obj_show(47,&owlfold_obj,ox,oy,0,0,cx,cy);
   else{obj_show(47,&owldowntop_obj,ox,oy,0,0,cx,cy);obj_show(62,&owldownbottom_obj,ox,oy,0,0,cx,cy);}
  }
  else if(t<90&&platform==0){int ox=60+(int)(t/2),oy=52-(int)t;int phase=(t/6)%3;
   if(phase==0){obj_show(47,&owluptop_obj,ox,oy,0,0,cx,cy);obj_show(62,&owlupbottom_obj,ox,oy,0,0,cx,cy);}
   else if(phase==1)obj_show(47,&owlfold_obj,ox,oy,0,0,cx,cy);
   else{obj_show(47,&owldowntop_obj,ox,oy,0,0,cx,cy);obj_show(62,&owldownbottom_obj,ox,oy,0,0,cx,cy);}
  }

  int fog_palette_now=mtn_fog_camera(cx,cy,mtn_exterior);
  if(fog_palette_now!=fog_palette_active){bg_palette_pending=fog_palette_now?mountain73_fog_palette:mountain_palette;fog_palette_active=fog_palette_now;}
  front^=1;obj_end(climb,front,statue_flash?checkpoint_brightness(statue_flash):0,0,0);
  // Source cloud wash grows on the low board and clears on ascent.
  // Native BG2-only brightness preserves readable sprites/HUD. The
  // observed fog opacity is fitted from F6690–6830 and F7040–7160.
  int lowerFog=0;
  if(mtn_exterior&&platform>=50&&py>900&&!deathseq&&!statue_flash){
   lowerFog=px>=2570?clamp((py-900)*15/78,0,15):clamp((py-905)*7/70,0,7);
   if(lowerFog){BLDCNT=0x0084;BLDY=lowerFog;}
  }
  if(death){BLDCNT=0x00FF;BLDY=clamp(death/2,0,16);}
  game_audio_flush(&audio);game_audio_debug(&audio);
  debug->magic=0x53494132;debug->screen=22;debug->x=px;debug->y=py;debug->grounded=ground;debug->gem=ng;debug->mode=grab55?5:climb?4:ground?(dir?1:0):2;debug->face=face;debug->attack=attack;debug->tick=t;
  volatile u32*q=(volatile u32*)0x02000480;
  q[0]=MTN_MAGIC;q[1]=platform;q[2]=saved.platform;q[3]=saved.gems;q[4]=falls;q[5]=saved.seq;q[6]=ground?(boardrider?boardy:liftRide?liftY[liftRide-1]:board64ride?board64y:cableride?cabley:finalRide?finalY[finalRide-1]:lowerRide?lowerY[lowerRide-1]:mtn_feet(platform,px)):999;q[7]=cx;q[8]=cy;q[9]=health;q[10]=lives;q[11]=climb;q[12]=catches;q[13]=top;q[14]=birdhp;q[15]=birdhits;q[16]=saved.flags;q[17]=birddeath;q[18]=flyhp;q[19]=flyage;q[20]=flyx;q[21]=flyy;q[22]=flyhits;q[23]=flywounds;q[24]=flydeath;q[25]=guardhp;q[26]=guardhits;q[27]=guardwounds;q[28]=guarddeath;q[29]=skullhits;q[30]=skullage;q[31]=bird2hp;q[32]=ng;q[33]=releases;q[34]=guard2hp;q[35]=guard2hits;q[36]=guard2wounds;q[37]=blueage;q[38]=guard3hp;q[39]=guard3x;q[40]=guard3hits;q[41]=guard3wounds;q[42]=guard3death;q[43]=skull2hits;q[44]=skullcount;q[45]=skull2age;q[46]=gem4air;q[47]=heartheal;q[48]=heartage;q[49]=gem5air;q[50]=gem6air;q[51]=archerhp;q[52]=archerhits;q[53]=archerdeath;q[54]=arrowage;q[55]=arrowx>>8;q[56]=arrowy;q[57]=arrowshots;q[58]=arrowhits;q[59]=macehp;q[60]=macex;q[61]=macehits;q[62]=macewounds;q[63]=macedeath;q[64]=macephase;q[65]=archer2hp;q[66]=archer2hits;q[67]=archer2death;q[68]=arrow2age;q[69]=arrow2x>>8;q[70]=arrow2y;q[71]=arrow2shots;q[72]=arrow2hits;q[73]=seams;q[74]=hitcause;q[75]=starage;q[76]=archer2phase;q[77]=archer2bodyhits;q[78]=owl53age;q[79]=owl53pose;q[80]=arrow2tip;q[81]=((cx&2)!=0);q[82]=diagphase;q[83]=diagage;q[84]=diagx>>8;q[85]=diagy>>8;q[86]=diagshots;q[87]=diaghits;q[88]=diagmisses;q[89]=deathseq;q[90]=deathpose;q[91]=diagprevx>>8;q[92]=diagprevy>>8;q[93]=arch3hp;q[94]=arch3hits;q[95]=arch3wounds;q[96]=arch3death;q[97]=nest3hp;q[98]=nest3hits;q[99]=nest3wounds;q[100]=nest3fly;q[101]=nest3death;q[102]=nest3x;q[103]=nest3y;q[104]=grab55;q[105]=pull55;q[106]=grabcount;q[107]=pullcount;q[108]=gem7air;q[109]=gem8air;q[110]=ladder55tops;q[111]=grabtarget;q[112]=grab56count;q[113]=pull56count;q[114]=ladder56catches;q[115]=ladder56tops;q[116]=ladder56drops;q[117]=ladder57tops;q[118]=gem9air;q[119]=blue2gets;q[120]=blue2age;q[161]=ladder8catches;q[162]=ladder8tops;q[163]=ladder8drops;q[164]=statue_uses;q[165]=statue_flash;q[166]=saved.checkpoint_gems;q[167]=saved.checkpoint_flags;q[168]=nest4hp;q[169]=nest4hits;q[170]=nest4wounds;q[171]=nest4fly;q[172]=nest4death;q[173]=nest4x;q[174]=nest4y;q[175]=mtn_exterior;q[176]=fallseq;q[177]=boardx;q[178]=boardy;q[179]=boarddir;q[180]=boardrider;q[181]=boardland;q[182]=boardturns;q[183]=boardcarry;q[184]=boardheart;q[185]=boardgem1;q[186]=boardgem2;q[187]=archguardhp;q[188]=archguardhits;q[189]=archguardwounds;q[190]=archguarddeath;q[191]=archguardx;q[192]=spike59hits;q[193]=lowergem1;q[194]=lowergem2;q[195]=archguardflash;q[196]=liftY[0];q[197]=liftY[1];q[198]=liftRide;q[199]=liftLand[0];q[200]=liftLand[1];q[201]=liftCarry[0];q[202]=liftCarry[1];q[203]=liftTurns[0];q[204]=liftTurns[1];q[205]=spike60hits;q[206]=wheel60hits;q[207]=lowguardhp;q[208]=lowguardx;q[209]=lowguardhits;q[210]=lowguardwounds;q[211]=lowguarddeath;q[212]=lowguardflash;q[213]=liftAge;q[214]=wall60blocks;q[215]=skull3hits;q[216]=skull3age;q[217]=gem14gets;q[218]=gem15gets;q[219]=gem16gets;q[220]=arch6hp;q[221]=arch6hits;q[222]=arch6death;q[223]=arch6wounds;q[224]=arrow6age;q[225]=arrow6shots;q[226]=arrow6hits;q[227]=board64y;q[228]=board64dir;q[229]=board64ride;q[230]=board64land;q[231]=board64carry;q[232]=board64turns;q[233]=gem17gets;q[234]=arch7hp;q[235]=arch7hits;q[236]=arch7death;q[237]=arch7wounds;q[238]=arrow7age;q[239]=arrow7shots;q[240]=arrow7hits;q[241]=arrow7steep;q[242]=arrow7x>>8;q[243]=arrow7y>>8;q[244]=lethal7;q[245]=arch7phase;q[246]=arrow7dx;q[247]=arrow7dy;q[248]=cableguardhp;q[249]=cableguardhits;q[250]=cableguarddeath;q[251]=cableguardwounds;q[252]=spike65hits;q[253]=cablex;q[254]=cabley;q[255]=cabledir;q[256]=cableride;q[257]=cableland;q[258]=cablecarry;q[259]=cableturns;q[260]=cablepause;q[261]=gem18gets;q[262]=blue3gets;q[263]=blue3age;q[264]=saved.extra_flags;q[265]=saved.checkpoint_extra_flags;q[266]=bank;q[267]=saved.magic;q[268]=gem19gets;q[269]=gem20gets;q[270]=skull4hits;q[271]=skull4age;q[272]=cavegrabs;q[273]=cavepulls;q[274]=nest5hp;q[275]=nest5hits;q[276]=nest5wounds;q[277]=nest5fly;q[278]=nest5death;q[279]=nest5x;q[280]=nest5y;q[281]=saved.elapsed_ticks;q[282]=ladder9catches;q[283]=ladder9tops;q[284]=ladder9downs;q[285]=ladder10catches;q[286]=ladder10tops;q[287]=ladder10bottom;q[288]=fly6hp;q[289]=fly6hits;q[290]=fly6wounds;q[291]=fly6phase;q[292]=fly6spin;q[293]=fly6death;q[294]=fly6x;q[295]=fly6y; q[296]=finalRide;for(int j=0;j<3;j++){q[297+j]=finalX[j];q[300+j]=finalY[j];q[303+j]=finalLand[j];q[306+j]=finalCarry[j];q[309+j]=finalTurns[j];q[312+j]=finalGem[j];}q[324]=clear_age;q[325]=earlyWhipHp;q[326]=earlyWhipHits;q[327]=earlyWhipWounds;q[328]=earlyWhipArcHits;q[329]=earlyWhipX;q[330]=earlyWhipPhase;q[331]=earlyArchHp;q[332]=earlyArchHits;q[333]=earlyArchWounds;q[334]=earlyArrowAge;q[335]=earlyArrowShots;q[336]=earlyArrowHits;q[337]=earlyArrowX>>8;q[338]=earlyArrowY>>8;q[339]=earlyGem[0];q[340]=earlyGem[1];q[341]=earlyGrabs;q[342]=earlyPulls;
  q[345]=lowerRide;q[346]=lowerY[0];q[347]=lowerY[1];q[348]=lowerLand[0];q[349]=lowerLand[1];q[350]=lowerCarry[0];q[351]=lowerCarry[1];q[352]=lowerTurns[0];q[353]=lowerTurns[1];q[354]=lowerDrop;q[355]=lowerGrab;q[356]=lowerPull;q[357]=lowerHeart;q[358]=lowerGuardHp;q[359]=lowerGuardHits;q[360]=lowerGuardWounds;q[361]=lowerGuardX;q[362]=lowerArchHp;q[363]=lowerArchHits;q[364]=lowerArchWounds;q[365]=lowerArrowAge;q[366]=lowerArrowShots;q[367]=lowerArrowHits;q[368]=lowerArrowX>>8;q[369]=lowerArrowY>>8;q[370]=lowerFog;q[371]=nest5lower;q[372]=nest5dive;q[373]=nest5retreat;q[374]=lowerGuardWalk;q[375]=lowerGuardDeath;
  for(int j=0;j<4;j++){MtnUpperEnemy*e=&upper[j];int q0=121+j*10;q[q0]=e->hp;q[q0+1]=e->x;q[q0+2]=e->hits;q[q0+3]=e->wounds;q[q0+4]=e->death;q[q0+5]=e->phase;q[q0+6]=e->arrowage;q[q0+7]=e->tip;q[q0+8]=e->arrowshots;q[q0+9]=e->arrowhits;}
 }
}
