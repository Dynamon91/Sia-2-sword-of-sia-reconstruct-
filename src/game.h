#ifndef GAME_H
#define GAME_H
#include "level_progress.h"
#define FP 256
#define PLAYER_W 14
#define PLAYER_H 40
#define CRAWL_H 20
#define CRAWL_SPEED 208
#define CRAWL_FLOOR_BIAS 7
#define WORLD_W 240
#define PLATFORM_COUNT 2
#define GEM_COUNT 13
enum { LEDGE_NONE, LEDGE_HANG, LEDGE_PULL, CLIMB_LADDER };
enum { AIR_RISE, AIR_APEX, AIR_FALL, AIR_NONE };
#define LEDGE_PULL_TICKS 12
enum { LEFT=1, RIGHT=2, JUMP=4, ATTACK=8, RESET=16, UP=32, DOWN=64 };
typedef struct { int x,y,w,h; } Platform;
typedef struct { int area,x,y; unsigned id; } Gem;
extern const Gem level_gems[GEM_COUNT];
typedef struct { int x,y,vx,vy,grounded,facing,attack,camera,previous;
    int climbing,gems,collected,sign_open,camera_y,area,falls,pickup_timer; int hurt_timer,game_over,enemy_x,enemy_dir,enemy_hp,enemy_flash; int enemy2_x,enemy2_dir,enemy2_hp,enemy2_flash; unsigned enemy2_last_swing,walk_ticks; unsigned swing_id,enemy_last_swing; unsigned ticks,lives; int ledge_y; unsigned ledge_ticks,ledge_cooldown; int enemy3_x,enemy3_dir,enemy3_hp,enemy3_flash; unsigned enemy3_last_swing; LevelProgress progress; int enemy4_x,enemy4_dir,enemy4_hp,enemy4_flash; unsigned enemy4_last_swing; int crawling; unsigned crawl_ticks;
    int enemy5_x,enemy5_dir,enemy5_hp,enemy5_flash; unsigned enemy5_last_swing;
    int enemy6_x,enemy6_dir,enemy6_hp,enemy6_flash; unsigned enemy6_last_swing,ladder_ticks;
    int enemy7_x,enemy7_dir,enemy7_hp,enemy7_flash,heart_collected; unsigned enemy7_last_swing;
    int enemy8_x,enemy8_dir,enemy8_hp,enemy8_flash; unsigned enemy8_last_swing;
    int enemy9_x,enemy9_dir,enemy9_hp,enemy9_flash; unsigned enemy9_last_swing;
    int enemy10_x,enemy10_dir,enemy10_hp,enemy10_flash; unsigned enemy10_last_swing;
    int enemy11_x,enemy11_dir,enemy11_hp,enemy11_flash; unsigned enemy11_last_swing;
    int enemy12_x,enemy12_dir,enemy12_hp,enemy12_flash; unsigned enemy12_last_swing; } Game;
extern const Platform platforms[PLATFORM_COUNT];
int game_floor(int x);
/* Provisional sixth-view walk plane, using character overlap at the edges. */
int game_continuation_floor(int player_x);
int game_extension_floor(int area,int player_x);
void game_reset(Game *g);
/* Start the sampled W1L2 opening as a separate level run. */
void game_begin_w1l2(Game *g);
void game_step(Game *g, unsigned input);
int game_damage(Game *g,unsigned amount);
unsigned game_attack_frame(const Game *g);
/* walk_ticks stores subpixel distance modulo one three-pose stride. */
unsigned game_walk_frame(const Game *g);
unsigned game_crawl_frame(const Game *g);
int game_body_top(const Game *g);
unsigned game_ledge_frame(const Game *g);
/* Pose follows vertical motion; AIR_NONE is never a sprite-buffer offset. */
unsigned game_air_frame(const Game *g);
#endif
