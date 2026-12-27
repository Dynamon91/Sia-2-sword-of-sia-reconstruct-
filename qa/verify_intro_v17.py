"""Verify actual mGBA frame captures and source audio timing against native streams."""
from pathlib import Path
import numpy as np,re,ast,struct,json
from PIL import Image
from scipy import signal
P=Path(__file__).resolve().parent.parent;D=P/'cinematic';Q=P/'qa'
log=(Q/'v17-intro-native.log').read_text()
assert 'cine_shown\': 3226' in log and 'cine_late\': 0' in log
targets={}
for line in log.splitlines():
 if line.startswith('intro-') and ' {' in line:
  name,s=line.split(' ',1);q=ast.literal_eval(s);targets[name]=q['cine_frame']
off=np.fromfile(D/'offsets.bin',dtype='<u4')
dat=(D/'frames.bin').read_bytes();pals=np.fromfile(D/'palettes.bin',dtype='<u2').reshape(-1,256)
scenes=np.fromfile(D/'scene_ids.bin',dtype=np.uint8)
frames={};dst=np.zeros(9600,dtype='<u4')
needed=set()
for v in targets.values():needed.update([max(0,v-1),v])
for f in range(max(needed)+1):
 p=int(off[f]);pos=0
 while True:
  w=struct.unpack_from('<I',dat,p)[0];p+=4
  if not w:break
  pos+=w&65535;n=(w>>16)&32767
  if w&0x80000000:
   dst[pos:pos+n]=struct.unpack_from('<I',dat,p)[0];p+=4
  else:
   dst[pos:pos+n]=np.frombuffer(dat,dtype='<u4',offset=p,count=n);p+=4*n
  pos+=n
 if f in needed:
  pix=pals[scenes[f]][dst.view(np.uint8)].reshape(160,240).astype(np.int32)
  rgb=np.stack([((pix&31)*255)//31,(((pix>>5)&31)*255)//31,(((pix>>10)&31)*255)//31],axis=2).astype(np.uint8)
  frames[f]=rgb
for name,f in targets.items():
 actual=np.array(Image.open(Q/f'{name}.png').convert('RGB')).astype(int)
 scores=[]
 for k in [max(0,f-1),f]:
  e=np.abs(actual-frames[k].astype(int))
  scores.append((float(e.mean()),k))
 best,k=min(scores)
 print(name,'telemetry frame',f,'closest expected frame',k,'RGB mean absolute error',round(best,4))
 assert best<7.0,(name,best)
# User source audio was resampled to 16384 signed 8-bit and played by
# GBA FIFO; compare actual mGBA callback stereo PCM, which operates at 32768 Hz.
a=np.fromfile(Q/'intro-emulator-audio.raw',dtype='<i2').reshape(-1,2).mean(axis=1)
b=np.fromfile(D/'audio.bin',dtype=np.int8).astype(float)[:1761826]
ar=signal.resample_poly(a,1,2);stats=[]
for t in [5,20,40,60,80,90,95,98,103,105]:
 x=b[t*16384:(t+16384//16384)*16384];s=(t-1)*16384;y=ar[s:min(len(ar),(t+2)*16384)]
 corr=signal.correlate(y,x,mode='valid',method='fft')
 csum=np.r_[0,np.cumsum(y*y)]
 norm=np.sqrt(np.maximum(csum[len(x):]-csum[:-len(x)],0)*sum(x*x))+1e-8
 score=np.where(norm>1e-3,corr/norm,0);k=np.argmax(abs(score))
 lag=(s+k-t*16384)/16384;c=float(score[k])
 assert c>0.85 and c<=1.00001
 stats.append((t,lag,c))
 print('audio',t,'s lag',round(lag,6),'correlation',round(c,4))
lags=[x[1] for x in stats]
print("Lag range",min(lags),max(lags));assert max(lags)-min(lags)<0.001
print('PASS: decoded source-frame samples and emulator PCM, stable audio alignment.')
