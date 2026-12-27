"""Pack source volcano as transparent row spans, using existing BG palette.
The approximately 352-pixel repeat is a camera-registration inference,
not a recovered original hardware tile period."""
from pathlib import Path
import numpy as np
from PIL import Image
P=Path(__file__).parent;D=P/'bridge_data';a=np.asarray(Image.open(P/'assets/source-volcano-v27.png').convert('RGBA'));h,w=a.shape[:2];assert (h,w)==(54,190)
W=352
pal=np.fromfile(D/'palette.bin','<u2');rgb=np.stack([pal&31,pal>>5&31,pal>>10&31],1).astype(int)
r=a[:,:,:3].astype(int)>>3;d=np.sum((r[:,:,None,:]-rgb[None,None,1:208,:])**2,axis=3)
ix=np.argmin(d,axis=2).astype(np.uint8)+1
canvas=np.zeros((h,W),np.uint8);canvas[:,:w]=np.where(a[:,:,3]>0,ix,0)
(D/'volcano_repeat.bin').write_bytes(np.concatenate([canvas,canvas],axis=1).tobytes())
off=[0];runs=[]
for shift in range(0,W,2):
 m=np.roll(canvas>0,-shift,axis=1)
 for row in m:
  # View is 240 pixels. This avoids drawing beyond actual GBA viewport.
  cuts=np.flatnonzero(np.diff(np.r_[False,row[:240],False]))
  runs.extend(zip(cuts[::2],cuts[1::2]))
  off.append(len(runs))
assert len(runs)<65536
(D/'volcano_offsets.bin').write_bytes(np.array(off,'<u2').tobytes())
(D/'volcano_runs.bin').write_bytes(np.array(runs,np.uint8).tobytes())
print('source mountain visible cells',int((canvas>0).sum()),'phase-dependent spans',len(runs),'data bytes',h*W*2)
