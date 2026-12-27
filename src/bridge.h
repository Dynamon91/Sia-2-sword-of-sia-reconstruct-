#pragma once
#include "intro.h"
typedef struct {int x0,x1;} Span;
void bridge_init(void);
void bridge_draw(int cx,int cy,int front,unsigned frames);
void bridge_ui(int front,int layer);
void bridge_puzzle(int cx,int cy,int front,int lever);

void bridge_summit(int cx,int cy,int front,int closed);
