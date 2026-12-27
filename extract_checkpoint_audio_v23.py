"""Source-only checkpoint cue: original capture during the brief BGM interruption.
Do not claim separated original stems; exact visible event, source waveform only."""
from pathlib import Path
import numpy as np,subprocess,json
from scipy.signal import correlate
P=Path(__file__).parent;sr=16384
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(P.parent/'reference/videoplayback.mp4'),'-vn','-ar',str(sr),'-ac','2','-f','s16le','-']),'<i2').reshape(-1,2).astype(np.float32).mean(1)
start,end=206.18,206.94
q=a[round(start*sr):round(end*sr)].copy();N=len(q)&~3;q=q[:N]
# modest gain consistent with the existing source BGM, short anti-click fade.
gain=1.3;q-=q.mean();fade=96;q[:fade]*=np.linspace(0,1,fade);q[-fade:]*=np.linspace(1,0,fade)
pcm=np.clip(np.round(q*gain/256),-128,127).astype(np.int8)
(P/'game_audio/checkpoint.bin').write_bytes(pcm.tobytes()+bytes(4096))
def rms(v):return float(np.sqrt(np.mean(v*v)))
control=[]
for t in np.arange(205.9,207.01,.05):
 q0=a[round(t*sr):round((t+.05)*sr)];scores=[]
 for dt in [-88.5189,104.6081,-40.2288,20.1143]:
  j=round((t+dt)*sr);z=a[j-24:j+len(q0)+24]
  c=correlate(z,q0,mode='valid');den=np.sqrt(np.convolve(z*z,np.ones(len(q0)),mode='valid')*np.dot(q0,q0));scores.append(float(max(c/np.maximum(den,1))))
 control.append(dict(t=round(float(t),3),rms=rms(q0),correlations=scores))
report=dict(source='user recording only; direct mixed checkpoint event excerpt',activation_visual_interval=[206.0333,206.0667],event_onset_interval=[206.15,206.20],source_audio_interval=[start,end],duration_seconds=N/sr,samples=N,source_gain=gain,nonzero=int(np.count_nonzero(pcm)),rms=float(np.sqrt(np.mean(pcm.astype(float)**2))),evidence=control,notes='Both best repeated-music copies match before the flash (up to 0.999), but correlate <0.15 over the distinctive event. BGM-like pulse pattern recurs after the cue. A channel muted during direct source sample, original mix not asserted isolated.')
(P/'qa/foley-v23/checkpoint-audio.json').write_text(json.dumps(report,indent=2))
p=P/'src/game_audio_info.h';s=p.read_text();import re;s=re.sub(r'#define CHECKPOINT_SAMPLES \d+u',f'#define CHECKPOINT_SAMPLES {N}u',s);p.write_text(s)
print('checkpoint samples',N,'duration',N/sr,'rms',report['rms'],'peak',int(np.max(abs(pcm.astype(int)))))
