"""Pack 312-pixel source-observed sky with native GBA palette dither."""
from pathlib import Path
import numpy as np
from PIL import Image
P=Path(__file__).parent; A=P/'assets'; D=P/'bridge_data'
pal=np.fromfile(D/'palette.bin','<u2')
rgb=np.stack([pal&31,pal>>5&31,pal>>10&31],1).astype(float)*255/31
# Use only the original shared terrain/sky palette. Select the closest
# interpolated pair to each source color. Penalize widely separated pairs
# to keep a subtle native-pixel texture instead of conspicuous patterns.
src=np.asarray(Image.open(A/'source-parallax-panorama-v25.png').convert('RGB')).astype(float)
raw=(src[:,:240].astype(np.uint16)>>3).astype(float)*255/31
# Stable GBA 4x4 ordered dither, anchored to panorama coordinates so it
# scrolls with the clouds and does not flicker while Sia stands still.
bayer=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16
t=np.tile(bayer,(56,78))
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
b=dither(src); (D/'bg.bin').write_bytes(b[:,(np.arange(0,312,2)[:,None]+np.arange(240)[None,:])%312].transpose(1,0,2).copy().tobytes())
