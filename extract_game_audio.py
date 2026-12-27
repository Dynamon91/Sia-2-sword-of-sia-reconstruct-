"""Source-only extraction from the user-supplied recording.
Three observed matching gameplay music passages, identified by correlation,
are aligned in short chunks and median filtered. No remote soundtrack,
missing composition, synthesis or generated musical notes are used.
The result is a provisional excerpt loop, not a purported complete original
track. Residual event clips retain possible source background leakage."""
from pathlib import Path
import numpy as np,subprocess,json
from scipy.signal import correlate
P=Path(__file__).parent;R=P/'audio_evidence';R.mkdir(exist_ok=True);D=P/'game_audio';D.mkdir(exist_ok=True)
sr=16384
raw=subprocess.check_output(['ffmpeg','-v','error','-ss','110','-i',str(P.parent/'reference/videoplayback.mp4'),'-t','256','-vn','-ar',str(sr),'-ac','1','-f','s16le','-'])
a=np.frombuffer(raw,'<i2').astype(np.float32)
start=151.5;n=round(20.1143*sr)
idx=round((start-110)*sr);base=a[idx:idx+n].copy()
# These offsets are measured matches in the uploaded audio, not inferred song
# content. Align within 20ms for each chunk using observed sample correlation.
offsets=[-40.2288,88.5188];aligned=[base];corr=[]
chunk=4096
for dt in offsets:
 out=np.empty_like(base);quality=[]
 for j in range(0,n,chunk):
  q=base[j:min(j+chunk,n)]
  st=round(idx+j+dt*sr);pad=328
  v=a[st-pad:st+len(q)+pad]
  cc=correlate(v,q,mode='valid',method='fft')
  # restrict peak around measured offset; normalization removes volume bias
  ss=np.convolve(v*v,np.ones(len(q),np.float32),mode='valid')
  cc=cc/np.sqrt(np.maximum(ss*(q*q).sum(),1e-8))
  k=int(np.argmax(cc));quality.append(float(cc[k]))
  seg=v[k:k+len(q)]
  # use only sufficiently correlated material; otherwise use original piece
  # unchanged. Do not invent missing parts.
  out[j:j+len(q)]=seg if cc[k]>.46 else q
 aligned.append(out);corr.append(quality)
music=np.median(np.stack(aligned),axis=0)
# Remove tiny discontinuities at block joins by very short blend to original
# source; no new musical material.
for j in range(chunk,n,chunk):
 top=min(n,j+16);music[j:top]=music[j:top]*np.linspace(0,1,top-j)+base[j:top]*np.linspace(1,0,top-j)
# Source-only loop with short edge fade to avoid clipped DAC boundary.
fade=192;music[:fade]*=np.linspace(0,1,fade);music[-fade:]*=np.linspace(1,0,fade)
def pcm(name,x,scale=1.0):
 x=np.clip(np.round(x*scale/256),-128,127).astype(np.int8);nn=len(x)&~3;x=x[:nn];(D/f'{name}.bin').write_bytes(x.tobytes()+bytes(4096));return nn
# Direct Sound A playback with modest gain. This is a captured excerpt loop.
nm=pcm('bgm',music,1.3)
# Residual extraction from exact matching user audio; raw event segment from
# source around documented release and gem pickup. Only approximate separation.
res=base-music
def event(name,t,length):
 j=round((t-start)*sr);q=res[j:j+round(length*sr)].copy()
 # Keep authentic source residual, gently remove DC and bound amplitude.
 q-=np.mean(q);f=min(96,len(q)//4);q[:f]*=np.linspace(0,1,f);q[-f:]*=np.linspace(1,0,f)
 rms=float(np.sqrt(np.mean(q*q)));gain=min(6.0,max(1.0,1600.0/max(rms,1.0)));return pcm(name,q,gain),round(rms,1)
norb,r1=event('orb',156.38,.36);ngem,r2=event('gem',157.30,.26);nsword,r3=event('sword',161.42,.30);nhit,r4=event('hit',158.43,.31);nland,r5=event('land',157.74,.22)
meta={'source':'uploaded videoplayback.mp4 audio only','source_excerpt':[start,start+n/sr],'aligned_offsets_seconds':offsets,'median_chunk_correlations':[float(np.median(v)) for v in corr],'source_loop_is_provisional':True,'limited_event_residuals':{'orb':{'source_seconds':[156.38,156.74],'rms':r1},'gem':{'source_seconds':[157.30,157.56],'rms':r2},'sword':{'source_seconds':[161.42,161.72],'rms':r3},'hit':{'source_seconds':[158.43,158.74],'rms':r4},'land':{'source_seconds':[157.74,157.96],'rms':r5}},'disclaimer':'possible background leakage; not original separated tracks or original exact loop'}
(R/'audio_manifest.json').write_text(json.dumps(meta,indent=2));print(meta)
(P/'src/game_audio_info.h').write_text(f'#pragma once\n#define BGM_SAMPLES {nm}u\n#define ORB_SAMPLES {norb}u\n#define GEM_SAMPLES {ngem}u\n#define SWORD_SAMPLES {nsword}u\n#define HIT_SAMPLES {nhit}u\n#define LAND_SAMPLES {nland}u\n')
