"""Pack actual source foliage cels into clipped native background spans."""
from pathlib import Path
import numpy as np
from PIL import Image
P=Path(__file__).parent;D=P/'bridge_data';pal=np.fromfile(D/'palette.bin','<u2');rgb=np.stack([pal&31,pal>>5&31,pal>>10&31],1).astype(int)
for name,n,w,h in [('opening',10,48,72),('bridge',7,66,70)]:
 arr=[];offs=[0];runs=[]
 for p in range(n):
  a=np.asarray(Image.open(P/'assets'/f'{name}-tree-v27-{p}.png').convert('RGBA'));assert a.shape==(h,w,4)
  r=a[:,:,:3].astype(int)>>3;d=np.sum((r[:,:,None,:]-rgb[None,None,1:208,:])**2,axis=3)
  ix=np.argmin(d,axis=2).astype(np.uint8)+1;ix[a[:,:,3]==0]=0
  arr.append(ix)
  for row in ix:
   cuts=np.flatnonzero(np.diff(np.r_[False,row>0,False]));runs.extend(zip(cuts[::2],cuts[1::2]));offs.append(len(runs))
 (D/f'{name}_tree_data.bin').write_bytes(np.array(arr,np.uint8).tobytes());(D/f'{name}_tree_offsets.bin').write_bytes(np.array(offs,'<u2').tobytes());(D/f'{name}_tree_runs.bin').write_bytes(np.array(runs,np.uint8).tobytes())
 print(name,len(runs),n,'source cels')
