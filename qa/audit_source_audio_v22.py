"""Audit the exact historical extraction offsets using the supplied recording.
No remote audio or reconstructed musical material."""
from pathlib import Path
import numpy as np,subprocess,json
from scipy.signal import correlate
P=Path(__file__).resolve().parent.parent;sr=16384
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss','110','-i',str(P.parent/'reference/videoplayback.mp4'),'-t','256','-vn','-ar',str(sr),'-ac','1','-f','s16le','-']),'<i2').astype(np.float32)
start=151.5;n=round(20.1143*sr);idx=round((start-110)*sr);base=a[idx:idx+n].copy()
offsets=[-40.2288,88.5188];corr=[];aligned=[base];chunk=4096
for dt in offsets:
 out=np.empty_like(base);quality=[]
 for j in range(0,n,chunk):
  q=base[j:min(j+chunk,n)];st=round(idx+j+dt*sr);pad=328;v=a[st-pad:st+len(q)+pad]
  cc=correlate(v,q,mode='valid',method='fft');ss=np.convolve(v*v,np.ones(len(q),np.float32),mode='valid');cc=cc/np.sqrt(np.maximum(ss*(q*q).sum(),1e-8));k=int(np.argmax(cc));quality.append(float(cc[k]));out[j:j+len(q)]=v[k:k+len(q)] if cc[k]>.46 else q
 aligned.append(out);corr.append(quality)
music=np.median(np.stack(aligned),axis=0)
for j in range(chunk,n,chunk):
 top=min(n,j+16);music[j:top]=music[j:top]*np.linspace(0,1,top-j)+base[j:top]*np.linspace(1,0,top-j)
fade=192;music[:fade]*=np.linspace(0,1,fade);music[-fade:]*=np.linspace(1,0,fade)
stored=np.fromfile(P/'game_audio/bgm.bin',np.int8)[:-4096]
encoded=np.clip(np.round(music*1.3/256),-128,127).astype(np.int8)[:len(stored)]
def rms(x):return float(np.sqrt(np.mean(x.astype(float)**2)))
events=[]
for name,t,d in [('orb',156.38,.36),('gem',157.30,.26),('sword',161.42,.30),('hit',158.43,.31),('land',157.74,.22)]:
 j=round((t-start)*sr);end=j+round(d*sr)
 rows=[dict(offset_seconds=o,control=[t+o,t+d+o],chunk_correlations=[round(v,3) for v in co[j//chunk:(end-1)//chunk+1]]) for o,co in zip(offsets,corr)]
 stored_event=np.fromfile(P/'game_audio'/f'{name}.bin',np.int8)[:-4096]
 residual=(base-music)[j:end].copy();residual-=residual.mean();f=min(96,len(residual)//4);residual[:f]*=np.linspace(0,1,f);residual[-f:]*=np.linspace(1,0,f)
 gain=min(6.,max(1.,1600/max(rms(residual),1.)));expected=np.clip(np.round(residual*gain/256),-128,127).astype(np.int8)[:len(stored_event)]
 events.append(dict(name=name,source=[t,t+d],controls=rows,stored_rms=rms(stored_event),recreated_rms=rms(expected),exact_historical_match=bool(np.array_equal(expected,stored_event)),nonzero_samples=int(np.count_nonzero(stored_event)),status='mixed source residual only; no verified isolated stem'))
report=dict(bgm_exact_historical_match=bool(np.array_equal(stored,encoded)),bgm_median_correlations=[float(np.median(v)) for v in corr],events=events)
(P/'qa/audio-v22/source-audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
