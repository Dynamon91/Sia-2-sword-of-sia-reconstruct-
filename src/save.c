/* Native 8-bit SRAM journal. Three separate campaign slots and one settings
   record, with two checksummed banks per record. Write validity marker last. */
#include "save.h"
#define SRAM ((volatile u8*)0x0E000000)
#define MAGIC 0x53494135u
#define VERSION 1u
const char sram_signature[] __attribute__((used,aligned(4),section(".rodata.save_signature")))="SRAM_V113";
typedef char assert_sizeof_save[(sizeof(SaveRecord)==60)?1:-1];
static u32 checksum(const SaveRecord*r){
 const u8*p=(const u8*)r;u32 h=2166136261u;
 for(unsigned i=0;i<sizeof(*r)-4;i++)h=(h^(u32)p[i])*16777619u;
 return h;
}
static unsigned offset(int index,int bank){return (unsigned)index*128u+(unsigned)bank*64u;}
static int read_bank(int index,int bank,SaveRecord*out){
 volatile const u8*p=SRAM+offset(index,bank);u8*q=(u8*)out;
 for(unsigned i=0;i<sizeof(*out);i++)q[i]=p[i];
 if(out->magic!=MAGIC||out->version!=VERSION||out->crc!=checksum(out))return 0;
 if(index==3)return (out->flags&~3u)==0;
 if((out->flags&0x40000000u)&&(out->surface!=50||((out->birds>>19)&3)!=2))return 0;
 return out->x>=20&&out->x<=2490&&out->y>=-1320&&out->y<=158&&out->surface>=0&&out->surface<=50&&out->gems<=4194303&&out->complete<=15&&((out->birds>>13)&3)<=2&&((out->birds>>15)&3)<=2&&((out->birds>>17)&3)<=2&&((out->birds>>19)&3)<=2&&((out->birds>>8)&3)<=2&&((out->birds>>5)&3)<=2&&out->guard<=715827882&&((out->guard>>26)&3)<=2&&((out->guard>>28)&3)<=2&&((out->guard>>22)&3)<=2&&((out->guard>>24)&3)<=2&&((out->guard>>18)&3)<=2&&((out->guard>>20)&3)<=2&&((out->guard>>14)&3)<=2&&((out->guard>>16)&3)<=2&&((out->guard>>10)&3)<=2&&((out->guard>>12)&3)<=2&&((out->guard>>6)&3)<=2&&((out->guard>>8)&3)<=2&&(out->guard&3)<=2&&((out->guard>>2)&3)<=2&&((out->guard>>4)&3)<=2&&out->cliff<=1&&(!(out->flags&0x80000000u)||((out->flags&15)<=5&&((out->flags>>4)&15)<=5));
}
static void record_copy(SaveRecord*d,const SaveRecord*s){
 u32*p=(u32*)d;const u32*q=(const u32*)s;for(unsigned i=0;i<sizeof(*d)/4;i++)p[i]=q[i];
}
void save_fresh(SaveRecord*out){
 u32*p=(u32*)out;for(unsigned i=0;i<sizeof(*out)/4;i++)p[i]=0;
 out->magic=MAGIC;out->version=VERSION;out->x=63;out->y=158;out->surface=0;out->flags=1;
}
static int latest(int index,SaveRecord*out){
 SaveRecord a,b;int va=read_bank(index,0,&a),vb=read_bank(index,1,&b);
 if(!va&&!vb){save_fresh(out);return -1;}
 if(vb&&(!va||(int)(b.seq-a.seq)>0)){record_copy(out,&b);return 1;}
 record_copy(out,&a);return 0;
}
int save_read(int index,SaveRecord*out){return index>=0&&index<=3&&latest(index,out)>=0;}
int save_write(int index,SaveRecord*r){
 if(index<0||index>3)return 0;
 SaveRecord previous,check;int bank=latest(index,&previous);
 int target=bank<0?0:bank^1;r->magic=MAGIC;r->version=VERSION;r->seq=bank<0?1:previous.seq+1;r->crc=checksum(r);
 volatile u8*p=SRAM+offset(index,target);const u8*q=(const u8*)r;
 // Do not touch the previous valid copy, including when overwriting a slot.
 for(unsigned i=0;i<4;i++)p[i]=0;
 for(unsigned i=4;i<sizeof(*r);i++)p[i]=q[i];
 for(unsigned i=0;i<4;i++)p[i]=q[i];
 return read_bank(index,target,&check)&&check.seq==r->seq;
}
