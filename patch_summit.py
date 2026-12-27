from pathlib import Path
p=Path('src/main.c');s=p.read_text()
def rep(a,b):
 global s
 assert a in s,a[:100]
 s=s.replace(a,b)
rep('KDOWN=128};','KDOWN=128,KL=512};')
rep('CRAWL,CHARGE};','CRAWL,CHARGE,TIPTOE};')
rep('static unsigned campaign_flags(','''typedef struct {u32 tutorial,gate,drummer,mace,tiptoe,blocks,wall_hits,ceiling_hits,drum_wounds,gate_uses,surface,contact_y;} SummitDebug;
static volatile SummitDebug*const sd=(volatile SummitDebug*)0x020001c0;
static unsigned campaign_flags(''')
rep('int cp_tut,int extra_items){','int cp_tut,int extra_items,int gate_closed,int tip_tut,int drum_wounds){')
rep('((unsigned)extra_items<<16);','((unsigned)extra_items<<16)|((unsigned)gate_closed<<18)|((unsigned)tip_tut<<19)|((unsigned)drum_wounds<<20);')
rep('if(surface==22)return nx>=1308&&nx<=1460?-686:999;','''if(surface==22){if(nx<1308||nx>1432)return 999;if(nx<=1330)return -686;if(nx<=1406)return -686+(nx-1330)*6/76;return -680-(nx-1406)*6/26;}
 if(surface==23)return nx>=1433&&nx<=1558?-686:999;
 if(surface==24)return nx>=1397&&nx<=1550?-597:999;
 if(surface==25)return nx>=1559&&nx<=1790?-684:999;''')
rep('p<23','p<26')
rep('int last_kill_pos=0;', 'int guard10=0,guard11=0,gate_closed=0,tip_tut=0,drum_wounds=0,old_gate=0,tiptoe=0,gt10=0,gt11=0,drum_hit=0,mace_hit=0;unsigned gate_uses=0,blocks=0,wall_hits=0,ceiling_hits=0;\n int last_kill_pos=0;')
rep('(guard9<<16)', '(guard9<<16)|(guard10<<18)|(guard11<<20)')
rep('cp_tut,extra_items),skulls)','cp_tut,extra_items,gate_closed,tip_tut,drum_wounds),skulls)')
rep('campaign_flags(0,5,0,0,0,0,0,0,0,0)','campaign_flags(0,5,0,0,0,0,0,0,0,0,0,0,0)')
rep('0,1300','0,1600');rep('-840,0','-860,0')
rep('gt8=gt9=0;skulls=r->complete;','gt8=gt9=0;guard10=(r->guard>>18)&3;guard11=(r->guard>>20)&3;skulls=r->complete;')
rep('old_lever=lever;old_checkpoint=checkpoint;flash=', '''gate_closed=(r->flags>>18)&1;tip_tut=(r->flags>>19)&1;drum_wounds=(r->flags>>20)&3;old_gate=gate_closed;tiptoe=gt10=gt11=drum_hit=mace_hit=0;gate_uses=blocks=wall_hits=ceiling_hits=0;
     old_lever=lever;old_checkpoint=checkpoint;flash=''')
rep('if(hitfx>0)hitfx--;','if(hitfx>0)hitfx--;if(drum_hit>0)drum_hit--;if(mace_hit>0)mace_hit--;')
rep('else if(++tut_page>=9){tut_page=-1;cp_tut=1;}','else if(tut_page<9){if(++tut_page>=9){tut_page=-1;cp_tut=1;}}\n     else if(++tut_page>=12){tut_page=-1;tip_tut=1;}')
rep('crawl=ground&&','tiptoe=tip_tut&&ground&&dir&&(k&KL)&&!attack;\n   crawl=ground&&')
# Ladder is source x1418, top floor is within +/-1 of its world seam.
rep('}else if((k&(KUP|KDOWN))&&iabs(ox-775)', '''}else if((k&(KUP|KDOWN))&&iabs(ox-1418)<=11&&oy>=floor_level(1418,22)&&oy<=-597&&attack==0){
    climb=1;x=1418*256;vy=0;y+=(k&KUP)?-320:320;
    if(y<=floor_level(1418,22)*256){y=floor_level(1418,22)*256;climb=0;ground=1;surface=22;}
    else if(y>=-597*256){y=-597*256;climb=0;ground=1;surface=24;}
    else ground=0;
   }else if((k&(KUP|KDOWN))&&iabs(ox-775)''')
rep('x+=dir*(crawl?192:512);x=clamp(x,20*256,1460*256);','''x+=dir*(crawl||tiptoe?192:512);x=clamp(x,20*256,1790*256);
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
    }''')
rep('surface==22?21:-1','surface==22?(nx<1308?21:23):surface==23?(nx<1433?22:25):surface==25?23:-1')
rep('if(vy>=0){\n      int f=land', '''// Source bridge underside is solid when jumping inside the lower room.
     // The 40px body cannot cross a beam whose underside is at y=-678.
     if(vy<0&&ox>=1433&&ox<=1550&&oy>=-638&&y<-638*256){y=-638*256;vy=0;ceiling_hits++;}
     if(vy>=0){
      int f=land''')
# Do not prematurely respawn in room; drop threshold already +145.
rep('if(orb==1){\n    orb_x', '''// Three authentic source tiptoe tutorial pages.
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
   if(orb==1){
    orb_x''')
rep('bx>1430','bx>1790')
rep('else if(dir)mode=WALK;', 'else if(tiptoe)mode=TIPTOE;else if(dir)mode=WALK;')
rep('bridge_puzzle(cx,cy,front,lever);','bridge_puzzle(cx,cy,front,lever);bridge_summit(cx,cy,front,gate_closed);')
rep('tut_page<5?tut_page:12+tut_page-5','tut_page<5?tut_page:tut_page<9?12+tut_page-5:17+tut_page-9')
rep('if(checkpoint&&px>=1040&&py<-550){gp=', '''if(px>=1560&&py<-645){gp=mace_hit?&guardflash_obj:guard11==2?&macedown_obj:guard11==1?&maceraise_obj:&maceidle_obj;gx=1674;gy=-684;flip=0;}
   else if(px>=1370&&py<-550){gp=drum_hit?&guardflash_obj:guard10==2?&drumdown_obj:guard10==1?&drumfront_obj:&drumidle_obj;gx=guard10?1508:1507;gy=guard10?-597:-627;flip=0;}
   else if(checkpoint&&px>=1040&&py<-550){gp=''')
rep('else if(mode==CHARGE){','else if(mode==TIPTOE){s=tick&8?&tipa_obj:&tipb_obj;anim_index=14;}\n   else if(mode==CHARGE){')
rep('||checkpoint!=old_checkpoint||did_respawn','||gate_closed!=old_gate||((guard10==2&&((old_guard>>18)&3)!=2)||(guard11==2&&((old_guard>>20)&3)!=2))||checkpoint!=old_checkpoint||did_respawn')
rep('0x2aaaa','0x2aaaaa')
rep('old_checkpoint=checkpoint;\n   bd->','old_checkpoint=checkpoint;old_gate=gate_closed;\n   bd->')
rep('  kd->checkpoint=checkpoint;', '''  sd->tutorial=tip_tut;sd->gate=gate_closed;sd->drummer=guard10;sd->mace=guard11;sd->tiptoe=tiptoe;sd->blocks=blocks;sd->wall_hits=wall_hits;sd->ceiling_hits=ceiling_hits;sd->drum_wounds=drum_wounds;sd->gate_uses=gate_uses;sd->surface=(u32)surface;sd->contact_y=surface>=0?(u32)floor_level(x>>8,surface):999;
  kd->checkpoint=checkpoint;''')
p.write_text(s)
