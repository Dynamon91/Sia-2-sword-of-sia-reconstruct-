/* Two true scrolling source-registered layers. Source matte is generated
 * by near/full vs distant/half camera consistency and hand-checked contours.
 * The missing recording-header region is inferred from adjacent source pixels.
 */
extern const u16 bayou_scroll_palette[],bayou_scroll_runs[],bayou_scroll_offsets[];
extern const u32 bayou_dict[];
extern const u16 bayou_indices[];
extern void bayou_decode(const u16*,const u32*,volatile u16*) __attribute__((long_call));
extern const u8 bayou_tentacle_runs[],bayou_creature_runs[],bayou_heart_runs[],bayou_energy_runs[];
extern const u16 bayou_tentacle_offs[],bayou_creature_offs[],bayou_heart_offs[],bayou_energy_offs[];
extern const u8 bayou_far[],bayou_near[],bayou_tentacle[],bayou_creature[],bayou_water[],bayou_energy_hud[],bayou_heart_hud[];
extern const u8 bayou_whip_guard[],bayou_whip_guard_runs[],bayou_flying_creature[],bayou_flying_creature_runs[];
extern const u16 bayou_whip_guard_offs[],bayou_flying_creature_offs[];
extern const u8 bayou_ogre[],bayou_ogre_runs[],bayou_rock[],bayou_rock_runs[],bayou_skull_ui[],bayou_skull_ui_runs[],bayou_lily_two[];
extern const u16 bayou_ogre_offs[],bayou_rock_offs[],bayou_skull_ui_offs[];
extern const u8 bayou_life_labels[],bayou_life_labels_runs[];
extern const u16 bayou_life_labels_offs[];
extern const u8 bayou_green_guard[],bayou_green_guard_runs[],bayou_lily_three[];
extern const u16 bayou_green_guard_offs[];
extern const u8 bayou_bat_v35[],bayou_bat_v35_runs[],bayou_blue_v35[],bayou_blue_v35_runs[];
extern const u16 bayou_bat_v35_offs[],bayou_blue_v35_offs[];
extern const u8 bayou_lily_v35[],bayou_lily_v35_runs[];
extern const u16 bayou_lily_v35_offs[];
extern const u32 bayou_dict_v36[];
extern const u16 bayou_indices_v36[];
extern const u8 bayou_vertical_far_v37[];
extern const u8 bayou_vertical_near_v37[];
extern const u16 bayou_vertical_near_runs_v37[],bayou_vertical_near_offs_v37[];
extern const u8 bayou_upper_guard_v37[],bayou_upper_guard_v37_runs[];
extern const u16 bayou_upper_guard_v37_offs[];
extern const u8 bayou_ogre_ground_v36[],bayou_ogre_ground_v36_runs[],bayou_lily_v36[],bayou_lily_v36_runs[],bayou_raft_v36[],bayou_raft_v36_runs[];
extern const u16 bayou_ogre_ground_v36_offs[],bayou_lily_v36_offs[],bayou_raft_v36_offs[];
static inline void by_dma16(const void*src,volatile u16*dst,unsigned halfwords){
 if(halfwords){DMA3SAD=(u32)src;DMA3DAD=(u32)dst;DMA3CNT=0x80000000u|halfwords;}
}
static inline void by_pixel(volatile u16*row,int x,u8 p){const int j=x>>1;u16 v=row[j];row[j]=(x&1)?((v&255)|(p<<8)):((v&0xff00)|p);}
static inline void by_dma32(const void*src,volatile u32*dst,unsigned words){if(words){DMA3SAD=(u32)src;DMA3DAD=(u32)dst;DMA3CNT=0x84000000u|words;}}
static inline void by_span(volatile u16*row,const u8*src,int l,int r){
 if(l>=r)return;
 if(l&1){by_pixel(row,l,src[l]);l++;}
 if(r&1){r--;by_pixel(row,r,src[r]);}
 if(r<=l)return;
 if(l&2){by_dma16(src+l,row+l/2,1);l+=2;}
 if(r&2){r-=2;by_dma16(src+r,row+r/2,1);}
 if(r>l)by_dma32(src+l,(volatile u32*)(row+l/2),(r-l)/4);
}
// Copy an opaque run with aligned 16/32-bit stores on Mode4 VRAM.
// Preserve neighboring transparent pixels only at the two unpaired edges.
// The original per-pixel read-modify-write loop became too slow when
// the bridge guard, flying creature and stone thrower shared one view.
__attribute__((always_inline)) static inline void by_copy_run(volatile u16*row,const u8*in,int x,int a,int z){
 if(a>=z)return;
 if((x+a)&1){by_pixel(row,x+a,in[a]);a++;}
 if(a>=z)return;
 if(((u32)(in+a)&1u)==0){
  if(((u32)(in+a)&3u)==((u32)(x+a)&3u)){
   if((x+a)&2 && a+1<z){row[(x+a)>>1]=*(const u16*)(in+a);a+=2;}
   for(;a+3<z;a+=4)*(volatile u32*)(row+((x+a)>>1))=*(const u32*)(in+a);
  }
  for(;a+1<z;a+=2)row[(x+a)>>1]=*(const u16*)(in+a);
 }else{
  for(;a+1<z;a+=2)row[(x+a)>>1]=(u16)in[a]|((u16)in[a+1]<<8);
 }
 if(a<z)by_pixel(row,x+a,in[a]);
}
// Both source water and second-lily rectangles are entirely opaque.
__attribute__((section(".iwram"),noinline,long_call)) static void by_overlay(volatile u16*dst,const u8*src,int w,int h,int x,int y){
 int l=clamp(-x,0,w),r=clamp(240-x,0,w),u=clamp(-y,0,h),b=clamp(160-y,0,h);
 if(l>=r||u>=b)return;
 for(int j=u;j<b;j++)by_copy_run(dst+(y+j)*120,src+j*w,x,l,r);
}
__attribute__((section(".iwram"),noinline,long_call)) static void by_sparse(volatile u16*dst,const u8*src,const u8*runs,const u16*offs,int w,int h,int pose,int x,int y){
 int l=clamp(-x,0,w),r=clamp(240-x,0,w),u=clamp(-y,0,h),b=clamp(160-y,0,h);
 if(l>=r||u>=b)return;
 src+=pose*w*h;offs+=pose*(h+1);
 for(int j=u;j<b;j++){
  volatile u16*row=dst+(y+j)*120;const u8*in=src+j*w;
  for(unsigned k=offs[j];k<offs[j+1];k++){
   int a=clamp(runs[k*2],l,r),z=clamp(runs[k*2+1],l,r);
   by_copy_run(row,in,x,a,z);
  }
 }
}
// The crowded boat viewport has several source spans at once. For
// lengthier aligned opaque runs, use DMA rather than repeated cart
// reads in C. Unaligned and short spans retain the exact old copier.
__attribute__((section(".iwram"),noinline,long_call))
static void by_sparse_fast(volatile u16*dst,const u8*src,const u8*runs,const u16*offs,int w,int h,int pose,int x,int y){
 int l=clamp(-x,0,w),r=clamp(240-x,0,w),u=clamp(-y,0,h),b=clamp(160-y,0,h);
 if(l>=r||u>=b)return;
 src+=pose*w*h;offs+=pose*(h+1);
 for(int j=u;j<b;j++){
  volatile u16*row=dst+(y+j)*120;const u8*in=src+j*w;
  for(unsigned k=offs[j];k<offs[j+1];k++){
   int a=clamp(runs[k*2],l,r),z=clamp(runs[k*2+1],l,r);
   if(z-a<14||(((u32)(in+a)^(u32)(x+a))&1)){by_copy_run(row,in,x,a,z);continue;}
   if((x+a)&1){by_pixel(row,x+a,in[a]);a++;}
   if((x+z)&1){z--;by_pixel(row,x+z,in[z]);}
   if(z-a>=12)by_dma16(in+a,row+((x+a)>>1),(z-a)/2);
   else by_copy_run(row,in,x,a,z);
  }
 }
}
// A compact raw source far atlas supports exact X/Y independently.
// Aligned row DMA is faster than a separate block decode and cheaper
// in cartridge bytes than an X-by-Y page grid.
// The local near atlas is 4px-aligned in X and row stride. Use
// immediate DMA for long opaque spans (especially water/fog rows),
// preserving two short unaligned ends with paired CPU writes.
__attribute__((always_inline)) static inline void by_vertical_span(volatile u16*row,const u8*src,int sx,int l,int r){
 if(l>=r)return;
 int a=(l+3)&~3,b=r&~3;
 if(b-a>=16){
  by_copy_run(row,src,-sx,l,a);by_dma32(src+a,(volatile u32*)(row+(a-sx)/2),(b-a)/4);by_copy_run(row,src,-sx,b,r);
 }else by_copy_run(row,src,-sx,l,r);
}
__attribute__((section(".iwram"),noinline,long_call))
static void by_vertical_scene(int cx,int cy,volatile u16*dst){
 volatile u16*tm=(volatile u16*)0x04000104;volatile u32*q=(volatile u32*)0x02000480;u16 ts=tm[0];
 int fy=(cy*2)/3+72,fx=cx/2-740;
 // Do not decode/draw far rows covered by the fully opaque near-water
 // plane. Source far atlas is 316 pixels wide, aligned to words.
 int height=clamp(105-cy,0,160);
 for(int y=0;y<height;y++){
  const u8*src=bayou_vertical_far_v37+(fy+y)*316+fx;
  if(fx&2)by_dma16(src,dst+y*120,120);
  else by_dma32(src,(volatile u32*)(dst+y*120),60);
 }
 // Render actual transparent foreground over independently registered
 // distant forest. This is a local world atlas, not video playback.
 q[108]=(u16)(tm[0]-ts);ts=tm[0];
 int row0=cy+104,sx=cx-1480;
 for(int y=0;y<160;y++){
  int row=row0+y;const u8*src=bayou_vertical_near_v37+row*392;
  volatile u16*out=dst+y*120;
  if(row>=209){by_dma32(src+sx,(volatile u32*)out,60);continue;}
  for(unsigned k=bayou_vertical_near_offs_v37[row];k<bayou_vertical_near_offs_v37[row+1];k++){
   int l=clamp(bayou_vertical_near_runs_v37[k*2],sx,sx+240),r=clamp(bayou_vertical_near_runs_v37[k*2+1],sx,sx+240);
   by_vertical_span(out,src,sx,l,r);
  }
 }
 q[109]=(u16)(tm[0]-ts);
}
extern const u8 bayou_vertical_far_v38[],bayou_vertical_near_v38[];
extern const u16 bayou_vertical_near_runs_v38[],bayou_vertical_near_offs_v38[];
__attribute__((section(".iwram"),noinline,long_call))
static void by_vertical_scene_v38(int cx,int cy,volatile u16*dst){
 volatile u16*tm=(volatile u16*)0x04000104;volatile u32*q=(volatile u32*)0x02000480;u16 ts=tm[0];
 int fy=(cy*2)/3+104,fx=cx/2-740;
 // Do not decode/draw far rows covered by the fully opaque near-water
 // plane. Source far atlas is 316 pixels wide, aligned to words.
 int height=clamp(105-cy,0,160);
 for(int y=0;y<height;y++){
  const u8*src=bayou_vertical_far_v38+(fy+y)*500+fx;
  if(fx&2)by_dma16(src,dst+y*120,120);
  else by_dma32(src,(volatile u32*)(dst+y*120),60);
 }
 // Render actual transparent foreground over independently registered
 // distant forest. This is a local world atlas, not video playback.
 q[108]=(u16)(tm[0]-ts);ts=tm[0];
 int row0=cy+152,sx=cx-1480;
 for(int y=0;y<160;y++){
  int row=row0+y;const u8*src=bayou_vertical_near_v38+row*760;
  volatile u16*out=dst+y*120;
  if(row>=257){by_dma32(src+sx,(volatile u32*)out,60);continue;}
  for(unsigned k=bayou_vertical_near_offs_v38[row];k<bayou_vertical_near_offs_v38[row+1];k++){
   int l=clamp(bayou_vertical_near_runs_v38[k*2],sx,sx+240),r=clamp(bayou_vertical_near_runs_v38[k*2+1],sx,sx+240);
   by_vertical_span(out,src,sx,l,r);
  }
 }
 q[109]=(u16)(tm[0]-ts);
}
extern const u8 bayou_vertical_far_v39[],bayou_vertical_near_v39[];
extern const u16 bayou_vertical_near_runs_v39[],bayou_vertical_near_offs_v39[];
__attribute__((section(".iwram"),noinline,long_call))
static void by_vertical_scene_v39(int cx,int cy,volatile u16*dst){
 volatile u16*tm=(volatile u16*)0x04000104;volatile u32*q=(volatile u32*)0x02000480;u16 ts=tm[0];
 int fy=(cy*2)/3+104,fx=cx/2-972;
 // Do not decode/draw far rows covered by the fully opaque near-water
 // plane. Only reachable v39 columns are stored; stride aligned to words.
 int height=clamp(105-cy,0,160);
 for(int y=0;y<height;y++){
  const u8*src=bayou_vertical_far_v39+(fy+y)*408+fx;
  if(fx&2)by_dma16(src,dst+y*120,120);
  else by_dma32(src,(volatile u32*)(dst+y*120),60);
 }
 // Render actual transparent foreground over independently registered
 // distant forest. This is a local world atlas, not video playback.
 q[108]=(u16)(tm[0]-ts);ts=tm[0];
 int row0=cy+152,sx=cx-1944;
 for(int y=0;y<160;y++){
  int row=row0+y;const u8*src=bayou_vertical_near_v39+row*576;
  volatile u16*out=dst+y*120;
  if(row>=257){by_dma32(src+sx,(volatile u32*)out,60);continue;}
  for(unsigned k=bayou_vertical_near_offs_v39[row];k<bayou_vertical_near_offs_v39[row+1];k++){
   int l=clamp(bayou_vertical_near_runs_v39[k*2],sx,sx+240),r=clamp(bayou_vertical_near_runs_v39[k*2+1],sx,sx+240);
   by_vertical_span(out,src,sx,l,r);
  }
 }
 q[109]=(u16)(tm[0]-ts);
}
extern const u8 bayou_vertical_far_v40[],bayou_vertical_near_v40[];
extern const u16 bayou_vertical_near_runs_v40[],bayou_vertical_near_offs_v40[];
__attribute__((section(".iwram"),noinline,long_call))
static void by_vertical_scene_v40(int cx,int cy,volatile u16*dst){
 volatile u16*tm=(volatile u16*)0x04000104;volatile u32*q=(volatile u32*)0x02000480;u16 ts=tm[0];
 int fy=(cy*2)/3+104,fx=cx/2-1112;
 // Do not decode/draw far rows covered by the fully opaque near-water
 // plane. Only reachable v39 columns are stored; stride aligned to words.
 int height=clamp(105-cy,0,160);
 for(int y=0;y<height;y++){
  const u8*src=bayou_vertical_far_v40+(fy+y)*400+fx;
  if(fx&2)by_dma16(src,dst+y*120,120);
  else by_dma32(src,(volatile u32*)(dst+y*120),60);
 }
 // Render actual transparent foreground over independently registered
 // distant forest. This is a local world atlas, not video playback.
 q[108]=(u16)(tm[0]-ts);ts=tm[0];
 int row0=cy+152,sx=cx-2224;
 for(int y=0;y<160;y++){
  int row=row0+y;const u8*src=bayou_vertical_near_v40+row*544;
  volatile u16*out=dst+y*120;
  if(row>=257){by_dma32(src+sx,(volatile u32*)out,60);continue;}
  for(unsigned k=bayou_vertical_near_offs_v40[row];k<bayou_vertical_near_offs_v40[row+1];k++){
   int l=clamp(bayou_vertical_near_runs_v40[k*2],sx,sx+240),r=clamp(bayou_vertical_near_runs_v40[k*2+1],sx,sx+240);
   by_vertical_span(out,src,sx,l,r);
  }
 }
 q[109]=(u16)(tm[0]-ts);
}
extern const u8 bayou_vertical_far_v41[],bayou_vertical_near_v41[],bayou_boats_v41[],bayou_boats_v41_runs[];
extern const u16 bayou_vertical_near_runs_v41[],bayou_vertical_near_offs_v41[],bayou_boats_v41_offs[];
__attribute__((section(".iwram"),noinline,long_call))
static void by_vertical_scene_v41(int cx,int cy,volatile u16*dst){
 volatile u16*tm=(volatile u16*)0x04000104;volatile u32*q=(volatile u32*)0x02000480;u16 ts=tm[0];
 int fy=(cy*2)/3+48,fx=cx/2-1262;
 // Do not decode/draw far rows covered by the fully opaque near-water
 // plane. Only reachable v39 columns are stored; stride aligned to words.
 int height=clamp(105-cy,0,160);
 for(int y=0;y<height;y++){
  const u8*src=bayou_vertical_far_v41+(fy+y)*480+fx;
  if(fx&2)by_dma16(src,dst+y*120,120);
  else by_dma32(src,(volatile u32*)(dst+y*120),60);
 }
 // Render actual transparent foreground over independently registered
 // distant forest. This is a local world atlas, not video playback.
 q[108]=(u16)(tm[0]-ts);ts=tm[0];
 int row0=cy+64,sx=cx-2524;
 for(int y=0;y<160;y++){
  int row=row0+y;const u8*src=bayou_vertical_near_v41+row*704;
  volatile u16*out=dst+y*120;
  if(row>=169){by_dma32(src+sx,(volatile u32*)out,60);continue;}
  for(unsigned k=bayou_vertical_near_offs_v41[row];k<bayou_vertical_near_offs_v41[row+1];k++){
   int l=clamp(bayou_vertical_near_runs_v41[k*2],sx,sx+240),r=clamp(bayou_vertical_near_runs_v41[k*2+1],sx,sx+240);
   by_vertical_span(out,src,sx,l,r);
  }
 }
 q[109]=(u16)(tm[0]-ts);
}
extern const u8 bayou_vertical_far_v42[],bayou_vertical_near_v42[],bayou_lily_v42[],bayou_lily_v42_runs[];
extern const u16 bayou_lily_v42_offs[];
extern const u16 bayou_vertical_near_runs_v42[],bayou_vertical_near_offs_v42[];
extern const u8 bayou_vertical_far_v43[],bayou_vertical_near_v43[],bayou_lily_v42_runs[];
extern const u16 bayou_vertical_near_runs_v43[],bayou_vertical_near_offs_v43[];
extern const u8 bayou_vertical_far_v44[],bayou_vertical_far_v44_shift2[],bayou_vertical_near_v44[];
extern const u16 bayou_vertical_near_runs_v44[],bayou_vertical_near_offs_v44[];
// These three source banks share identical coordinate conventions. A
// single IWRAM renderer keeps the native stack clear of code, unlike
// cloning another multi-kilobyte inlined copier for every new bank.
extern const u8 bayou_vertical_far_v45[],bayou_vertical_far_v45_shift2[],bayou_vertical_near_v45[];
extern const u16 bayou_vertical_near_runs_v45[],bayou_vertical_near_offs_v45[];
typedef struct {const u8*far,*shift,*near;const u16*runs,*offs;int fx,sx,fw,nw,opaque;} BayouBank;
static const BayouBank by_bank42={bayou_vertical_far_v42,0,bayou_vertical_near_v42,bayou_vertical_near_runs_v42,bayou_vertical_near_offs_v42,1492,2984,392,504,105};
static const BayouBank by_bank43={bayou_vertical_far_v43,0,bayou_vertical_near_v43,bayou_vertical_near_runs_v43,bayou_vertical_near_offs_v43,1624,3248,448,648,126};
static const BayouBank by_bank44={bayou_vertical_far_v44,bayou_vertical_far_v44_shift2,bayou_vertical_near_v44,bayou_vertical_near_runs_v44,bayou_vertical_near_offs_v44,1826,3652,544,848,137};
static const BayouBank by_bank45={bayou_vertical_far_v45,bayou_vertical_far_v45_shift2,bayou_vertical_near_v45,bayou_vertical_near_runs_v45,bayou_vertical_near_offs_v45,2128,4256,424,608,126};
__attribute__((section(".iwram"),noinline,noclone,long_call))
static void by_vertical_scene_bank(int cx,int cy,volatile u16*dst,const BayouBank*b){
 volatile u16*tm=(volatile u16*)0x04000104;volatile u32*q=(volatile u32*)0x02000480;u16 ts=tm[0];
 int fy=(cy*2)/3+48,fx=cx/2-b->fx,sx=cx-b->sx,row0=cy+64,fw=b->fw,nw=b->nw,opaque=b->opaque;
 const u8*f=b->far;int half=fx&2;
 if(half&&b->shift){f=b->shift;fx-=2;half=0;}
 const u8*fr=f+fy*fw+fx;
 int height=clamp(opaque-cy,0,160);
 if(half){for(int y=0;y<height;y++,fr+=fw)by_dma16(fr,dst+y*120,120);}
 else {for(int y=0;y<height;y++,fr+=fw)by_dma32(fr,(volatile u32*)(dst+y*120),60);}
 q[108]=(u16)(tm[0]-ts);ts=tm[0];
 const u8*src=b->near+row0*nw;const u16*runs=b->runs,*offs=b->offs+row0;
 for(int y=0;y<160;y++,src+=nw){
  volatile u16*out=dst+y*120;
  if(row0+y>=opaque+64){by_dma32(src+sx,(volatile u32*)out,60);continue;}
  for(unsigned k=offs[y];k<offs[y+1];k++){
   int l=runs[k*2],r=runs[k*2+1];if(r<=sx)continue;if(l>=sx+240)break;
   if(l<sx)l=sx;
   if(r>sx+240)r=sx+240;
   by_vertical_span(out,src,sx,l,r);
  }
 }
 q[109]=(u16)(tm[0]-ts);
}
__attribute__((section(".iwram"),long_call,noinline))
static void bayou_draw(int cx,int cy,int front,unsigned t,int tent_pose,int creature_pose,int creature_dx,int energy,int guard_pose,int fly_pose,int fly_x,int fly_y,int ogre_pose,int rock_x,int rock_y,int skull_age,int lives_label,int green_pose,int green_x,int ogre2_pose,int rock2_x,int rock2_y,int raft1_pose,int raft1_x,int raft2_pose,int raft2_x,int bat_pose,int bat_x,int bat_y,int blue_pose,int ogre3_pose,int rock3_x,int rock3_y,int ogre3_x,int raft_left,int high_guard_pose){
 volatile u16*dst=VRAM+(front?0x5000:0);
 // Camera-indexed scenery, not timeline footage. Exact 8-row x 4-pixel
 // block dictionary restores the same source palette indices directly
 // into the hidden page. The independent camera phases remain unchanged.
 if(cx>4252)by_vertical_scene_bank(cx,clamp(cy,-56,0),dst,&by_bank45);
 else if(cx>3648)by_vertical_scene_bank(cx,clamp(cy,-56,0),dst,&by_bank44);
 else if(cx>3244)by_vertical_scene_bank(cx,clamp(cy,-56,0),dst,&by_bank43);
 else if(cx>2980)by_vertical_scene_bank(cx,clamp(cy,-56,0),dst,&by_bank42);
 else if(cx>2520)by_vertical_scene_v41(cx,clamp(cy,-56,0),dst);
 else if(cx>2220)by_vertical_scene_v40(cx,cy,dst);
 else if(cx>1940)by_vertical_scene_v39(cx,cy,dst);
 else if(cx>1628||cy<-96)by_vertical_scene_v38(cx,cy,dst);
 else if(cy<0&&cx>=1480)by_vertical_scene(cx,cy,dst);
 else if(cx<=1216)bayou_decode(bayou_indices+(cx/4)*1200,bayou_dict,dst);
 else bayou_decode(bayou_indices_v36+((cx-1220)/4)*1200,bayou_dict_v36,dst);
 // Source water changes independently of camera and controller. Draw only
 // inside the observed empty-water gap, never over a platform.
 const u8*water=bayou_water+((t/8)&3)*27*36;
 int wx=136-cx; // even source/destination alignment for actual water rectangle
 if(cy==0&&wx>=0&&wx+36<=240){
  for(int j=0;j<27;j++)by_dma32(water+j*36,(volatile u32*)(dst+(133+j)*120+wx/2),9);
 }else by_overlay(dst,water,36,27,wx,133-cy);
 // Four source lily phases are world-registered and independent of
 // the camera. Collision stays at its observed contact height.
 const u8*lily=bayou_lily_two+((t/10)&3)*28*60;
 int lx=664-cx;
 if(cy==0&&lx>=0&&lx+60<=240){for(int j=0;j<28;j++)by_dma32(lily+j*60,(volatile u32*)(dst+(132+j)*120+lx/2),15);}
 else if(lx<240&&lx+60>0)by_overlay(dst,lily,60,28,lx,132-cy);
 const u8*lily3=bayou_lily_three+((t/10)&3)*28*56;
 int lx3=1076-cx;
 if(cx>936)by_sparse(dst,bayou_lily_v35,bayou_lily_v35_runs,bayou_lily_v35_offs,56,28,(t/10)&3,lx3,132-cy);
 else if(cy==0&&lx3>=0&&lx3+56<=240){for(int j=0;j<28;j++)by_dma32(lily3+j*56,(volatile u32*)(dst+(132+j)*120+lx3/2),14);}
 else if(lx3<240&&lx3+56>0)by_overlay(dst,lily3,56,28,lx3,132-cy);
 // Actual fourth lily and drifting source raft, independently moving
 // over original source water. Old camera bank unchanged.
 if(cx>1216){
  by_sparse(dst,bayou_lily_v36,bayou_lily_v36_runs,bayou_lily_v36_offs,60,28,(t/10)&3,1548-cx,132-cy);
  by_sparse(dst,bayou_raft_v36,bayou_raft_v36_runs,bayou_raft_v36_offs,48,20,(t/12)%3,raft_left-cx,140-cy);
 }
 if(tent_pose>=0)by_sparse(dst,bayou_tentacle,bayou_tentacle_runs,bayou_tentacle_offs,65,80,tent_pose,376-cx,76-cy);
 if(creature_pose>=0)by_sparse(dst,bayou_creature,bayou_creature_runs,bayou_creature_offs,44,49,creature_pose,435+creature_dx-cx,110-cy);
 if(guard_pose>=0)by_sparse(dst,bayou_whip_guard,bayou_whip_guard_runs,bayou_whip_guard_offs,84,80,guard_pose,560-52-cx,149-69-cy);
 if(fly_pose>=0)by_sparse(dst,bayou_flying_creature,bayou_flying_creature_runs,bayou_flying_creature_offs,72,72,fly_pose,fly_x-36-cx,fly_y-33-cy);
 if(ogre_pose>=0)by_sparse(dst,bayou_ogre,bayou_ogre_runs,bayou_ogre_offs,72,70,ogre_pose,686-36-cx,44-60-cy);
 if(rock_x>=0)by_sparse(dst,bayou_rock,bayou_rock_runs,bayou_rock_offs,13,13,0,rock_x-6-cx,rock_y-6-cy);
 if(green_pose>=0)by_sparse(dst,bayou_green_guard,bayou_green_guard_runs,bayou_green_guard_offs,88,64,green_pose,green_x-44-cx,150-59-cy);
 if(ogre2_pose>=0)by_sparse(dst,bayou_ogre,bayou_ogre_runs,bayou_ogre_offs,72,70,ogre2_pose,1050-36-cx,44-60-cy);
 if(rock2_x>=0)by_sparse(dst,bayou_rock,bayou_rock_runs,bayou_rock_offs,13,13,0,rock2_x-6-cx,rock2_y-6-cy);
 if(raft1_pose>=0)by_sparse(dst,bayou_green_guard,bayou_green_guard_runs,bayou_green_guard_offs,88,64,raft1_pose,raft1_x-44-cx,150-59-cy);
 if(raft2_pose>=0)by_sparse(dst,bayou_green_guard,bayou_green_guard_runs,bayou_green_guard_offs,88,64,raft2_pose,raft2_x-44-cx,150-59-cy);
 if(bat_pose>=0)by_sparse(dst,bayou_bat_v35,bayou_bat_v35_runs,bayou_bat_v35_offs,72,60,bat_pose,bat_x-36-cx,bat_y-51-cy);
 if(blue_pose>=0)by_sparse(dst,bayou_blue_v35,bayou_blue_v35_runs,bayou_blue_v35_offs,18,18,blue_pose,1325-9-cx,115-9-cy);
 if(ogre3_pose>=0)by_sparse(dst,bayou_ogre_ground_v36,bayou_ogre_ground_v36_runs,bayou_ogre_ground_v36_offs,72,70,ogre3_pose,ogre3_x-36-cx,150-60-cy);
 if(high_guard_pose>=0)by_sparse(dst,bayou_upper_guard_v37,bayou_upper_guard_v37_runs,bayou_upper_guard_v37_offs,104,80,high_guard_pose,1662-52-cx,51-69-cy);
 if(rock3_x>=0)by_sparse(dst,bayou_rock,bayou_rock_runs,bayou_rock_offs,13,13,0,rock3_x-6-cx,rock3_y-6-cy);
 if(skull_age)by_sparse(dst,bayou_skull_ui,bayou_skull_ui_runs,bayou_skull_ui_offs,37,32,0,196,13);
 if(lives_label>=0)by_sparse(dst,bayou_life_labels,bayou_life_labels_runs,bayou_life_labels_offs,47,11,clamp(lives_label,0,3),4,5);
 if(energy)by_sparse(dst,bayou_energy_hud,bayou_energy_runs,bayou_energy_offs,44,27,0,2,130);
}
