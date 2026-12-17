#include "../src/game.h"
#include <assert.h>
#include <stdio.h>

static void set_area(Game *g,unsigned area,int x){
 game_reset(g);g->area=(int)area;g->progress.area=area;g->x=x*FP;
 g->y=(game_extension_floor((int)area,x)-PLAYER_H)*FP;g->grounded=1;g->vy=0;
}
static void step(Game *g,unsigned keys,int count){for(int i=0;i<count;i++)game_step(g,keys);}

int main(void){
 Game g;
 /* UP+A at the recorded upper wall continues into the 199-second island view. */
 set_area(&g,20,145);
 for(int i=0;i<12&&g.area==20;i++)game_step(&g,i==0?(RIGHT|JUMP):RIGHT);
 assert(g.area==21&&g.progress.area==21&&g.x==65*FP&&!g.grounded&&g.vy<0);
 assert(g.progress.checkpoint_area==21&&g.progress.checkpoint_x==55*FP);
 /* The recorded foreground contains two islands with a real gap between them. */
 set_area(&g,21,110);g.enemy7_hp=0;
 game_step(&g,RIGHT|JUMP);
 step(&g,RIGHT,80);
 assert(g.area==21&&g.grounded&&g.x>=171*FP&&g.lives==3&&g.falls==0);
 /* The right-hand recorded guard is a normal, persistent two-hit opponent. */
 set_area(&g,21,176);g.facing=1;g.enemy7_x=194*FP;g.enemy7_dir=-1;
 game_step(&g,ATTACK);step(&g,ATTACK,4);assert(g.enemy7_hp==1);
 g.enemy7_dir=1;
 step(&g,ATTACK,20);assert(g.enemy7_hp==1);
 game_step(&g,0);game_step(&g,ATTACK);step(&g,ATTACK,4);
 assert(!g.enemy7_hp&&g.progress.defeated==1);
 /* The heart uses its captured sprite and restores one missing health point. */
 set_area(&g,21,210);g.enemy7_hp=0;g.progress.health=2;
 game_step(&g,0);
 assert(g.heart_collected&&g.progress.health==3);
 /* Run progress and the local checkpoint survive a fall. */
 set_area(&g,21,55);g.progress.checkpoint_area=21;
 level_set_checkpoint(&g.progress,21,55*FP,76*FP);
 assert(game_damage(&g,99));
 assert(g.area==21&&g.lives==2&&g.x==55*FP&&g.y==76*FP&&g.progress.health==3);
 /* The left island returns to the upper ledge, preserving defeated guards. */
 set_area(&g,21,25);g.enemy7_hp=0;g.progress.enemies_defeated[0]|=0x40;
 for(int i=0;i<8&&g.area==21;i++)game_step(&g,LEFT);
 assert(g.area==20&&g.progress.area==20&&g.x==150*FP);
 puts("PASS checkpoint island: registered 199-second view, upper-wall jump, two-island gap, persistent guard defeat, heart heal, checkpoint respawn and return");
}
