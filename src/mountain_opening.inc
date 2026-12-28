/* Mountain Tops source opening. Source-registered cliff and separate far
 * mountain; all movement is native gameplay. Unseen mechanics are fitted. */
extern const u16 mountain_palette[],mountain_dialogues[];
extern const u8 mountain_near[],mountain_far[],mountain_nestbird[],mountain_nestbird_runs[];
extern const u16 mountain_near_runs[],mountain_near_offs[],mountain_nestbird_offs[],mountain_flight_offs[];
extern const u8 mountain_flight[],mountain_flight_runs[];
extern const u8 mountain49_near[],mountain49_far[],mountain49_guard[],mountain49_guard_runs[],mountain49_skullhud[],mountain49_skullhud_runs[];
extern const u16 mountain49_near_runs[],mountain49_near_offs[],mountain49_guard_offs[],mountain49_skullhud_offs[],mountain49_marker_offs[];
extern const u8 mountain49_marker[],mountain49_marker_runs[];
#define MTN_NEAR_W 1024
#define MTN_NEAR_H 1120
#define MTN_FAR_W 896
#define MTN_FAR_H 384
#define MTN_MAX_X 728
#define MTN_CAM_X 644
#define MTN_CAM_Y 920
#define MTN_VOID_Y 985
#define MTN_PLATFORMS 18
_Static_assert(MTN_CAM_X+24+240<=MTN_NEAR_W,"near horizontal extent");
_Static_assert(MTN_CAM_Y+160<=MTN_NEAR_H,"near row-offset sentinel");
_Static_assert(MTN_CAM_X*2/3+24+240<=MTN_FAR_W,"far horizontal extent");
_Static_assert(MTN_CAM_Y/5+160<=MTN_FAR_H,"far vertical extent");
typedef struct {u32 magic,parent,bayou,seq,platform,gems,hp,lives,flags,crc;} MountainSave;
#define MTN_MAGIC 0x4D544E31u
#define MTN_SRAM ((volatile u8*)0x0E000A00)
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
extern const u8 mountain52_near[],mountain52_far[],mountain52_archer[],mountain52_archer_runs[],mountain52_arrow[],mountain52_arrow_runs[];
extern const u16 mountain52_near_runs[],mountain52_near_offs[],mountain52_archer_offs[],mountain52_arrow_offs[];
extern const u8 mountain51_near[],mountain51_far[],mountain51_guard[],mountain51_guard_runs[];
extern const u16 mountain51_near_runs[],mountain51_near_offs[],mountain51_guard_offs[];
extern const u8 mountain50_near[],mountain50_guard[],mountain50_guard_runs[];
extern const u16 mountain50_near_runs[],mountain50_near_offs[],mountain50_guard_offs[];
static int mtn_load(int slot,u32 parent,u32 bayou,MountainSave*r){
 int best=-1;
 for(int bank=0;bank<2;bank++){
  MountainSave a;u8*d=(u8*)&a;volatile u8*p=MTN_SRAM+slot*96+bank*48;
  for(unsigned i=0;i<sizeof(a);i++)d[i]=p[i];
  if(a.magic!=MTN_MAGIC||a.parent!=parent||a.bayou!=bayou||a.platform>=MTN_PLATFORMS||a.gems>63||a.hp>5||a.lives>3||a.flags>4095||a.crc!=bayou_hash(&a,sizeof(a)-4))continue;
  if(best<0||(int)(a.seq-r->seq)>0){*r=a;best=bank;}
 }
 if(best<0)*r=(MountainSave){MTN_MAGIC,parent,bayou,0,0,0,5,3,0,0};
 return best;
}
static void mtn_save(int slot,MountainSave*r,int*bank){
 int dst=*bank<0?0:*bank^1;r->seq++;r->crc=bayou_hash(r,sizeof(*r)-4);
 volatile u8*p=MTN_SRAM+slot*96+dst*48;const u8*q=(const u8*)r;
 for(unsigned i=0;i<4;i++)p[i]=0;
 for(unsigned i=4;i<sizeof(*r);i++)p[i]=q[i];
 for(unsigned i=0;i<4;i++)p[i]=q[i];
 *bank=dst;
}
static const int mtn_lo[MTN_PLATFORMS]={4,48,1,1,205,100,3,3,70,158,3,265,76,356,451,587,659,717},mtn_hi[MTN_PLATFORMS]={112,129,94,189,296,151,46,235,123,211,235,312,418,429,551,625,716,728};
static const int mtn_home[MTN_PLATFORMS]={31,77,70,26,238,126,24,90,104,181,64,285,242,392,480,606,681,722};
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
 if(p==17)return 891+(x-717)/4;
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
static const int mtn_ladder_platform[4]={1,2,7,13};
static const int mtn_ladderx[4]={76,20,105,392},mtn_laddertop[4]={159,252,579,770},mtn_ladderend[4]={252,308,638,852};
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
__attribute__((section(".iwram"),noinline,long_call))
static void mtn_draw(int cx,int cy,int front){
 volatile u16*dst=(volatile u16*)(front?0x06000000:0x0600A000);
 int sx=cx+24,fx=((cx*2)/3+24)&~1,fy=cy/5;
 for(int y=0;y<160;y++){
  volatile u16*row=dst+y*120;int oldfar=(cy<550||(cx<=112&&cy<700))&&fx+240<=512&&fy+160<=320;const u8*far=oldfar?mountain49_far+(fy+y)*512+fx:(cx<=260?mountain51_far+(fy+y)*640+fx:mountain52_far+(fy+y)*MTN_FAR_W+fx);
  if(fx&2)by_dma16(far,row,120);else by_dma32(far,(volatile u32*)row,60);
  int wy=cy+y;const u8*n=mountain52_near+wy*MTN_NEAR_W;
  for(unsigned k=mountain52_near_offs[wy];k<mountain52_near_offs[wy+1];k++){
   int l=clamp(mountain52_near_runs[k*2],sx,sx+240),r=clamp(mountain52_near_runs[k*2+1],sx,sx+240);
   by_vertical_span(row,n,sx,l,r);
  }
 }
}
static void mountain_run(int slot,u32 parent,u32 bayou,int enabled){
 MountainSave saved;int bank=mtn_load(slot,parent,bayou,&saved);
 if(bank<0&&!mtn_select(enabled))return;
 debug->screen=11;wait_vblank();for(int i=0;i<128;i++)OAM[i*4]=0x0200;
 REG_DISPCNT=0x0403;copy_words(bayou_loading,VRAM,19200);for(int i=0;i<171;i++)wait_vblank();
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
 int cx=clamp(((x>>8)-85)&~3,0,MTN_CAM_X),cy=clamp((y>>8)-100,0,MTN_CAM_Y),health=saved.hp,lives=saved.lives,birdhp=(saved.flags&MTN_BIRD_DEAD)?0:2,birddeath=0,hit=0,invuln=0,death=0,falls=0,knock=0;
 int guard2hp=(saved.flags&MTN_GUARD2_DEAD)?0:2,guard2phase=0,guard2flash=0,guard2hits=0,guard2wounds=0,blueage=0;
 int guard3hp=(saved.flags&MTN_GUARD3_DEAD)?0:2,guard3x=164,guard3phase=0,guard3flash=0,guard3death=0,guard3hits=0,guard3wounds=0,skull2age=0,skull2hits=0,gem4air=0;
 int heartheal=0,heartage=0,gem5air=0,gem6air=0,archerhp=(saved.flags&MTN_ARCHER_DEAD)?0:2,archerphase=0,archerflash=0,archerdeath=0,archerhits=0,arrowage=0,arrowx=0,arrowy=0,arrowdir=0,arrowshots=0,arrowhits=0;
 unsigned t=0,catches=0,top=0,birdhits=0,releases=0;GameAudio audio={0};audio.level=3;
 wait_vblank();REG_DISPCNT=0x1484;reset_objs();copy_words(mountain_palette,(volatile u16*)0x05000000,128);
 held=(~REG_KEYINPUT)&1023;
 for(;;){
  unsigned k=(~REG_KEYINPUT)&1023,press=k&~held;held=k;t++;
  if(press&KSTART){saved.hp=health;saved.lives=lives;mtn_save(slot,&saved,&bank);game_audio_stop(&audio);return;}
  if(!lives){
   game_audio_stop(&audio);if(!bayou_gameover_select(saved.gems,0))return;
   lives=3;health=5;saved.lives=lives;saved.hp=health;mtn_save(slot,&saved,&bank);held=(~REG_KEYINPUT)&1023;
   wait_vblank();reset_objs();copy_words(mountain_palette,(volatile u16*)0x05000000,128);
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
  if(heartage>0)heartage--;
  if(archerflash>0)archerflash--;
  if(archerdeath>0)archerdeath--;
  // Source archer draws, looses an independent arrow, then recovers.
  // Timing and HP are fitted from the supplied video.
  if(archerhp&&(x>>8)>=540&&(y>>8)>780){
   archerphase=(archerphase+1)%96;
   if(archerphase==30&&!arrowage){
    arrowdir=(x>>8)<696?-1:1;arrowx=(696+arrowdir*22)*256;
    arrowy=860;arrowage=70;arrowshots++;
   }
  }else if(!archerhp||(x>>8)<520)archerphase=0;
  if(arrowage){arrowage--;arrowx+=arrowdir*3*256;if((arrowx>>8)<450||(arrowx>>8)>MTN_MAX_X+16)arrowage=0;}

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
  if(death){k=0;press=0;}
  int dir=((k&KRIGHT)!=0)-((k&KLEFT)!=0),px=x>>8,py=y>>8,prev=py;
  if(dir)face=dir;
  if(!climb && (k&(KUP|KDOWN)))for(int j=0;j<4;j++){
   if(iabs(px-mtn_ladderx[j])<=9&&py>=mtn_laddertop[j]-5&&py<=mtn_ladderend[j]+5&&(((k&KDOWN)&&py<mtn_ladderend[j]-1)||((k&KUP)&&py>mtn_laddertop[j]+1))){
    climb=j+1;ground=0;vy=0;x=mtn_ladderx[j]*256;catches++;break;
   }
  }
  if(climb){
   int j=climb-1,dy=((k&KDOWN)!=0)-((k&KUP)!=0);
   y+=dy*384;
   if(y<=mtn_laddertop[j]*256 && dy<0){platform=mtn_ladder_platform[j];y=mtn_feet(platform,mtn_ladderx[j])*256;ground=1;climb=0;top++;}
   else if(y>=mtn_ladderend[j]*256&&dy>0){y=mtn_ladderend[j]*256;climb=0;if(!j){platform=2;ground=1;}else{ground=0;vy=64;releases++;}}
   else if(press&KA){climb=0;ground=0;vy=-1200;releases++;}
  }else{
   if(knock){x=clamp(x+knock,3*256,MTN_MAX_X*256);knock=approach(knock,0,96);}
   else if(dir)x=clamp(x+dir*448,3*256,MTN_MAX_X*256);
   px=x>>8;if(ground&&(px<mtn_lo[platform]||px>mtn_hi[platform])){ground=0;vy=0;}
   if(ground){y=mtn_feet(platform,px)*256;if(press&KA){ground=0;vy=-1300;}}
   if(!ground){
    prev=y>>8;vy=clamp(vy+46,-1300,1450);y+=vy;py=y>>8;
    if(vy>=0)for(int j=0;j<MTN_PLATFORMS;j++)if(px>=mtn_lo[j]&&px<=mtn_hi[j]&&prev<=mtn_feet(j,px)&&py>=mtn_feet(j,px)){
     platform=j;ground=1;y=mtn_feet(j,px)*256;vy=0;game_audio_effect(&audio,SFX_LAND);
     if(saved.platform!=(u32)j){saved.platform=j;saved.hp=health;saved.lives=lives;mtn_save(slot,&saved,&bank);}
     break;
    }
   }
  }
  px=x>>8;py=y>>8;
  if(ground&&saved.platform!=(u32)platform){saved.platform=platform;saved.hp=health;saved.lives=lives;mtn_save(slot,&saved,&bank);}
  if(press&KB){attack=22;game_audio_effect(&audio,SFX_SWORD);}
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
  if((!ground&&!climb&&py>((platform<=7&&px>315)?630:MTN_VOID_Y))||health<=0){falls++;lives=clamp(lives-1,0,3);health=5;death=30;platform=saved.platform;x=mtn_home[platform]*256;y=mtn_feet(platform,x>>8)*256;ground=1;climb=0;vy=0;knock=0;attack=0;saved.hp=health;saved.lives=lives;mtn_save(slot,&saved,&bank);}
  if(death>0)death--;
  if(death==29){arrowage=0;archerphase=0;}
  px=x>>8;py=y>>8;int opening=platform<=3&&px<=189;cx=approach(cx,clamp((px-85)&~3,0,opening?48:((platform>=8||(platform==7&&py>630))?(px>=265||py>=800?MTN_CAM_X:112):252)),4);cy=approach(cy,clamp(py-100,0,opening?314:MTN_CAM_Y),4);
  mtn_draw(cx,cy,front);
  volatile u16*target=(volatile u16*)(front?0x06000000:0x0600A000);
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
  unsigned skullcount=((saved.flags&MTN_SKULL)!=0)+((saved.flags&MTN_SKULL2)!=0);
  if(skullcount==1)by_sparse_fast(target,mountain49_skullhud,mountain49_skullhud_runs,mountain49_skullhud_offs,64,48,0,190,0);
  obj_begin();for(int i=0;i<116;i++)obj_hide(i);
  if(skullcount==2)obj_show(11,&ropehud2_obj,196,14,0,0,0,0);
  if(hit){const ObjPose*const*pose=hit>=15?(((hit>>1)&1)?split_flash_hurta:split_hurta):split_hurtb;obj_quad(0,70,pose,px,py,face<0,cx,cy);}
  else if(invuln&&((invuln>>2)&1))obj_hide(0);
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
  unsigned ng=0;for(int g=0;g<6;g++)ng+=(saved.gems>>g)&1;
  if(ng){obj_show(2,&hudgem_obj,95,14,0,0,0,0);obj_show(3,by_digit[ng],121,27,0,0,0,0);}
  if(!(saved.flags&MTN_SKULL))obj_show(7,(t/10)&1?&skulla_obj:&skullb_obj,22,500,0,0,cx,cy);
  else if(skullage)obj_show(7,skullage>15?&skulldissolvea_obj:&skulldissolveb_obj,22,500,0,0,cx,cy);
  if(!(saved.flags&MTN_SKULL2))obj_show(12,(t/10)&1?&skulla_obj:&skullb_obj,98,mtn_feet(12,98),0,0,cx,cy);
  else if(skull2age)obj_show(12,skull2age>15?&skulldissolvea_obj:&skulldissolveb_obj,98,mtn_feet(12,98),0,0,cx,cy);
  if(!(saved.flags&MTN_BLUE))obj_show(8,bayou_blue_poses[(t/6)&3],13,699,0,0,cx,cy);
  if(blueage)obj_show(9,&bayou_energy_obj,2,130,0,0,0,0);
  if(health<5||hit||heartage)obj_show(1,bayou_heart_poses[clamp(health,0,5)],212,137,0,0,0,0);
  // The source companion flies upward from the starting perch. It remains
  // a separate animated actor; later route commands require source audit.
  if(t<90&&platform==0){int ox=60+(int)(t/2),oy=52-(int)t;int phase=(t/6)%3;
   if(phase==0){obj_show(47,&owluptop_obj,ox,oy,0,0,cx,cy);obj_show(62,&owlupbottom_obj,ox,oy,0,0,cx,cy);}
   else if(phase==1)obj_show(47,&owlfold_obj,ox,oy,0,0,cx,cy);
   else{obj_show(47,&owldowntop_obj,ox,oy,0,0,cx,cy);obj_show(62,&owldownbottom_obj,ox,oy,0,0,cx,cy);}
  }

  front^=1;obj_end(climb,front,0,0,0);if(death){BLDCNT=0x00FF;BLDY=clamp(death/2,0,16);}
  game_audio_flush(&audio);game_audio_debug(&audio);
  debug->magic=0x53494132;debug->screen=22;debug->x=px;debug->y=py;debug->grounded=ground;debug->gem=ng;debug->mode=climb?4:ground?(dir?1:0):2;debug->face=face;debug->attack=attack;debug->tick=t;
  volatile u32*q=(volatile u32*)0x02000480;
  q[0]=MTN_MAGIC;q[1]=platform;q[2]=saved.platform;q[3]=saved.gems;q[4]=falls;q[5]=saved.seq;q[6]=ground?mtn_feet(platform,px):999;q[7]=cx;q[8]=cy;q[9]=health;q[10]=lives;q[11]=climb;q[12]=catches;q[13]=top;q[14]=birdhp;q[15]=birdhits;q[16]=saved.flags;q[17]=birddeath;q[18]=flyhp;q[19]=flyage;q[20]=flyx;q[21]=flyy;q[22]=flyhits;q[23]=flywounds;q[24]=flydeath;q[25]=guardhp;q[26]=guardhits;q[27]=guardwounds;q[28]=guarddeath;q[29]=skullhits;q[30]=skullage;q[31]=bird2hp;q[32]=ng;q[33]=releases;q[34]=guard2hp;q[35]=guard2hits;q[36]=guard2wounds;q[37]=blueage;q[38]=guard3hp;q[39]=guard3x;q[40]=guard3hits;q[41]=guard3wounds;q[42]=guard3death;q[43]=skull2hits;q[44]=skullcount;q[45]=skull2age;q[46]=gem4air;q[47]=heartheal;q[48]=heartage;q[49]=gem5air;q[50]=gem6air;q[51]=archerhp;q[52]=archerhits;q[53]=archerdeath;q[54]=arrowage;q[55]=arrowx>>8;q[56]=arrowy;q[57]=arrowshots;q[58]=arrowhits;
 }
}
