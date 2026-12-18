#include "../src/game.h"
#include <assert.h>
#include <stdio.h>

static void step(Game *g,unsigned keys,int count){for(int i=0;i<count;i++)game_step(g,keys);}

int main(void){
 Game g;game_begin_w1l2(&g);
 assert(g.area==28&&g.progress.area==28&&g.x==28*FP&&g.grounded);
 assert(game_extension_floor(28,28)==145);

 /* The forest encounter uses the shared sword timing and damage state. */
 g.x=60*FP;g.y=(145-PLAYER_H)*FP;g.enemy9_x=78*FP;g.enemy9_dir=1;
 game_step(&g,ATTACK);step(&g,ATTACK,4);assert(g.enemy9_hp==1);
 game_step(&g,0);step(&g,0,8);game_step(&g,ATTACK);step(&g,ATTACK,4);
 assert(g.enemy9_hp==0&&g.progress.defeated==1);

 /* Take the captured clearing emerald, then enter the timber platform view. */
 step(&g,RIGHT,118);assert(g.area==28&&g.progress.gems==1);
 step(&g,RIGHT,14);assert(g.area==29&&g.progress.area==29&&g.x==58*FP);
 assert(game_extension_floor(29,58)==105);

 /* A running jump crosses the gap to the upper-right recorded platform. */
 step(&g,RIGHT,44);assert(g.area==29&&g.grounded&&g.x<125*FP);
 game_step(&g,RIGHT|JUMP);step(&g,RIGHT,60);
 assert(g.area==29&&g.grounded&&g.x>=182*FP&&g.x<225*FP);
 assert(g.progress.gems>=2);
 step(&g,RIGHT,30);assert(g.area==30&&g.progress.area==30&&g.grounded);
 assert(game_extension_floor(30,20)==110);

 /* Reset and loss recovery stay inside W1L2 once that stage has begun. */
 game_step(&g,RESET);assert(g.area==28&&g.progress.area==28&&g.progress.gems==0);
 puts("PASS W1L2 opening: forest combat and gem, jump to timber platform, rope-side entry, and stage-local reset");
}
