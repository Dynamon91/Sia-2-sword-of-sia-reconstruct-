#pragma once
#include "intro.h"
typedef struct {
 u32 magic,version,seq;
 int x,y,surface;
 u32 gems,guard,hits,cliff,birds,frames,complete,flags,crc;
} SaveRecord;
int save_read(int index,SaveRecord*out);
int save_write(int index,SaveRecord*record);
void save_fresh(SaveRecord*out);
