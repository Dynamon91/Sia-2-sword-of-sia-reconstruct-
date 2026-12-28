/* Native GBA Mode4 scrolling renderer, 8bpp background + independent hardware
   OBJ palette. Only observed source terrain contributes opaque spans. */
#include "bridge.h"
extern const u16 bridge_palette[],bridge_run_offsets[];
typedef struct { u16 start,end; u32 offset; } TerrainRun;
extern const u16 mountain_offsets[],volcano_offsets[];
_Static_assert(sizeof(TerrainRun)==8,"packed terrain span ABI");
extern const TerrainRun bridge_runs[];
extern const u8 bridge_bg[],bridge_terrain[],mountain_repeat[],mountain_runs[],volcano_repeat[],volcano_runs[];
#define BGPAL ((volatile u16*)0x05000000)
#define PAGE0 ((volatile u16*)0x06000000)
#define PAGE1 ((volatile u16*)0x0600A000)
#define DMA3SAD (*(volatile u32*)0x040000D4)
#define DMA3DAD (*(volatile u32*)0x040000D8)
#define DMA3CNT (*(volatile u32*)0x040000DC)
#define WIDTH 2640
#define HEIGHT 1620
#define ORIGIN_Y -1460
static inline int max(int a,int b){return a>b?a:b;}
static inline int min(int a,int b){return a<b?a:b;}
static inline void dma16(const void*src,volatile void*dst,unsigned halfwords){
 if(!halfwords)return;
 DMA3SAD=(u32)src;DMA3DAD=(u32)dst;DMA3CNT=0x80000000|halfwords;
}
static inline void pixel(volatile u16*row,int x,u8 p){
 unsigned j=x>>1;u16 v=row[j];
 row[j]=(x&1)?((v&255)|(p<<8)):((v&0xff00)|p);
}
extern const u8 opening_tree_data[],opening_tree_runs[],bridge_tree_data[],bridge_tree_runs[];
extern const u16 opening_tree_offsets[],bridge_tree_offsets[];
static inline void draw_source_tree(volatile u16*dst,const u8*data,const u16*offs,const u8*runs,int w,int h,int x,int y,int phase){
 if(x>=240||x+w<=0||y>=160||y+h<=0)return;
 int y0=max(0,-y),y1=min(h,160-y),x0=max(0,-x),x1=min(w,240-x);
 for(int j=y0;j<y1;j++){
  volatile u16*row=dst+(y+j)*120;
  const u8*src=data+(phase*h+j)*w;
  const u16*o=offs+phase*h+j;
  for(unsigned k=o[0];k<o[1];k++){
   int l=max((int)runs[k*2],x0),r=min((int)runs[k*2+1],x1);
   if(l>=r)continue;
   if((x+l)&1){pixel(row,x+l,src[l]);l++;}
   if((x+r)&1){r--;pixel(row,x+r,src[r]);}
   if(r>l)dma16(src+l,row+(x+l)/2,(r-l)/2);
  }
 }
}
void bridge_init(void){dma16(bridge_palette,BGPAL,256);}
__attribute__((section(".iwram"),long_call,noinline)) void bridge_draw(int cx,int cy,int front,unsigned frames){
 // Render into a *hidden* page. Even-aligned camera enables row DMA.
 volatile u16*dst=front?PAGE0:PAGE1;
 cx&=~1;
 // Lossless source sky; the two aligned panorama strips share repeated pixels.
 unsigned phase=((cx/2+frames/2+278u)%312u)/2;
 int by=max(0,min(64,60+cy/16));
 /* Exact source phase strips: two parity panoramas preserve word-aligned
  * reads at every phase, with the original 224-row vertical window. */
 const u8*sky=bridge_bg+(phase&1)*224*548+by*548+(phase>>1)*4;
 volatile u16*sky_row=dst;
 for(int y=0;y<160;y++){
  DMA3SAD=(u32)sky;DMA3DAD=(u32)sky_row;DMA3CNT=0x84000000|60;
  sky+=548;sky_row+=120;
 }
 // Lower-altitude source mountain/volcano visible behind the opening
 // bridge, first ladder and summit. The actual source plume/rock pixels
 // were registered across eight exposures (124–139.5 seconds).
 // Measured peak x ~145 - camera_x/4, y ~100 - camera_y/24.
 // Keep the high-altitude source strip separate; lower layer descends
 // naturally out of the viewport as the player reaches the skyway.
 int vmx=((cx/4+288)%352)&~1;
 int vmy=95+(-cy)/24+max(0,(-cy-800)/2);
 if(vmy<160){
  int p=vmx/2;
  for(int y=0;y<54&&vmy+y<160;y++){
   volatile u16*row=dst+(vmy+y)*120;
   const u8*src=volcano_repeat+y*704+vmx;
   const u16*o=volcano_offsets+p*54+y;
   for(unsigned j=o[0];j<o[1];j++){
    int l=volcano_runs[j*2],r=volcano_runs[j*2+1];
    if(l&1){pixel(row,l,src[l]);l++;}if(r&1){r--;pixel(row,r,src[r]);}
    if(r>l)dma16(src+l,row+l/2,(r-l)/2);
   }
  }
 }
 // Distinct original distant ridge/cloud strip, sourced from 270.5s.
 // Move it more slowly than the foreground; cloud pan continues behind it.
 if(cy<-850){
   int mx=((cx/2+48)%240)&~1,my=136+max(0,min(8,(-cy-931)/16));
   // Move the ridge upward from below the viewport, never exposing the
   // source crop's bottom edge. Only opaque stone/cloud spans are drawn.
   if(cy>-898)my=160-(-cy-850)/2;
   int p=mx/2;
   for(int y=0;y<24&&my+y<160;y++){
    volatile u16*row=dst+(my+y)*120;
    const u8*src=mountain_repeat+y*480+mx;
    const u16*o=mountain_offsets+p*24+y;
    for(unsigned j=o[0];j<o[1];j++){
      int l=mountain_runs[j*2],r=mountain_runs[j*2+1];
      if(l&1){pixel(row,l,src[l]);l++;}if(r&1){r--;pixel(row,r,src[r]);}
      if(r>l)dma16(src+l,row+l/2,(r-l)/2);
    }
   }
 }
 for(int y=0;y<160;y++){
  volatile u16*row=dst+y*120;
  int wy=cy+y-ORIGIN_Y;
  if(wy<0||wy>=HEIGHT)continue;
  for(unsigned j=bridge_run_offsets[wy];j<bridge_run_offsets[wy+1];j++){
   const TerrainRun*run=&bridge_runs[j];
   int start=run->start;
   // Spans are sorted by world X, so no later span can enter the view.
   if(start>=cx+240)break;
   if(run->end<=cx)continue;
   int l=max(start,cx)-cx,r=min((int)run->end,cx+240)-cx;
   const u8*source=bridge_terrain+run->offset;
   int shift=cx-start;
   if(l&1){pixel(row,l,source[shift+l]);l++;}
   if(r&1){r--;pixel(row,r,source[shift+r]);}
   if(r>l){
    if(!(cx&3)){if(l&2){dma16(source+(shift+l),row+l/2,1);l+=2;}if(r&2){r-=2;dma16(source+(shift+r),row+r/2,1);}
      if(r>l){DMA3SAD=(u32)(source+(shift+l));DMA3DAD=(u32)(row+l/2);DMA3CNT=0x84000000|((r-l)/4);}}
    else dma16(source+(shift+l),row+l/2,(r-l)/2);
   }
  }
 }
 // Source conifers sway in place; the underlying terrain's old static
 // crown was removed, so no duplicated leaf edges or hidden collision changes.
 draw_source_tree(dst,opening_tree_data,opening_tree_offsets,opening_tree_runs,48,72,-cx,60-cy,(frames/6)%10);
 draw_source_tree(dst,bridge_tree_data,bridge_tree_offsets,bridge_tree_runs,66,70,350-cx,-34-cy,(frames/8)%7);
}
extern const u8 bridge_ui_data[];
extern const u16 bridge_ui_offsets[],bridge_ui_runs[];
__attribute__((section(".iwram"),long_call,noinline)) void bridge_ui(int front,int layer){
 if(layer<0||layer>30)return;
 volatile u16*dst=front?PAGE0:PAGE1;
 const u8*data=bridge_ui_data+layer*38400;
 const u16*offs=bridge_ui_offsets+layer*161;
 for(int y=((layer==16||layer==25||layer==29||layer==30)?0:100);y<160;y++){
  volatile u16*row=dst+y*120;const u8*src=data+y*240;
  for(unsigned j=offs[y];j<offs[y+1];j++){
   int l=bridge_ui_runs[j*2],r=bridge_ui_runs[j*2+1];
   if(l&1){pixel(row,l,src[l]);l++;}if(r&1){r--;pixel(row,r,src[r]);}
   if(r>l)dma16(src+l,row+l/2,(r-l)/2);
  }
 }
}
extern const u8 thorn_data[],lever_off_data[],lever_on_data[];
static inline void world_prop(volatile u16*dst,const u8*data,int w,int h,int x,int y){
 int sx=max(0,-x),ex=min(w,240-x),sy=max(0,-y),ey=min(h,160-y);
 if(sx>=ex||sy>=ey)return;
 for(int j=sy;j<ey;j++){
  volatile u16*row=dst+(y+j)*120;
  const u8*p=data+j*w;
  for(int i=sx;i<ex;i++){u8 c=p[i];if(c)pixel(row,x+i,c);}
 }
}
__attribute__((section(".iwram"),long_call,noinline)) void bridge_puzzle(int cx,int cy,int front,int lever){
 volatile u16*dst=front?PAGE0:PAGE1;
 if(!lever)world_prop(dst,thorn_data,86,34,888-cx,-442-cy);
 world_prop(dst,lever?lever_on_data:lever_off_data,40,44,910-cx,-547-cy);
}

extern const u8 summit_down_data[],summit_up_data[],summit_gate_data[];
__attribute__((section(".iwram"),long_call,noinline)) void bridge_summit(int cx,int cy,int front,int closed){
 volatile u16*dst=front?PAGE0:PAGE1;
 world_prop(dst,closed?summit_down_data:summit_up_data,36,42,1526-cx,-641-cy);
 if(closed)world_prop(dst,summit_gate_data,24,65,1580-cx,-749-cy);
}
