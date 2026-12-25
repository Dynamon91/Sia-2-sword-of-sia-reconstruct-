#include "../src/game.h"
#include <assert.h>
#include <stdio.h>
static void at11(Game *g,int x){game_reset(g);g->area=11;g->progress.area=11;g->x=x*FP;g->y=104*FP;g->grounded=1;}
static void step(Game *g,unsigned keys,int count){for(int i=0;i<count;i++)game_step(g,keys);}
int main(void){
 Game g;
 /* The 175 s exposure shows the collectible hanging in the gap at (89,90).
    A plain held-LEFT jump from the right island gathers it while descending
    and lands on the lower-left island without losing a life. */
 at11(&g,148);
 game_step(&g,0);game_step(&g,LEFT|JUMP);
 unsigned airborne=0;int got=0;
 for(int i=0;i<140;i++){
  game_step(&g,LEFT);
  if(!g.grounded)airborne++;
  if(g.progress.gems==1)got=1;
  if(g.grounded&&i>2)break;
 }
 assert(got&&airborne>30&&g.grounded&&g.x<84*FP&&g.y==104*FP);
 assert(g.lives==3&&!g.falls&&g.gems==1&&g.collected==32&&g.progress.gems==1);
 assert(g.pickup_timer>0);
 /* Revisiting the gap cannot duplicate the recorded pickup. */
 at11(&g,154);
 assert(level_collect_gem(&g.progress,5));
 g.gems=1;g.collected=32;
 step(&g,LEFT,4);assert(g.gems==1&&g.progress.gems==1&&g.collected==32);
 /* Lethal damage respawns on the gap islands with the gem kept. */
 assert(game_damage(&g,99));
 assert(g.area==11&&g.lives==2&&g.x==154*FP&&g.y==104*FP&&g.grounded&&g.gems==1&&g.progress.gems==1);
 game_step(&g,RESET);assert(g.area==0&&g.gems==0&&g.collected==0&&g.progress.gems==0);
 /* Recorded guard spot in the 178 s exposure stands left of the old patrol
    bound; the widened patrol must hold and reverse there. */
 game_reset(&g);g.area=12;g.progress.area=12;g.enemy4_x=52*FP;g.enemy4_dir=-1;
 g.x=20*FP;g.y=23*FP;g.grounded=1;
 game_step(&g,0);
 assert(g.enemy4_x>=52*FP&&g.enemy4_x<53*FP&&g.enemy4_dir==1);
 /* Two recorded swings defeat the platform guard; defeat persists. */
 game_reset(&g);g.area=12;g.progress.area=12;g.enemy4_x=70*FP;g.enemy4_dir=-1;
 g.x=40*FP;g.y=23*FP;g.grounded=1;g.facing=1;
 game_step(&g,ATTACK);assert(g.enemy4_hp==2);
 step(&g,ATTACK,4);assert(g.enemy4_hp==1);
 step(&g,ATTACK,20);assert(g.enemy4_hp==1&&g.progress.defeated==0);
 game_step(&g,0);game_step(&g,ATTACK);step(&g,ATTACK,4);
 assert(!g.enemy4_hp&&g.progress.defeated==1);
 step(&g,0,30);assert(g.progress.defeated==1&&g.progress.health==3);
 /* The pickup counter follows the two new late-level crystals through eight. */
 game_reset(&g);
 const Gem expected[GEM_COUNT]={{0,109,62,0},{1,133,74,1},{3,151,47,2},{4,126,40,3},{8,106,56,4},{11,89,90,5},{24,129,37,6},{25,112,39,7},
  {28,208,94,8},{29,188,65,9},{31,212,98,10},{32,179,102,11},{33,145,95,12}};
 for(unsigned i=0;i<GEM_COUNT;i++){
  assert(level_gems[i].area==expected[i].area&&level_gems[i].x==expected[i].x&&
         level_gems[i].y==expected[i].y&&level_gems[i].id==expected[i].id);
  assert(level_collect_gem(&g.progress,level_gems[i].id));
 }
 assert(g.progress.gems==13);
 assert(!level_collect_gem(&g.progress,5));
 puts("PASS island next: recorded gap collectible, persistent pickup and respawn, widened guard patrol, two-swing defeat, thirteen-gem counter capacity");
}
