"""Pack exact visible foreground pixels of each source dialogue layer into
4bpp hardware OBJ-window tiles. No added color nor replacement graphics."""
from pathlib import Path
import numpy as np
P=Path(__file__).parent
a=np.fromfile(P/'bridge_data/ui_data.bin',np.uint8).reshape(31,160,240)
layers=[*range(5),*range(12,16),*range(17,25),*range(26,29)]
assert len(layers)==20
out=['/* Exact opaque masks of bridge_ui_data. 32x32 actual OBJ-window sprites; pseudo pose dimensions describe 512-byte data for existing residency code. */']
tables=[]
for layer in layers:
 names=[]
 for y in range(96,160,32):
  for x in range(0,240,32):
   z=np.zeros((32,32),np.uint8); s=a[layer,y:y+32,x:x+32]>0;z[:s.shape[0],:s.shape[1]]=s
   if not z.any():names.append('0');continue
   n=f'dlg_{layer}_{x}_{y}';packed=[]
   for ty in range(0,32,8):
    for tx in range(0,32,8):
     p=z[ty:ty+8,tx:tx+8];packed.extend((p[:,0::2]|(p[:,1::2]<<4)).ravel().tolist())
   vals=np.frombuffer(bytes(packed),'<u4')
   out.append(f'static const unsigned int {n}_data[128]={{'+','.join(str(v) for v in vals)+'};')
   out.append(f'static const ObjPose {n}={{{n}_data,32,16,0,2,0,0,0,0,32,32}};')
   names.append('&'+n)
 tables.append(' {'+','.join(names)+'}')
out.append('static const ObjPose *const dialogue_windows[20][16]={\n'+',\n'.join(tables)+'};')
(P/'src/dialogue_windows.h').write_text('\n'.join(out)+'\n')
