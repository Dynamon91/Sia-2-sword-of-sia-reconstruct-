#include "../src/game.h"
#include <assert.h>
#include <stdio.h>

static void set_area(Game *g,int area,int x){
 game_reset(g);g->area=area;g->progress.area=(unsigned)area;g->x=x*FP;
 g->y=(game_extension_floor(area,x)-PLAYER_H)*FP;g->grounded=1;g->vy=0;
}
static void step(Game *g,unsigned keys,int count){for(int i=0;i<count;i++)game_step(g,keys);}

int main(void){
 Game g;
 /* The right-hand island continues through the recorded 214 s cave. */
 set_area(&g,21,212);g.enemy7_hp=0;game_step(&g,RIGHT);
 assert(g.area==22&&g.progress.area==22&&g.x==110*FP);
 assert(game_extension_floor(22,110)==101);
 step(&g,LEFT,60);assert(g.area==23&&g.progress.area==23&&g.x<112*FP&&g.x>=108*FP);
 assert(game_extension_floor(23,112)==100);

 /* The bridge leads to the recorded ladder island and its real pickup. */
 step(&g,RIGHT,100);assert(g.area==24&&g.progress.area==24&&g.x>=52*FP&&g.x<76*FP);
 step(&g,RIGHT,52);assert(g.area==24&&g.grounded&&g.x>=115*FP&&g.x<135*FP);
 step(&g,UP,72);assert(g.climbing==CLIMB_LADDER&&g.progress.gems==1&&g.collected==(1<<6));
 game_step(&g,RIGHT|JUMP);step(&g,RIGHT,85);
 if(g.area!=25)fprintf(stderr,"tail ladder exit: area %d x %d y %d grounded %d climbing %d lives %u\n",g.area,g.x/FP,g.y/FP,g.grounded,g.climbing,g.lives);
 assert(g.area==25&&g.progress.area==25&&g.grounded&&g.lives==3);

 /* Jump between the two recorded floating ledges and take the eighth gem. */
 step(&g,RIGHT,18);assert(g.area==25&&g.grounded&&g.x>40*FP);
 game_step(&g,RIGHT|JUMP);step(&g,RIGHT,72);
 assert(g.area==25&&g.grounded&&g.x>=115*FP&&g.progress.gems==2);
 step(&g,RIGHT,48);assert(g.area==26&&g.progress.area==26);
 step(&g,RIGHT,190);if(g.area!=27)fprintf(stderr,"sacks route exit: x=%d y=%d grounded=%d health=%u lives=%u falls=%d\n",g.x/FP,g.y/FP,g.grounded,g.progress.health,g.lives,g.falls);
 assert(g.area==27&&g.progress.area==27);

 /* The hanging sacks can hurt Sia, with the usual recovery period. */
 set_area(&g,26,141);g.enemy7_hp=0;game_step(&g,0);
 assert(g.progress.health==2&&g.hurt_timer>0);
 step(&g,0,10);assert(g.progress.health==2);

 /* The portal view has a two-hit guard on the lower ledge and a finish gate. */
 set_area(&g,26,220);game_step(&g,RIGHT);assert(g.area==27&&g.x==108*FP);
 g.x=10*FP;g.y=107*FP;g.grounded=1;g.enemy8_x=28*FP;g.enemy8_dir=1;g.facing=1;
 game_step(&g,ATTACK);step(&g,ATTACK,4);assert(g.enemy8_hp==1);
 game_step(&g,0);step(&g,0,8);game_step(&g,ATTACK);step(&g,ATTACK,4);
 assert(g.enemy8_hp==0&&g.progress.defeated==1);
 g.x=194*FP;g.y=42*FP;g.grounded=1;game_step(&g,RIGHT);
 assert(g.progress.completed&&g.progress.area==27);
 int frozen_x=g.x;game_step(&g,LEFT);assert(g.progress.completed&&g.x==frozen_x);
 puts("PASS W1L1 tail: cave exit, bridge, two platform jumps, eight-gem persistence, hanging sack damage, final guard and portal completion");
}
