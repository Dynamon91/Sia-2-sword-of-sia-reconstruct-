"""Check the exact sparse-native asset ABI before ever rendering a pose."""
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent.parent/'level3_data'
for name,w,h,poses,dt in [('near',320,500,1,'<u2'),('nestbird',64,64,3,'u1')]:
 a=np.fromfile(P/f'mountain_{name}.bin',np.uint8).reshape(poses,h,w)
 r=np.fromfile(P/f'mountain_{name}_runs.bin',dt).reshape(-1,2)
 o=np.fromfile(P/f'mountain_{name}_offs.bin','<u2').reshape(poses,h+1)
 assert int(o[0,0])==0 and int(o[-1,-1])==len(r)
 for z in range(poses):
  assert np.all(o[z,1:]>=o[z,:-1])
  if z:assert o[z,0]==o[z-1,-1]
  for y in range(h):
   q=np.zeros(w,bool)
   for l,b in r[o[z,y]:o[z,y+1]]:
    assert 0<=l<b<=w
    q[l:b]=True
   assert np.array_equal(q,a[z,y]!=0),(name,z,y)
 print('PASS:',name,poses*h,'source rows, every sparse run exact and bounded')
assert (P/'mountain_far.bin').stat().st_size==320*240
assert (P/'mountain_palette.bin').stat().st_size==512
assert (P/'mountain_map.bin').stat().st_size==240*160*2
assert (P/'mountain_dialogues.bin').stat().st_size==4*240*160*2
for name,n in [('world',24576),('map',77005),('bgm',65536)]:
 b=(P/f'mountain_{name}_audio.bin').read_bytes()
 assert len(b)>=n+64 and len(b)%4==0 and not any(b[n:])
print('PASS: native map, four source dialogue pages, source PCM lengths and DMA padding')
