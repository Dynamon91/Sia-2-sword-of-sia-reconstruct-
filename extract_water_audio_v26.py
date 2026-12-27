"""Extract identifiable Water casting chirp from the user's supplied mixed
recording; retain actual STFT coefficients/phase, no synthesized tones.
The original effect stem remains unavailable. Source time 257.02–257.32s.
"""
from pathlib import Path
import numpy as np,subprocess,json,hashlib
from scipy import signal,ndimage
from PIL import Image,ImageDraw
P=Path(__file__).parent;Q=P/'qa/water-v26';Q.mkdir(exist_ok=True)
sr=16384;start=256.6;duration=1.1
b=subprocess.check_output(['ffmpeg','-v','error','-ss',str(start),'-t',str(duration),'-i',str(P.parent/'reference/videoplayback.mp4'),'-vn','-ar',str(sr),'-ac','1','-f','s16le','-'])
x=np.frombuffer(b,'<i2').astype(float)
f,t,z=signal.stft(x,sr,nperseg=256,noverlap=240);a=np.abs(z);ts=t+start
# Visible descending source ridges track the Water animation; centers are
# constraints for selecting existing recorded frequency bins only. No
# waveform/notes are generated. Stationary harmonic background is attenuated.
knots=np.array([257.015,257.04,257.08,257.12,257.15,257.18,257.21,257.24,257.27,257.30,257.32])
obs=np.array([775,769,762,752,744,728,704,665,601,552,511])
curve=np.interp(ts,knots,obs)
bg=np.median(a[:,(ts<256.98)|(ts>257.36)],axis=1)
mask=np.zeros_like(a);chosen=[]
for k,sec in enumerate(ts):
 if not (257.008<=sec<=257.327):continue
 # actual peak selection within a narrow window of observed source harmonic
 # tracks. Keep spectral coefficients near each coherent observed ridge.
 for harmonic in range(1,11):
  center=curve[k]*harmonic
  if center>7800:continue
  # higher-order rates can drift slightly; allow ~one bin plus a measured
  # slope uncertainty proportional to frequency, not whole musical bands.
  tol=65+harmonic*9
  cand=np.flatnonzero(abs(f-center)<=tol)
  if not len(cand):continue
  j=cand[np.argmax(a[cand,k]/(bg[cand]+20))]
  if a[j,k]<max(18,bg[j]*1.18):continue
  # Taper around observed peak; compare to source background percentile.
  win=np.exp(-.5*((f-f[j])/52)**2)
  mask[:,k]=np.maximum(mask[:,k],win)
  chosen.append([float(sec),int(harmonic),float(f[j]),float(a[j,k])])
# Soft subtraction of estimated stationary background magnitude. Original
# complex phase is retained; no reconstructed soundtrack or synthetic cue.
clean=np.clip((a-0.8*bg[:,None])/(a+1e-8),0,1)*mask
_,y=signal.istft(z*clean,sr,nperseg=256,noverlap=240)
t0=257.005;t1=257.35;lo=round((t0-start)*sr);hi=round((t1-start)*sr);y=y[lo:hi].copy()
fade=96;y[:fade]*=np.linspace(0,1,fade);y[-fade:]*=np.linspace(1,0,fade)
# Match source cue level, limit 8-bit Direct Sound clip. Source itself remains
# archived; 8-bit conversion is only the native GBA playback format.
gain=min(1.,30000/max(abs(y).max(),1));y*=gain
pcm=np.clip(np.rint(y/256),-127,127).astype(np.int8)
ns=(len(pcm)+3)//4*4;pcm=np.pad(pcm,(0,ns-len(pcm)))
# End padding prevents DMA reading into another source asset.
raw=pcm.tobytes()+bytes(4096)
(P/'game_audio/water.bin').write_bytes(raw)
# Evidence chart: actual source and retained coefficients, identical scale.
d0=np.clip((20*np.log10(a+1e-3)-4)/46,0,1)
d1=np.clip((20*np.log10(abs(z*clean)+1e-3)-4)/46,0,1)
o=Image.new('RGB',(960,440),(15,19,29));dr=ImageDraw.Draw(o)
for k,(d,title) in enumerate([(d0,'Original mixed source'),(d1,'Retained source Water event coefficients')]):
 x0=k*480;dr.text((x0+8,8),title,fill='white')
 im=Image.fromarray(np.uint8(d[::-1]*255)).resize((465,384));o.paste(im,(x0+8,30))
 for j in range(6):dr.text((x0+8+j*80,420),f'{start+j*.2:.1f}',fill='white')
o.save(Q/'water-spectral-mask.png')
report=dict(source_range=[t0,t1],sample_rate=sr,samples=ns,padding=4096,source_rms=float(np.sqrt(np.mean(x[lo:hi]**2))),retained_rms=float(np.sqrt(np.mean(y*y))),retained_peak=float(abs(y).max()),gain=gain,nonzero_samples=int(np.count_nonzero(pcm)),source_sha256=hashlib.sha256(b).hexdigest(),native_pcm_sha256=hashlib.sha256(raw).hexdigest(),selected_observed_peaks=len(chosen),original_stem_verified=False)
json.dump(report,open(Q/'water-audio.json','w'),indent=2);print(report)
