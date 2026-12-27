from pathlib import Path
p=Path('src/main.c');s=p.read_text()
def rep(a,b):
 global s
 assert a in s,a[:100];s=s.replace(a,b)
rep('KDOWN=128,KL=512','KDOWN=128,KR=256,KL=512')
rep('static unsigned campaign_flags(','''typedef struct {u32 reach1,reach2,reach_phase,reach2_phase,blue,companion,owl_mode,owl_x,owl_y,owl_commands,owl_pose,skull_fx,reach_hits,fall_saved,reach2x;} SkywayDebug;
static volatile SkywayDebug*const yd=(volatile SkywayDebug*)0x02000280;
static unsigned campaign_flags(''')
rep('int heart3,int ridge_bird){','int heart3,int ridge_bird,int blue4,int owl_tut){')
rep('((unsigned)(ridge_bird!=0)<<24);','((unsigned)(ridge_bird!=0)<<24)|((unsigned)blue4<<25)|((unsigned)owl_tut<<26);')
rep('if(surface==29)return nx>=1972&&nx<=2117?-829:999;','''if(surface==29){if(nx<1985||nx>2117)return 999;if(nx<2002)return -825;if(nx<2016)return -825-(nx-2002)*4/14;return -829;}
 if(surface==30)return nx>=1890&&nx<=1958?-858:999;
 if(surface==31)return nx>=1810&&nx<=1854?-857:999;
 if(surface==32)return nx>=1730&&nx<=1783?-840:999;
 if(surface==33){if(nx<1538||nx>1680)return 999;if(nx<1608)return -837-(nx-1538)*22/70;return -859;}
 if(surface==34)return nx>=1540&&nx<=1687?-950:999;
 if(surface==35)return nx>=1334&&nx<=1539?-956:999;
 if(surface==36)return nx>=1210&&nx<=1333?-955:999;''')
rep('p<30','p<37')
rep('static int surface_for(int x,int y){','''// Source fall from sky bridge to the lower boar terrace is intentional.
static int landing_below(int x,int y,int start){
 for(int p=0;p<37;p++){int f=floor_level(x,p);if(f!=999&&f>=y&&f-start<=260)return 1;}return 0;
}
static int surface_for(int x,int y){''')
rep('int boar1=0,boar2=0,','''int reach1=0,reach2=0,reach1timer=0,reach2timer=0,reach1hit=0,reach2hit=0,reach1fall=0,reach1x=1925,reach1y=-858,reach2x=1470,reach2dir=1,blue4=0,owl_tut=0,owl_mode=0,owl_x=1569,owl_y=-845,owl_face=-1,owl_age=0,owl_pose=0,owl_attack=0,skull_fx=0,skull_fx_x=0,skull_fx_y=0;unsigned owl_commands=0,reach_hits=0,fall_saved=0;
 int boar1=0,boar2=0,''')
rep('(boar2<<24)', '(boar2<<24)|(reach1<<26)|(reach2<<28)')
rep('magic_tut,heart3,ridge_bird),skulls)','magic_tut,heart3,ridge_bird,blue4,owl_tut),skulls)')
rep('campaign_flags(0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0)','campaign_flags(0,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0)')
rep('clamp(r->y-98,-960,0)','clamp(r->y-98,-1160,0)')
rep('boar2=(r->guard>>24)&3;skulls=r->complete;','boar2=(r->guard>>24)&3;reach1=(r->guard>>26)&3;reach2=(r->guard>>28)&3;skulls=r->complete;')
rep('old_gate=gate_closed;magic_tut=','''old_gate=gate_closed;blue4=(r->flags>>25)&1;owl_tut=(r->flags>>26)&1;owl_mode=owl_tut?1:0;owl_x=owl_tut?r->x-35:1569;owl_y=owl_tut?r->y-80:-845;owl_face=-1;owl_age=owl_pose=owl_attack=0;reach1timer=reach2timer=reach1hit=reach2hit=0;reach1fall=reach1==2?180:0;reach1x=1925;reach1y=-858;reach2x=1470;reach2dir=1;skull_fx=0;owl_commands=reach_hits=fall_saved=0;magic_tut=''')
rep('if(boar2hit>0)boar2hit--;','if(boar2hit>0)boar2hit--;if(reach1hit>0)reach1hit--;if(reach2hit>0)reach2hit--;if(skull_fx>0)skull_fx--;')
rep('else if(++tut_page>=17){tut_page=-1;magic_tut=1;}','else if(tut_page<17){if(++tut_page>=17){tut_page=-1;magic_tut=1;}}\n     else if(++tut_page>=20){tut_page=-1;owl_tut=1;owl_mode=1;owl_age=0;}')
rep('spell_age=1;spell_target=boar1!=2?1:boar2!=2?2:0;','''spell_age=1;spell_target=0;
     if(boar1!=2&&iabs(ox-boar1x)<240&&iabs(oy+675)<90)spell_target=1;
     else if(boar2!=2&&iabs(ox-boar2x)<240&&iabs(oy+675)<90)spell_target=2;
     else if(reach1!=2&&iabs(ox-reach1x)<240&&iabs(oy+858)<90)spell_target=3;
     else if(reach2!=2&&iabs(ox-reach2x)<240&&iabs(oy+956)<90)spell_target=4;''')
rep('if(dir)face=dir;','''if(dir)face=dir;
   if(owl_tut&&(k&(KL|KR))==(KL|KR)&&(pressed&(KL|KR))){
    owl_commands++;owl_attack=70;owl_mode=2;owl_age=0;
   }''')
rep('}else if((k&(KUP|KDOWN))&&iabs(ox-2130)', '''}else if((k&(KUP|KDOWN))&&iabs(ox-1628)<=12&&oy>=-950&&oy<=-859&&attack==0){
    climb=1;x=1628*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=-950*256){y=-950*256;climb=0;ground=1;surface=34;}
    else if(y>=-859*256){y=-859*256;climb=0;ground=1;surface=33;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-2130)''')
rep('if(ox>=2160&&oy<-650&&x>2180*256){x=2180*256;wall_hits++;}','if(ox>=2160&&oy<-650&&x>2180*256){x=2180*256;wall_hits++;}\n    if(ox>=1660&&ox<=1690&&oy<-925&&x>1680*256){x=1680*256;wall_hits++;}')
rep('surface==29?28:-1','surface==29?28:surface==34?35:surface==35?(nx<1334?36:34):surface==36?35:-1')
rep('if(y>181*256||(checkpoint&&!ground&&!climb&&!grab&&y>(safe_y+145)*256)){','''if(checkpoint&&!ground&&!climb&&!grab&&y>(safe_y+145)*256&&landing_below(x>>8,y>>8,safe_y))fall_saved++;
   if(y>181*256||(checkpoint&&!ground&&!climb&&!grab&&y>(safe_y+145)*256&&!landing_below(x>>8,y>>8,safe_y))){''')
rep('if(!heart3&&','''if(!(gems&32768)&&iabs(px-1850)<17&&py>=-930&&py-42<-906)gems|=32768;
   if(!(gems&65536)&&iabs(px-1636)<17&&py>=-930&&py-42<-905)gems|=65536;
   if(!(gems&131072)&&iabs(px-1485)<17&&py>=-1026&&py-42<-1002)gems|=131072;
   if(!blue4&&iabs(px-1997)<17&&py>=-894&&py-39<-870){blue4=1;energy=5;game_audio_effect(&gameaudio,2);}
   if(!heart3&&''')
rep('if((unsigned)gems!=old_gems||skulls!=old_skulls)game_audio_effect(&gameaudio,2);','''if(skulls!=old_skulls){skull_fx=26;skull_fx_x=(skulls&2)&&!(old_skulls&2)?2067:827;skull_fx_y=(skulls&2)&&!(old_skulls&2)?-829:-640;}
   if((unsigned)gems!=old_gems||skulls!=old_skulls)game_audio_effect(&gameaudio,2);''')
rep('if(!spell_age){\n    if(boar1','''// Source pink companion tutorial at the left floating shelf.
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
     else{tx=px;ty=py-36;}
    }else owl_mode=1;
    int oldx=owl_x;owl_x=approach(owl_x,tx,3);owl_y=approach(owl_y,ty,3);if(owl_x!=oldx)owl_face=owl_x<oldx?-1:1;
    owl_pose=(tick/5)%3;
   }
   if(!spell_age){
    if(boar1''')
rep('else if(spell_target==2){boar2=2;boar2hit=12;spell_hits++;}','else if(spell_target==2){boar2=2;boar2hit=12;spell_hits++;}else if(spell_target==3){reach1=2;reach1fall=1;reach1hit=12;spell_hits++;}else if(spell_target==4){reach2=2;reach2hit=12;spell_hits++;}')
rep('else if(bx<20||bx>2190||orb_age>120)','''else if(reach1!=2&&iabs(bx-reach1x)<18&&iabs(by+884)<24){if(reach1==1){reach1=2;reach1fall=1;}else reach1=1;reach1hit=12;orb=2;orb_age=0;impacts++;}
    else if(reach2!=2&&iabs(bx-reach2x)<18&&iabs(by+982)<24){if(reach2==1)reach2=2;else reach2=1;reach2hit=12;orb=2;orb_age=0;impacts++;}
    else if(bx<20||bx>2190||orb_age>120)''')
rep('cy=approach(cy,clamp(py-(cliff&&(surface==3||surface==13)?55:98),-960,0),6);','''int look=cliff&&(surface==3||surface==13)?55:98;
   if(surface==29)look=px>2010?135:112;
   if(surface>=30&&surface<=32)look=116;
   if(surface==33)look=107;
   if(surface>=34)look=140;
   cy=approach(cy,clamp(py-look,-1160,0),6);''')
rep('tut_page<5?tut_page:tut_page<9?12+tut_page-5:17+tut_page-9','tut_page<5?tut_page:tut_page<9?12+tut_page-5:tut_page<17?17+tut_page-9:26+tut_page-17')
rep('if(!heart3)obj_show(27,&heartitem_obj,2133,-675,0,0,cx,cy);else obj_hide(27);','''if(!heart3)obj_show(27,&heartitem_obj,2133,-675,0,0,cx,cy);else obj_hide(27);
   if(!(gems&32768))obj_show(28,&gem_obj,1850,-918,0,0,cx,cy);else obj_hide(28);
   if(!(gems&65536))obj_show(29,&gem_obj,1636,-918,0,0,cx,cy);else obj_hide(29);
   if(!(gems&131072))obj_show(30,&gem_obj,1485,-1014,0,0,cx,cy);else obj_hide(30);
   if(!blue4)obj_show(31,(tick&8)?&bluewinga_obj:&bluewingb_obj,1997,-882,0,0,cx,cy);else obj_hide(31);''')
rep('const ObjPose*digit=count==15?','const ObjPose*digit=count==18?&hud18_obj:count==17?&hud17_obj:count==16?&hud16_obj:count==15?')
rep('   if(!(skulls&2))obj_show(55,','''   const ObjPose*rp1=reach1hit?&reachstagger_obj:reach1==2?&reachfallen_obj:reach1timer>=25&&reach1timer<35?&reachextend_obj:reach1timer>=14&&reach1timer<25?&reachwind_obj:&reachidle_obj;
   if(reach1!=2||reach1fall<100)obj_show(45,rp1,reach1x,reach1y,0,0,cx,cy);else obj_hide(45);
   const ObjPose*rp2=reach2hit?&reachstagger_obj:reach2==2?&reachfallen_obj:reach2timer>=25&&reach2timer<35?&reachextend_obj:reach2timer>=14&&reach2timer<25?&reachwind_obj:&reachidle_obj;
   obj_show(46,rp2,reach2x,-956,reach2dir<0,0,cx,cy);
   if(!owl_tut){obj_show(47,&owlrest_obj,1569,-845,0,0,cx,cy);obj_hide(62);}
   else if(owl_pose==0){obj_show(47,&owluptop_obj,owl_x,owl_y,owl_face>0,0,cx,cy);obj_show(62,&owlupbottom_obj,owl_x,owl_y,owl_face>0,0,cx,cy);}
   else if(owl_pose==1){obj_show(47,&owlfold_obj,owl_x,owl_y,owl_face>0,0,cx,cy);obj_hide(62);}
   else{obj_show(47,&owldowntop_obj,owl_x,owl_y,owl_face>0,0,cx,cy);obj_show(62,&owldownbottom_obj,owl_x,owl_y,owl_face>0,0,cx,cy);}
   if(skull_fx)obj_show(63,skull_fx>15?&skulldissolvea_obj:&skulldissolveb_obj,skull_fx_x,skull_fx_y,0,0,cx,cy);else obj_hide(63);
   if(!(skulls&2))obj_show(55,''')
rep('if(spell_age>=100){wp=(tick&8)?&watera_obj:&waterb_obj;wx=spell_target==2?boar2x:boar1x;wy=-675;}','''if(spell_age>=100&&spell_target){wp=(tick&8)?&watera_obj:&waterb_obj;wx=spell_target==4?reach2x:spell_target==3?reach1x:spell_target==2?boar2x:boar1x;wy=spell_target==4?-956:spell_target==3?-858:-675;}''')
rep('else{s=attack>8?&attack_obj:&swingb_obj;anim_index=attack>8?5:6;}','''else if(!ground){s=&airslash_obj;anim_index=23;}
    else{s=attack>11?&attack_obj:attack>5?&slashfollow_obj:&swingb_obj;anim_index=attack>11?5:attack>5?24:6;}''')
rep('int top=(iabs(px-2130)<15)?','int top=(iabs(px-1628)<15)?-950:(iabs(px-2130)<15)?')
rep('0x2aaaaaa','0x2aaaaaaa')
rep('||((boar1==2','||((reach1==2&&((old_guard>>26)&3)!=2)||(reach2==2&&((old_guard>>28)&3)!=2))||((boar1==2')
rep('  rd->tutorial=magic_tut;', '''  yd->reach1=reach1;yd->reach2=reach2;yd->reach_phase=reach1timer;yd->reach2_phase=reach2timer;yd->blue=blue4;yd->companion=owl_tut;yd->owl_mode=owl_mode;yd->owl_x=(u32)owl_x;yd->owl_y=(u32)owl_y;yd->owl_commands=owl_commands;yd->owl_pose=owl_pose;yd->skull_fx=skull_fx;yd->reach_hits=reach_hits;yd->fall_saved=fall_saved;yd->reach2x=reach2x;
  rd->tutorial=magic_tut;''')
p.write_text(s)
p=Path('src/save.c');s=p.read_text().replace('y>=-829','y>=-956').replace('surface<=29','surface<=36').replace('gems<=32767','gems<=262143').replace('guard<=44739242','guard<=715827882&&((out->guard>>26)&3)<=2&&((out->guard>>28)&3)<=2');p.write_text(s)
