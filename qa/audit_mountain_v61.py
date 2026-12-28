"""Verify lossless source indexing against the actual linked native cartridge."""
from pathlib import Path
import os, subprocess, hashlib
import numpy as np
P=Path(__file__).resolve().parent.parent
D=P/'level3_data'
W,H=2304,1120
LOW,HIGH=445,814
old=np.fromfile(D/'mountain59_near.bin','u1').reshape(H,W)
new=np.fromfile(D/'mountain60_near.bin','u1').reshape(H,W)
assert np.array_equal(old[:LOW],new[:LOW])
assert np.array_equal(old[HIGH:],new[HIGH:])
assert np.any(old[LOW]!=new[LOW]) and np.any(old[HIGH-1]!=new[HIGH-1])
nm=Path(os.environ.get('ARM_TOOLCHAIN','/usr/bin'))/'arm-none-eabi-nm'
syms={}
for line in subprocess.check_output([nm,str(P/'build/rom.elf')],text=True).splitlines():
 tok=line.split()
 if len(tok)==3:
  syms[tok[2]]=int(tok[0],16)
rom=(P/'build/rom-unpadded.gba').read_bytes()
def linked(name,n):
 off=syms[name]-0x08000000
 assert 0<=off<=len(rom)-n,(name,off,n)
 return rom[off:off+n]
old_link=np.frombuffer(linked('mountain59_near',W*H),'u1').reshape(H,W)
band=np.frombuffer(linked('mountain60_near',W*(HIGH-LOW)),'u1').reshape(HIGH-LOW,W)
assert np.array_equal(old_link,old)
assert np.array_equal(band,new[LOW:HIGH])
for ext in (False,True):
 name='mountain60' if ext else 'mountain59'
 target=new if ext else old
 rr=np.frombuffer(linked(name+'_near_runs',(D/(name+'_near_runs.bin')).stat().st_size),'<u2').reshape(-1,2)
 oo=np.frombuffer(linked(name+'_near_offs',2*(H+1)),'<u2')
 assert np.array_equal(rr,np.fromfile(D/(name+'_near_runs.bin'),'<u2').reshape(-1,2))
 assert np.array_equal(oo,np.fromfile(D/(name+'_near_offs.bin'),'<u2'))
 for y in range(H):
  row=band[y-LOW] if ext and LOW<=y<HIGH else old_link[y]
  assert np.array_equal(row,target[y]),(ext,y)
  decoded=np.zeros(W,'u1')
  for l,r in rr[oo[y]:oo[y+1]]:
   decoded[l:r]=row[l:r]
  assert np.array_equal(decoded,target[y]),(ext,y,'occupied spans')
for name in ('mountain60_far','mountain56_far','mountain59_legacy','mountain59_legacy_runs','mountain59_legacy_offs'):
 src=(D/(name+'.bin')).read_bytes()
 assert linked(name,len(src))==src,name
assert len(rom)<=31343000,('headroom floor',len(rom))
print('PASS: all 2,240 actual linked near rows, occupied spans, boundary rows 444/445/813/814, both far banks and legacy strip byte-identical to source indices')
print('ROM_BYTES',len(rom),'HEADROOM',33554432-len(rom),'SAVED_BYTES',33071900-len(rom))
