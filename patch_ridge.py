from pathlib import Path
p=Path('src/main.c');s=p.read_text()
def rep(a,b):
 global s
 assert a in s,a[:100];s=s.replace(a,b)
rep('CHARGE,TIPTOE};','CHARGE,TIPTOE,CAST};')
rep('static unsigned campaign_flags(','''typedef struct {u32 tutorial,boar1,boar2,water_casts,spell_age,combo_step,heart,tree_pose,bg_x,bg_y,bird,spell_hits,boar1x,boar2x;} RidgeDebug;
static volatile RidgeDebug*const rd=(volatile RidgeDebug*)0x02000240;
static unsigned campaign_flags(''')
rep('int tip_tut,int drum_wounds){','int tip_tut,int drum_wounds,int magic_tut,int heart3,int ridge_bird){')
rep('((unsigned)drum_wounds<<20);','((unsigned)drum_wounds<<20)|((unsigned)magic_tut<<22)|((unsigned)heart3<<23)|((unsigned)(ridge_bird!=0)<<24);')
rep('if(surface==25)return nx>=1559&&nx<=1790?-684:999;','''if(surface==25)return nx>=1559&&nx<=1790?-684:999;
 if(surface==26){if(nx<1791||nx>2180)return 999;if(nx<1860)return -684+(nx-1791)*9/69;return -675;}
 if(surface==27)return nx>=1799&&nx<=1850?-715:999;
 if(surface==28)return nx>=2118&&nx<=2190?-824:999;
 if(surface==29)return nx>=1972&&nx<=2117?-829:999;''')
rep('p<26','p<30')
rep('int guard10=0,guard11=0,','int boar1=0,boar2=0,boar1x=1954,boar2x=2055,boar1dir=-1,boar2dir=-1,boar1hit=0,boar2hit=0,magic_tut=0,heart3=0,ridge_bird=0,ridge_bx=1834,ridge_by=-725,combo_step=0,combo_timer=0,spell_age=0,spell_target=0,tree_pose=0;unsigned water_casts=0,spell_hits=0;\n int guard10=0,guard11=0,')
rep('(guard11<<20)', '(guard11<<20)|(boar1<<22)|(boar2<<24)')
rep('gate_closed,tip_tut,drum_wounds),skulls)','gate_closed,tip_tut,drum_wounds,magic_tut,heart3,ridge_bird),skulls)')
rep('campaign_flags(0,5,0,0,0,0,0,0,0,0,0,0,0)','campaign_flags(0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0)')
rep('0,1568','0,2060');rep('-860,0','-960,0')
rep('guard11=(r->guard>>20)&3;skulls=r->complete;','guard11=(r->guard>>20)&3;boar1=(r->guard>>22)&3;boar2=(r->guard>>24)&3;skulls=r->complete;')
rep('old_gate=gate_closed;tiptoe=', '''old_gate=gate_closed;magic_tut=(r->flags>>22)&1;heart3=(r->flags>>23)&1;ridge_bird=(r->flags>>24)&1?2:0;ridge_bx=1834;ridge_by=-725;boar1x=1954;boar2x=2055;boar1dir=boar2dir=-1;boar1hit=boar2hit=combo_step=combo_timer=spell_age=spell_target=0;water_casts=spell_hits=0;tiptoe=''')
rep('else if(++tut_page>=12){tut_page=-1;tip_tut=1;}','else if(tut_page<12){if(++tut_page>=12){tut_page=-1;tip_tut=1;}}\n     else if(++tut_page>=17){tut_page=-1;magic_tut=1;}')
rep('if(drum_hit>0)drum_hit--;if(mace_hit>0)mace_hit--;','if(drum_hit>0)drum_hit--;if(mace_hit>0)mace_hit--;if(boar1hit>0)boar1hit--;if(boar2hit>0)boar2hit--;')
# Magic command recognized from exact source Down, Right, Up, A+B. Ignore
# other elements till their effects actually appear in the source.
rep('if(dir)face=dir;\n   tiptoe=', '''if(dir)face=dir;
   if(combo_timer>0)combo_timer--;else combo_step=0;
   if(magic_tut&&!spell_age){
    unsigned dp=pressed&(KDOWN|KRIGHT|KUP|KLEFT);
    if(dp==KDOWN){combo_step=1;combo_timer=90;}
    else if(dp==KRIGHT&&combo_step==1){combo_step=2;combo_timer=90;}
    else if(dp==KUP&&combo_step==2){combo_step=3;combo_timer=90;}
    else if(dp)combo_step=0;
    if(combo_step==3&&ground&&energy>0&&(k&(KA|KB))==(KA|KB)&&(pressed&(KA|KB))){
     spell_age=1;spell_target=boar1!=2?1:boar2!=2?2:0;water_casts++;energy--;combo_step=combo_timer=0;attack=b_hold=charging=0;
    }
   }
   if(spell_age){dir=0;pressed=0;k=0;vy=0;ground=1;attack=b_hold=charging=0;}
   tiptoe=''')
rep('}else if((k&(KUP|KDOWN))&&iabs(ox-1418)', '''}else if((k&(KUP|KDOWN))&&iabs(ox-2130)<=12&&oy>=-824&&oy<=-675&&attack==0){
    climb=1;x=2130*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=-824*256){y=-824*256;climb=0;ground=1;surface=28;}
    else if(y>=-675*256){y=-675*256;climb=0;ground=1;surface=26;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-1418)''')
rep('x=clamp(x,20*256,1790*256);','''x=clamp(x,20*256,2190*256);
    // Pedestal stone and the right cliff body, source contact boundaries.
    if(oy>-710&&oy<-660&&ox>=1750&&ox<=1890){
      if(ox<=1802&&x>1802*256){x=1802*256;wall_hits++;}
      if(ox>=1841&&x<1841*256){x=1841*256;wall_hits++;}
    }
    if(ox>=2160&&oy<-650&&x>2180*256){x=2180*256;wall_hits++;}
    ''')
rep('surface==25?23:-1','surface==25?(nx<1559?23:26):surface==26?25:surface==28?29:surface==29?28:-1')
rep('if(!(extra_items&1)&&','''if(!(gems&16384)&&iabs(px-1819)<17&&py>=-781&&py-42<-752)gems|=16384;
   if(!heart3&&iabs(px-2133)<18&&py>=-686&&py-39<-660){heart3=1;health=5;}
   if(!(skulls&2)&&iabs(px-2067)<18&&py>=-852&&py-39<-825)skulls|=2;
   if(ridge_bird==0&&iabs(px-1834)<25&&iabs(py+715)<28){ridge_bird=1;}
   if(ridge_bird==1){ridge_by-=2;ridge_bx+=1;if(ridge_by<-890)ridge_bird=2;}
   if(!(extra_items&1)&&''')
rep('if(orb==1){\n    orb_x','''// Source pedestal tutorial includes three elemental command pages.
   if(!magic_tut&&tut_page<0&&surface==27&&ground&&px>=1800){tut_page=12;mode=IDLE;charging=b_hold=attack=0;}
   if(!spell_age){
    if(boar1!=2){if((tick&3)==0){boar1x+=boar1dir;if(boar1x<=1880||boar1x>=2010)boar1dir=-boar1dir;}}
    if(boar2!=2){if((tick&3)==0){boar2x+=boar2dir;if(boar2x<=2028||boar2x>=2095)boar2dir=-boar2dir;}}
    if(surface==26){int d1=iabs(px-boar1x),d2=iabs(px-boar2x);
     if(boar1!=2&&d1<45&&attack==16&&((px<=boar1x&&face>0)||(px>boar1x&&face<0))){if(boar1==1)boar1=2;else boar1=1;boar1hit=8;}
     if(boar2!=2&&d2<45&&attack==16&&((px<=boar2x&&face>0)||(px>boar2x&&face<0))){if(boar2==1)boar2=2;else boar2=1;boar2hit=8;}
     if(!invuln&&((boar1!=2&&d1<20)||(boar2!=2&&d2<20))){hits++;invuln=40;}
    }
   }else{
    if(spell_age==110){if(spell_target==1){boar1=2;boar1hit=12;spell_hits++;}else if(spell_target==2){boar2=2;boar2hit=12;spell_hits++;}}
    if(++spell_age>180){spell_age=0;spell_target=0;}
   }
   if(orb==1){
    orb_x''')
rep('bx>1790','bx>2190')
rep('if(tut_page>=0)mode=IDLE;else if(charging)','if(tut_page>=0)mode=IDLE;else if(spell_age)mode=CAST;else if(charging)')
rep('if(skulls&1)bridge_ui(front,16);','if(skulls&2)bridge_ui(front,25);else if(skulls&1)bridge_ui(front,16);')
rep('BLDCNT=flash?0x00BF:0;BLDY=flash?clamp(flash,0,16):0;','BLDCNT=flash?0x00BF:spell_age?0x00C4:0;BLDY=flash?clamp(flash,0,16):spell_age?7:0;')
rep('int count=gem_count(gems);','''if(!(gems&16384))obj_show(26,&gem_obj,1819,-769,0,0,cx,cy);else obj_hide(26);
   if(!heart3)obj_show(27,&heartitem_obj,2133,-675,0,0,cx,cy);else obj_hide(27);
   int count=gem_count(gems);''')
rep('const ObjPose*digit=count==14?','const ObjPose*digit=count==15?&hudfifteen_obj:count==14?')
rep('obj_show(42,mace_hit?','obj_show(42,mace_hit?')
# additional actors stable slots, source tree with independent top/trunk.
rep('   int climb_pose=0;const ObjPose*s=&idle_obj;', '''   obj_show(43,boar1hit?&guardflash_obj:boar1==2?&boardown_obj:boar1dir<0?(tick&8?&boarleft_obj:&boarright_obj):(tick&8?&boarright_obj:&boarleft_obj),boar1x,-675,boar1!=2&&((boar1dir<0&&!(tick&8))||(boar1dir>0&&!(tick&8))),0,cx,cy);
   obj_show(44,boar2hit?&guardflash_obj:boar2==2?&boardown_obj:boar2dir<0?(tick&8?&boarleft_obj:&boarright_obj):(tick&8?&boarright_obj:&boarleft_obj),boar2x,-675,boar2!=2&&((boar2dir<0&&!(tick&8))||(boar2dir>0&&!(tick&8))),0,cx,cy);
   if(!(skulls&2))obj_show(55,tick&8?&skulla_obj:&skullb_obj,2067,-829,0,0,cx,cy);else obj_hide(55);
   if(ridge_bird<2)obj_show(58,ridge_bird?&ridgebirdfly_obj:&ridgebird_obj,ridge_bx,ridge_by,0,0,cx,cy);else obj_hide(58);
   tree_pose=(tick/10)&3;if(tree_pose==3)tree_pose=1;
   const ObjPose*tt=tree_pose==0?&treetop0_obj:tree_pose==1?&treetop1_obj:&treetop2_obj;
   const ObjPose*tr=tree_pose==0?&treetrunk0_obj:tree_pose==1?&treetrunk1_obj:&treetrunk2_obj;
   obj_show(56,tt,2159,-827,0,0,cx,cy);obj_show(57,tr,2159,-827,0,0,cx,cy);
   if(spell_age){const ObjPose*wp=spell_age<32?&waterswirl_obj:spell_age<62?&watera_obj:spell_age<84?&waterb_obj:&watercol_obj;
     int wx=px,wy=py-29;
     if(spell_age>=100){wp=(tick&8)?&watera_obj:&waterb_obj;wx=spell_target==2?boar2x:boar1x;wy=-675;}
     obj_show(59,wp,wx,wy,0,0,cx,cy);
   }else obj_hide(59);
   int climb_pose=0;const ObjPose*s=&idle_obj;''')
rep('else if(mode==TIPTOE){','else if(mode==CAST){s=&castwater_obj;anim_index=22;}\n   else if(mode==TIPTOE){')
rep('int top=(iabs(px-1418)<15)?','int top=(iabs(px-2130)<15)?-824:(iabs(px-1418)<15)?')
rep('0x2aaaaa','0x2aaaaaa')
rep('||gate_closed!=old_gate','||((boar1==2&&((old_guard>>22)&3)!=2)||(boar2==2&&((old_guard>>24)&3)!=2))||gate_closed!=old_gate')
rep('  sd->tutorial=tip_tut;', '''  rd->tutorial=magic_tut;rd->boar1=boar1;rd->boar2=boar2;rd->water_casts=water_casts;rd->spell_age=spell_age;rd->combo_step=combo_step;rd->heart=heart3;rd->tree_pose=tree_pose;rd->bg_x=(cx*3/4+gameframes/30)&511;rd->bg_y=clamp(60+cy/16,0,64);rd->bird=ridge_bird;rd->spell_hits=spell_hits;rd->boar1x=boar1x;rd->boar2x=boar2x;
  sd->tutorial=tip_tut;''')
p.write_text(s)
p=Path('src/save.c');s=p.read_text().replace('x<=1800','x<=2190').replace('y>=-690','y>=-829').replace('surface<=25','surface<=29').replace('gems<=16383','gems<=32767').replace('complete<=1','complete<=3').replace('guard<=2796202','guard<=44739242&&((out->guard>>22)&3)<=2&&((out->guard>>24)&3)<=2');p.write_text(s)
