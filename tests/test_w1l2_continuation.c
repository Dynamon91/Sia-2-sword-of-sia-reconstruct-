#include "../src/game.h"
#include <assert.h>
#include <stdio.h>

static void step(Game *g,unsigned keys,int count){for(int i=0;i<count;i++)game_step(g,keys);}
static void swing(Game *g){
 game_step(g,ATTACK);step(g,ATTACK,4);step(g,0,10);
}
static void enter_right(Game *g,int area,int floor){
 g->area=area;g->progress.area=(unsigned)area;g->x=224*FP;
 g->y=(floor-PLAYER_H)*FP;g->grounded=1;g->vy=0;
 game_step(g,RIGHT);
}

int main(void){
 Game g;game_begin_w1l2(&g);
 /* Step out of the 60-second rope scene into the swamp encounter. */
 enter_right(&g,30,110);
 assert(g.area==31&&g.progress.area==31&&game_extension_floor(31,20)==145);
 g.enemy10_x=132*FP;g.enemy10_dir=0;g.enemy10_hp=3;
 g.x=90*FP;g.y=105*FP;g.grounded=1;g.facing=1;
 swing(&g);assert(g.enemy10_hp==2);
 swing(&g);assert(g.enemy10_hp==1);
 swing(&g);assert(g.enemy10_hp==0&&g.progress.defeated==1);
 g.x=210*FP;g.y=105*FP;step(&g,0,1);
 assert(g.progress.gems==1);
 enter_right(&g,31,145);assert(g.area==32&&g.progress.area==32);
 assert(game_extension_floor(32,18)==138&&game_extension_floor(32,70)==4096);
 /* Midair pickup is reachable over the gap between the recorded islands. */
 g.x=178*FP;g.y=80*FP;g.grounded=0;g.vy=0;step(&g,0,1);
 assert(g.progress.gems==2);
 enter_right(&g,32,138);assert(g.area==33&&game_extension_floor(33,20)==145);
 g.enemy11_x=193*FP;g.enemy11_dir=0;g.enemy11_hp=2;
 g.x=153*FP;g.y=105*FP;g.grounded=1;g.facing=1;
 swing(&g);assert(g.enemy11_hp==1);
 swing(&g);assert(g.enemy11_hp==0&&g.progress.defeated==2);
 g.x=144*FP;g.y=100*FP;step(&g,0,1);assert(g.progress.gems==3);
 enter_right(&g,33,145);assert(g.area==34);
 assert(game_extension_floor(34,24)==140&&game_extension_floor(34,100)==4096&&game_extension_floor(34,130)==145);
 g.x=224*FP;g.y=100*FP;g.grounded=1;step(&g,0,1);
 /* The right water pad lands cleanly before the final swamp arena. */
 assert(g.grounded&&game_extension_floor(34,220)==140);
 step(&g,RIGHT,1);assert(g.area==35&&g.progress.area==35);
 g.enemy12_x=87*FP;g.enemy12_dir=0;g.enemy12_hp=2;
 g.x=48*FP;g.y=105*FP;g.grounded=1;g.facing=1;
 swing(&g);assert(g.enemy12_hp==1);
 swing(&g);assert(g.enemy12_hp==0&&g.progress.defeated==3);
 g.x=193*FP;g.y=105*FP;g.grounded=1;step(&g,RIGHT,2);
 assert(g.progress.completed&&g.area==35);
 puts("PASS W1L2 continuation: swamp boss, stepping islands, hut guard, water pads and sampled stage clear");
}
