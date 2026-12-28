"""Lossless repacking of 156 exact Level 1 sky phases into two aligned strips.
Every 240x224 original phase must decode byte-for-byte before writing.
"""
from pathlib import Path
import numpy as np,hashlib
P=Path(__file__).resolve().parents[1]
a=np.fromfile(P/'bridge_data/bg.bin',dtype=np.uint8).reshape(156,224,240)
width=548 # 78 phases per parity: last offset 77*4 = 308, plus 240
out=np.zeros((2,224,width),dtype=np.uint8)
for parity in range(2):
 phases=a[parity::2]
 out[parity,:,:240]=phases[0]
 for i in range(1,len(phases)):
  x=i*4
  assert np.array_equal(out[parity,:,x:x+236],phases[i,:,:236]),(parity,i)
  out[parity,:,x+236:x+240]=phases[i,:,236:]
for i in range(156):
 assert np.array_equal(a[i],out[i%2,:,4*(i//2):4*(i//2)+240]),i
p=P/'bridge_data/bg_packed_v46.bin'
p.write_bytes(out.tobytes())
print('Exact 156 sky phases:',a.nbytes,'->',out.nbytes,'saved',a.nbytes-out.nbytes,'SHA256',hashlib.sha256(out.tobytes()).hexdigest())
