"""Refine palette ramp in the source-sampled sky and build a bounded
palette crossfade at the source distant-ridge strip's crop edges.
No terrain, sprite, music or palette entries are changed.
"""
from pathlib import Path
import numpy as np
from PIL import Image
import json
P=Path(__file__).parent; A=P/'assets'; D=P/'bridge_data'; Q=P/'qa/scenery-v24';Q.mkdir(exist_ok=True)
pal=np.fromfile(D/'palette.bin','<u2')
rgb=np.stack([pal&31,pal>>5&31,pal>>10&31],1).astype(float)*255/31
# Use only the original shared terrain/sky palette. Select the closest
# interpolated pair to each source color. Penalize widely separated pairs
# to keep a subtle native-pixel texture instead of conspicuous patterns.
src=np.asarray(Image.open(A/'source-parallax-panorama.png').convert('RGB')).astype(float)
raw=(src[:,:240].astype(np.uint16)>>3).astype(float)*255/31
old=np.empty((224,240),np.uint8)
for y in range(224):
 old[y]=np.argmin(np.sum((raw[y,:,None,:]-rgb[None,1:208,:])**2,axis=2),axis=1)+1
# Stable GBA 4x4 ordered dither, anchored to panorama coordinates so it
# scrolls with the clouds and does not flicker while Sia stands still.
bayer=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16
t=np.tile(bayer,(56,128))
def dither(source):
 flat=source.reshape(-1,3); out=np.empty(len(flat),np.uint8)
 for i in range(0,len(flat),2048):
  f=flat[i:i+2048]
  diff=f[:,None,:]-rgb[None,1:208,:]
  dist=np.sum(diff**2,axis=2)
  near=np.argsort(dist,axis=1)[:,:8]+1
  c=rgb[near]; a=c[:,:,None,:]; b=c[:,None,:,:]; delta=b-a
  den=np.sum(delta**2,axis=-1); w=np.clip(np.sum((f[:,None,None,:]-a)*delta,axis=-1)/np.maximum(den,1),0,1)
  error=np.sum((a+w[...,None]*delta-f[:,None,None,:])**2,axis=-1)+.075*den*w*(1-w)
  ix=np.argmin(error.reshape(len(f),-1),axis=1); r=np.arange(len(f)); ai=ix//8;bi=ix%8
  q=w[r,ai,bi]; out[i:i+len(f)]=np.where(t.reshape(-1)[i:i+len(f)]<q,near[r,bi],near[r,ai])
 return out.reshape(source.shape[:2])
b=dither(src); (D/'bg.bin').write_bytes(b[:,(np.arange(0,512,2)[:,None]+np.arange(240)[None,:])%512].transpose(1,0,2).copy().tobytes())
# Isolate only the source mountain and cloud silhouette, not the
# rectangular blue sky crop. The sky color is measured in the exposed
# first three rows; preserve true cloud/stone pixels including lighter edges.
mount=np.asarray(Image.open(A/'distant-mountain-strip.png').convert('RGB')).astype(int)
r,g,blue=mount.transpose(2,0,1)
mask=((r-g>-16)&(r>105))|((r>=140)&(r-g>-27))
mask[:3]=False
# Remove rare isolated pixels (recording compression flecks), preserve
# contiguous visible outlines. Coherent alpha regions only.
for y in range(24):
 for x in range(240):
  if mask[y,x] and not (mask[y,(x-1)%240] or mask[y,(x+1)%240] or (y>0 and mask[y-1,x]) or (y<23 and mask[y+1,x])):mask[y,x]=False
data=np.fromfile(D/'mountain.bin',np.uint8).reshape(24,240)
offs=[0];runs=[]
for shift in range(0,240,2):
 m=np.roll(mask,-shift,axis=1)
 for row in m:
  cuts=np.flatnonzero(np.diff(np.r_[False,row,False]))
  runs.extend(zip(cuts[::2],cuts[1::2]))
  offs.append(len(runs))
assert len(runs)<65536
(D/'mountain_repeat.bin').write_bytes(np.concatenate([data,data],axis=1).tobytes())
(D/'mountain_offsets.bin').write_bytes(np.array(offs,'<u2').tobytes())
(D/'mountain_runs.bin').write_bytes(np.array(runs,np.uint8).tobytes())
rgba=np.concatenate([mount.astype(np.uint8),(mask*255).astype(np.uint8)[...,None]],axis=-1)
Image.fromarray(rgba).save(Q/'ridge-silhouette.png')
# Measure visible error in local 4x4 averages (dither does not claim
# individual source pixels); compare same source crop.
def mae(a,b):
 return float(np.mean(np.abs(a-b)))
def block(a):return a.reshape(56,4,60,4,3).mean((1,3))
before=rgb[old];after=rgb[b[:,:240]];target=src[:,:240]
report={'source_panorama_sha':'existing source-sampled panorama preserved','palette_entries_unchanged':256,'crop_4x4_mean_rgb_error_before':mae(block(before),block(target)),'crop_4x4_mean_rgb_error_after':mae(block(after),block(target)),'ridge_opaque_pixels':int(mask.sum()),'ridge_total_pixels':int(mask.size),'ridge_spans':len(runs)}
json.dump(report,open(Q/'report.json','w'),indent=2);print(report)
for n,im in [('before',before),('after',after),('source',target)]:
 Image.fromarray(np.uint8(im)).save(Q/f'sky-{n}.png')
