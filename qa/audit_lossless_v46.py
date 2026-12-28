"""Lossless v0.46 invariants against the verified v0.45 source assets."""
from pathlib import Path
import numpy as np,hashlib,struct
P=Path(__file__).resolve().parent.parent
a=np.fromfile(P/'bridge_data/bg.bin',dtype=np.uint8).reshape(156,224,240)
b=np.fromfile(P/'bridge_data/bg_packed_v46.bin',dtype=np.uint8).reshape(2,224,548)
assert hashlib.sha256(a.tobytes()).hexdigest()=='4e5e606cf7945449e0fae8d1cde76dfe43eeda161d95de6d9ea4bc2b89177977'
for i in range(156):
 assert np.array_equal(a[i],b[i%2,:,4*(i//2):4*(i//2)+240]),i
print('PASS: all 156 complete sky phases, all 224 rows, exactly reconstructed:',a.nbytes,'->',b.nbytes)
D=P/'cinematic';off=np.fromfile(D/'offsets.bin',dtype='<u4')
dat=(D/'frames.bin').read_bytes();pals=np.fromfile(D/'palettes.bin',dtype='<u2').reshape(-1,256)
scenes=np.fromfile(D/'scene_ids.bin',dtype=np.uint8);assert len(scenes)==3226
dst=np.zeros(9600,dtype='<u4');h=hashlib.sha256()
for f in range(len(scenes)):
 p=int(off[f]);pos=0
 while True:
  w=struct.unpack_from('<I',dat,p)[0];p+=4
  if not w:break
  pos+=w&65535;n=(w>>16)&32767;assert n and pos+n<=9600
  if w&0x80000000:dst[pos:pos+n]=struct.unpack_from('<I',dat,p)[0];p+=4
  else:dst[pos:pos+n]=np.frombuffer(dat,dtype='<u4',offset=p,count=n);p+=4*n
  pos+=n
 assert p==int(off[f+1])
 h.update(pals[scenes[f]][dst.view(np.uint8)].astype('<u2').tobytes())
assert h.hexdigest()=='bd3ca4feb2b175ccbbffb075cd3a01510685726faee2925c1ee439eef088a73b'
assert hashlib.sha256((D/'audio.bin').read_bytes()[:1761826]).hexdigest()=='fbce7098818b21589d97c4cbf2b4510881f1669ff67e043535bbccfad889bd99'
print('PASS: all 3226 decoded RGB555 source frames and active PCM match the frozen v0.45 digests')
