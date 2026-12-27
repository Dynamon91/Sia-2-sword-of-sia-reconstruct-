"""Palette-indexed source terrain and panorama with per-row opaque run lists."""
from pathlib import Path
import numpy as np
import struct
from PIL import Image
P=Path(__file__).parent;A=P/'assets';D=P/'bridge_data';D.mkdir(exist_ok=True)
bg=np.array(Image.open(A/'source-parallax-panorama.png').convert('RGB'))
fg=np.array(Image.open(A/'bridge-terrain.png').convert('RGBA'))
H,W=fg.shape[:2];assert (W,H)==(2640,1620);assert bg.shape==(224,512,3)
ui=[np.asarray(Image.open(A/f'tutorial-{i}.png').convert('RGBA')) for i in range(5)]+[np.asarray(Image.open(A/f'ui-energy-{i}.png').convert('RGBA')) for i in range(6)]+[np.asarray(Image.open(A/'ui-heart.png').convert('RGBA'))]+[np.asarray(Image.open(A/f'lever-tutorial-{i}.png').convert('RGBA')) for i in range(2)]+[np.asarray(Image.open(A/f'checkpoint-tutorial-{i}.png').convert('RGBA')) for i in range(2)]+[np.asarray(Image.open(A/'ui-skull-one.png').convert('RGBA'))]
ui += [np.asarray(Image.open(A/f'tiptoe-tutorial-{i}.png').convert('RGBA')) for i in range(3)]
ui += [np.asarray(Image.open(A/f'magic-tutorial-{i}.png').convert('RGBA')) for i in range(5)]
ui += [np.asarray(Image.open(A/'ui-skull-two.png').convert('RGBA'))]
ui += [np.asarray(Image.open(A/f'companion-tutorial-{i}.png').convert('RGBA')) for i in range(3)]
ui += [np.asarray(Image.open(A/'ui-skull-three.png').convert('RGBA')),np.asarray(Image.open(A/'ui-skull-four.png').convert('RGBA'))]
puzzle=[np.asarray(Image.open(A/f'{name}.png').convert('RGBA')) for name in ['thorn-overlay','lever-off','lever-on','summit-lever-down','summit-lever-up','summit-gate']]
mountain=np.asarray(Image.open(A/'distant-mountain-strip.png').convert('RGB'));assert mountain.shape==(24,240,3)
colors=np.concatenate([bg.reshape(-1,3),mountain.reshape(-1,3),fg[:,:,:3][fg[:,:,3]>0]]+[a[:,:,:3][a[:,:,3]>0] for a in ui+puzzle],axis=0)
# 255 visible colors, palette index zero kept transparent for terrain.
im=Image.fromarray(colors[:len(colors)//120*120].reshape(-1,120,3))
q=im.quantize(255,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
c=np.array(q.getpalette()[:255*3],np.int16).reshape(255,3)>>3
codes=np.unique(c[:,0]|(c[:,1]<<5)|(c[:,2]<<10))
# Reserve frequent actual red heart RGB555 shades; otherwise a tiny UI icon
# can be incorrectly quantized toward the much more frequent rock yellows.
heart=ui[11];h=heart[:,:,:3][heart[:,:,3]>0].astype(np.uint16)
hc=(h[:,0]>>3)|((h[:,1]>>3)<<5)|((h[:,2]>>3)<<10)
from collections import Counter
extra=[x for x,n in Counter(map(int,hc)).most_common(32) if x not in codes]
codes=np.concatenate([codes,np.array(extra[:255-len(codes)],np.int16)])
pal=np.fromfile(A/"bridge-palette-v11.bin",dtype="<u2");codes=pal[1:208].astype(np.int16);assert len(codes)==207
g=np.arange(32768,dtype=np.int32)
grid=np.stack([g&31,g>>5&31,g>>10&31],axis=1).astype(np.int16)
c2=np.stack([codes&31,codes>>5&31,codes>>10&31],axis=1).astype(np.int16)
lut=np.zeros(32768,np.uint8)
for j in range(0,32768,512):
 d=grid[j:j+512,None,:]-c2[None,:,:]
 lut[j:j+512]=np.argmin(np.sum(d.astype(np.int32)**2,axis=2),axis=1)+1
def ix(rgb):
 a=rgb.astype(np.uint16);v=(a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)
 return lut[v]
b=ix(bg);f=ix(fg[:,:,:3]);f[fg[:,:,3]==0]=0
assert np.array_equal(f>0,fg[:,:,3]>0)
offsets=[0];runs=[];spans=bytearray()
for row in f:
 mask=row>0
 cuts=np.flatnonzero(np.diff(np.r_[False,mask,False]))
 assert len(cuts)%2==0
 for start,end in zip(cuts[::2],cuts[1::2]):
  start,end=int(start),int(end)
  # Preserve absolute X modulo 4 so the same DMA16/32 paths remain aligned.
  spans.extend(b"\0"*((start-len(spans))%4))
  runs.append((start,end,len(spans)))
  spans.extend(row[start:end].tobytes())
 offsets.append(len(runs))
assert len(runs)<65536
# Reconstruct the dense atlas exactly before installing any packed asset.
restored=np.zeros_like(f)
for y in range(H):
 for start,end,offset in runs[offsets[y]:offsets[y+1]]:
  assert offset%4==start%4
  restored[y,start:end]=np.frombuffer(spans,np.uint8,end-start,offset)
assert np.array_equal(f,restored)

(D/'mountain.bin').write_bytes(ix(mountain).tobytes())
(D/'palette.bin').write_bytes(pal.astype('<u2').tobytes());(D/'bg.bin').write_bytes(b[:,(np.arange(0,512,2)[:,None]+np.arange(240)[None,:])%512].transpose(1,0,2).copy().tobytes());(D/'terrain.bin').write_bytes(spans);(D/'run_offsets.bin').write_bytes(np.array(offsets,'<u2').tobytes());(D/'runs.bin').write_bytes(b''.join(struct.pack('<HHI',*run) for run in runs))
print('Packed terrain bytes',len(spans),'dense bytes',f.nbytes,'net saved',f.nbytes-len(spans)-4*len(runs));print('GBA background palette',len(codes),'terrain pixels',int((f!=0).sum()),'row runs',len(runs),'max',max(np.diff(offsets)))

# Sparse per-layer source UI spans, using common GBA background palette.
u=[];off=[];ur=[]
for a in ui:
 f=ix(a[:,:,:3]);f[a[:,:,3]==0]=0;u.append(f)
 for row in f:
  off.append(len(ur));cuts=np.flatnonzero(np.diff(np.r_[False,row>0,False]));ur.extend(zip(cuts[::2],cuts[1::2]))
 off.append(len(ur))
(D/'ui_data.bin').write_bytes(np.array(u,np.uint8).tobytes())
(D/'ui_offsets.bin').write_bytes(np.array(off,'<u2').tobytes())
(D/'ui_runs.bin').write_bytes(np.array(ur,'<u2').tobytes())
print('UI layers',len(ui),'runs',len(ur))

for n,a in zip(['thorn','lever_off','lever_on','summit_down','summit_up','summit_gate'],puzzle):
 f=ix(a[:,:,:3]);f[a[:,:,3]==0]=0
 (D/f'{n}.bin').write_bytes(f.tobytes())
