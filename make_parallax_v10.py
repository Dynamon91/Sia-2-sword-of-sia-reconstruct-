"""Reconstruct a cyclic source-sampled sky/mountain layer and record motion
estimates. Exact original layer offsets are unavailable. Use source camera
measurements and repeated unobstructed pixels, not a stretched last column."""
from pathlib import Path
import numpy as np,json
from PIL import Image
from scipy import ndimage
P=Path(__file__).parent;A=P/'assets'
W=512;H=224
atlas=np.asarray(Image.open(A/'bridge-terrain.png').convert('RGBA'));origin=-960
# Samples from multiple camera passes; exclude recorder, UI, characters,
# dialogue and any registered foreground/bright sprite silhouettes.
sources=[(P.parent/'native-gba-v06'/'energy-frames',4530),(P.parent/'native-gba-v07'/'climb-frames',4884),(P/'checkpoint-frames',5625),(P/'summit-frames',6240),(P/'ridge-frames',6960)]
sumv=np.zeros((H,W,3),float);weight=np.zeros((H,W),float)
samples=[]
for folder,start in sources:
 if not (folder/'frames.npy').exists():continue
 frames=np.load(folder/'frames.npy',mmap_mode='r');rows=json.load(open(folder/'camera.json'))
 for i in range(0,min(len(rows),len(frames)),12):
  r=rows[i];t=r['frame']/30
  if 236<=t<=252.9 or 257<=t<=260.4 or 203.8<=t<=206.7 or 208.4<=t<=209.8 or 176.0<=t<=177.0:continue
  q=frames[i];cx,cy=r['x'],r['y'];v=q.astype(int);R,G,B=np.moveaxis(v,-1,0)
  # Subdued cool sky or natural gray/white clouds/mountains; exclude vivid
  # sprite colors, marker red, UI outlines, solid terrain.
  m=((B-R>12)&(B-G>=-3)&(G-R>0)&(R>44)&(B<239))|((v.min(2)>130)&(B-R>=-7)&(B-R<58)&(v.max(2)-v.min(2)<100))|((R>80)&(B>=R-2)&(B>=G)&(v.max(2)-v.min(2)<65))
  m[:16]=False;m[13:35,204:]=False;m[13:47,88:145]=False;m[132:,:55]=False;m[127:,210:]=False;m[50:154,40:110]=False
  sx0=max(0,-cx);sx1=min(240,atlas.shape[1]-cx);sy0=max(0,origin-cy);sy1=min(160,origin+atlas.shape[0]-cy)
  if sx1<=sx0 or sy1<=sy0:continue
  terrain=np.zeros((160,240),bool);terrain[sy0:sy1,sx0:sx1]=atlas[cy-origin+sy0:cy-origin+sy1,cx+sx0:cx+sx1,3]>0
  m &= ~ndimage.binary_dilation(terrain,iterations=3)
  # Motion estimate: nearby source comparisons give ~0.75 horizontal,
  # ~0.06 vertical and ~2px/sec on a stationary camera. Phase inferred.
  ox=(round(cx*.75)+round(t*2))%W;oy=60+round(cy/16)
  yy,xx=np.nonzero(m);qy=yy+oy;ok=(qy>=0)&(qy<H);yy=yy[ok];xx=xx[ok];qy=qy[ok];qx=(xx+ox)%W
  # Favor the largest open sky regions; many observations average video noise.
  w=np.where(yy<110,1.,1.4)
  np.add.at(sumv,(qy,qx),q[yy,xx]*w[:,None]);np.add.at(weight,(qy,qx),w)
  samples.append((q,yy,xx,qy,qx))
valid=weight>0;mean=sumv/np.maximum(weight[:,:,None],1)
# Actual observed source pixel closest to consensus, preserving GBA-like
# dither where complete. Only unobserved holes use nearby observed samples.
out=np.zeros((H,W,3),np.uint8);best=np.full((H,W),np.inf)
for q,yy,xx,qy,qx in samples:
 d=np.sum(abs(q[yy,xx].astype(float)-mean[qy,qx]),axis=1)
 mask=d<best[qy,qx];out[qy[mask],qx[mask]]=q[yy[mask],xx[mask]];best[qy[mask],qx[mask]]=d[mask]
# Wrap horizontal axis when filling holes and gently smooth seams only in
# unobserved data. Genuine source cloud/mountain colors are retained.
ext=np.concatenate([out,out,out],axis=1);extvalid=np.tile(valid,(1,3));idx=ndimage.distance_transform_edt(~extvalid,return_distances=False,return_indices=True)
filled=ext[tuple(idx)][:,W:2*W]
blur=ndimage.gaussian_filter(filled.astype(float),sigma=(2.0,2.0,0),mode=('nearest','wrap','nearest')).astype(np.uint8)
out[~valid]=blur[~valid]
# Cloud colors blend from multiple actual exposures in overlap regions,
# reducing lossy-video block seams without adding invented scenery.
out[valid]=np.clip(.75*mean[valid]+.25*out[valid],0,255).astype(np.uint8)
# Reduce hard sample discontinuities without introducing artwork: local
# source-medoid smoothing, with gentle cyclic seam blending.
smooth=ndimage.gaussian_filter(out.astype(float),sigma=(1.35,1.8,0),mode=('nearest','wrap','nearest'))
out=np.clip(smooth,0,255).astype(np.uint8)
# The outer strips were completely obscured by the recording crop. Use
# neighbouring actual exposed cloud texture, translated (never stretched).
# Blend only at their inferred seams.
top=out[23:46][::-1].copy();bottom=out[162:194][::-1].copy()
out[:23]=top
out[194:H]=bottom[:H-194]
for y in range(19,27):
 w=(y-19)/8
 if y<23:out[y]=(out[y]*(1-w)+out[23]*w).astype(np.uint8)
for y in range(194,201):
 w=(y-194)/7
 out[y]=(out[193]*(1-w)+out[y]*w).astype(np.uint8)
Image.fromarray(out).save(A/'source-parallax-panorama.png')
json.dump(dict(source_frames=len(samples),atlas=[W,H],observed_pixels=int(valid.sum()),total_pixels=W*H,horizontal_factor=.75,vertical_factor=1/16,cloud_drift_px_per_second=2,method='source-pixel medoid; nearby source colors fill unexposed pixels; phase and factors estimated, not recovered engine'),open(R if False else P/'ridge-frames'/'parallax-evidence.json','w'),indent=2)
print('source background samples',len(samples),'observed pixels',int(valid.sum()),'of',W*H)
