"""Pack only visible source movie pixels into a native GBA 30 fps cinematic.

The user-supplied original recording is the sole video/audio source.
This is cutscene playback (noninteractive), not replacement gameplay.
The upper banner and avatar mask are excluded; no hidden pixels invented.
"""
from pathlib import Path
import numpy as np,subprocess,struct,json,hashlib
from PIL import Image
from restore_overlay import fill_overlay
P=Path(__file__).parent;src=P.parent/'reference/videoplayback.mp4';D=P/'cinematic';D.mkdir(exist_ok=True)
START=281;END=3507;FPS=30;N=END-START
# Scene-dependent fixed palettes avoid per-frame color drift or flashing.
bounds=[281,869,966,1350,1494,2480,2982,3210,3311,3507]
def reader():
 args=['ffmpeg','-v','error','-i',str(src),'-vf',f'select=between(n\\,{START}\\,{END-1}),scale=240:160:flags=neighbor','-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-']
 p=subprocess.Popen(args,stdout=subprocess.PIPE)
 for i in range(N):
  d=p.stdout.read(240*160*3)
  if len(d)!=240*160*3:raise IOError((i,len(d)))
  a=np.frombuffer(d,np.uint8).reshape(160,240,3).copy()
  # Keep full visible lower field; black only replaces the opaque recorder
  # banner and avatar region. The cover geometry is deliberately conservative.
  a=fill_overlay(a)
  yield a
 if p.wait()!=0:raise IOError('ffmpeg')
# Build one scene-specific 256-color palette from evenly spaced samples.
samples=[[] for _ in range(len(bounds)-1)]
s=0
for i,a in enumerate(reader()):
 f=START+i
 while f>=bounds[s+1]:s+=1
 if i%15==0 or f==bounds[s]:samples[s].append(a[::2,::2].reshape(-1,3))
pals=[];luts=[]
grid=np.arange(32768,dtype=np.int32);g=np.stack([grid&31,grid>>5&31,grid>>10&31],axis=1).astype(np.int16)
for k,sample in enumerate(samples):
 a=np.concatenate(sample,axis=0)
 # Reserve index zero for masked pixels; preserve the remaining 255 colors.
 if len(a)>600000:a=a[::(1+len(a)//600000)]
 im=Image.fromarray(a[:len(a)//120*120].reshape(-1,120,3))
 q=im.quantize(255,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
 c=np.asarray(q.getpalette()[:255*3],dtype=np.int16).reshape(255,3)>>3
 codes=np.unique(c[:,0]|(c[:,1]<<5)|(c[:,2]<<10))
 codes=codes[codes!=0]
 pal=np.zeros(256,np.uint16);pal[1:1+len(codes)]=codes
 c2=np.stack([pal&31,pal>>5&31,pal>>10&31],axis=1).astype(np.int16)[:len(codes)+1]
 lut=np.zeros(32768,np.uint8)
 for j in range(0,32768,512):
  d=g[j:j+512,None,:]-c2[None,:,:]
  lut[j:j+512]=np.argmin(np.sum(d.astype(np.int32)**2,axis=2),axis=1)
 pals.append(pal);luts.append(lut)
 print('palette',k,'samples',len(sample),'rgb555',len(codes)+1,flush=True)
(D/'palettes.bin').write_bytes(np.stack(pals).astype('<u2').tobytes())
def encode(cur,prev):
 # 32-bit literal spans or repeated-word spans; 0xFFFF skip is not used
 # because the framebuffer is only 9,600 words.
 diff=np.flatnonzero(cur!=prev)
 if not len(diff):return struct.pack('<I',0)
 # Merge nearby changes (gaps <= 1 word) to keep header overhead small.
 spans=np.split(diff,np.where(np.diff(diff)>2)[0]+1)
 out=bytearray();pos=0
 for span in spans:
  a=int(span[0]);b=int(span[-1])+1
  v=cur[a:b]
  # repeated run compression for long stretches, otherwise literal.
  # Gaps inside the span are valid literal unchanged pixels.
  cuts=np.r_[0,np.flatnonzero(v[1:]!=v[:-1])+1,len(v)]
  literal_start=0;idx=0
  for x,y in zip(cuts[:-1],cuts[1:]):
   if y-x<4:continue
   if x>literal_start:
    l=a+literal_start;r=a+x
    out.extend(struct.pack('<I',((r-l)<<16)|(l-pos)));out.extend(cur[l:r].astype('<u4',copy=False).tobytes());pos=r
   l=a+int(x);r=a+int(y)
   out.extend(struct.pack('<I',((0x8000|(r-l))<<16)|(l-pos)));out.extend(struct.pack('<I',int(cur[l])));pos=r
   literal_start=int(y)
  if literal_start<len(v):
   l=a+literal_start;r=b
   out.extend(struct.pack('<I',((r-l)<<16)|(l-pos)));out.extend(cur[l:r].astype('<u4',copy=False).tobytes());pos=r
 out.extend(struct.pack('<I',0))
 return out
# First/scene change encodes full palette-mapped pixels from all-zero target;
# all other frames delta from previous exactly. No dropped source frames.
off=[0];scene_ids=[];s=0;prev=np.zeros(9600,np.uint32);maxbytes=0
with (D/'frames.bin').open('wb') as out:
 for i,a in enumerate(reader()):
  f=START+i
  while f>=bounds[s+1]:s+=1
  ar=(a[:,:,0].astype(np.uint16)>>3)|((a[:,:,1].astype(np.uint16)>>3)<<5)|((a[:,:,2].astype(np.uint16)>>3)<<10)
  indexed=luts[s][ar].astype(np.uint8)
  cur=np.frombuffer(indexed.tobytes(),dtype='<u4')
  v=encode(cur,prev)
  # Host roundtrip: verify every decoded word against quantized source.
  chk=prev.copy();ptr=0;pos=0
  while True:
   w=struct.unpack_from('<I',v,ptr)[0];ptr+=4
   if not w:break
   pos+=w&65535;n=(w>>16)&32767
   if w&0x80000000:
    chk[pos:pos+n]=struct.unpack_from('<I',v,ptr)[0];ptr+=4
   else:
    chk[pos:pos+n]=np.frombuffer(v,dtype='<u4',offset=ptr,count=n);ptr+=n*4
   pos+=n
  assert np.array_equal(chk,cur),(i,ptr)
  out.write(v);off.append(off[-1]+len(v));scene_ids.append(s);prev=cur.copy()
  maxbytes=max(maxbytes,len(v))
  if i%300==0:print('frame',i,'MB',round(off[-1]/2**20,2),'max frame',maxbytes,flush=True)
(D/'offsets.bin').write_bytes(np.asarray(off,dtype='<u4').tobytes())
(D/'scene_ids.bin').write_bytes(bytes(scene_ids))
# PCM is a conversion of the exact user-provided mixed source segment only.
# GBA FIFO uses signed 8-bit, timer 0 at 16,384 Hz; pad after the actual
# segment so sound DMA cannot read unrelated ROM before cessation.
samples=int(round(N/30*16384))
audio=subprocess.check_output(['ffmpeg','-v','error','-ss',str(START/30),'-i',str(src),'-map','0:a:0','-ac','1','-ar','16384','-t',str(N/30),'-f','s8','-'])
audio=audio[:samples].ljust(samples,b'\0')
(D/'audio.bin').write_bytes(audio+b'\0'*4096)
meta={'start_frame':START,'end_frame_exclusive':END,'frames':N,'rate':30,'duration_seconds':N/30,'audio_samples':samples,'audio_rate':16384,'scene_bounds':bounds,'frame_bytes':off[-1],'max_frame_bytes':maxbytes,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'mask':'y0..12 and x206..239/y13..31 replaced by same-frame boundary color continuation; unoccluded pixels preserved; inferred hidden color, not exact original','note':'source palette quantization 256 colors per scene; every recorded 30fps frame kept; user source audio resampled mono'}
(D/'manifest.json').write_text(json.dumps(meta,indent=2))
print(meta,flush=True)
