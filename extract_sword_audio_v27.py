"""Isolate repeated sword event from uploaded mixed source recordings.
Five independently aligned observed attack excerpts support coherence mask;
sixth, empty tutorial sword swing, held out for validation. Retain primary
source complex coefficients only; no synthesized tones or reconstructed
soundtrack. Source effect stem is not known."""
from pathlib import Path
import numpy as np,subprocess,json,hashlib
from scipy import signal,ndimage
from PIL import Image,ImageDraw
P=Path(__file__).parent;Q=P/'qa/final-audit-v27';sr=16384
a=np.load(Q/'sword-aligned-source.npy')
meta=json.load(open(Q/'sword-aligned-report.json'));assert a.shape[0]>=6
# Hold out final source event t117.333 (empty swing) for genuine validation.
train=a[:-1];hold=a[-1]
f,t,z=signal.stft(train,sr,nperseg=256,noverlap=240,axis=-1);amp=np.abs(z)
coh=np.abs(np.sum(z,axis=0))/np.maximum(np.sum(amp,axis=0),1e-8)
# Preserve source phase from a single actual recorded event. Attenuate
# unrelated music by measured cross-event complex coherence, and limit
# anomalously strong donor amplitudes to the aligned median.
g=np.clip((coh-.44)/.40,0,1)
g=ndimage.gaussian_filter(g,sigma=(.65,.8))
g*=np.minimum(1,np.median(amp,axis=0)/np.maximum(amp[0],1e-8))
# avoid low musical accompaniment where event consensus was weak
g*=np.clip((f-350)/450,0,1)[:,None]
start=-.055;end=.165;start_sample=round((.16+start)*sr);end_sample=round((.16+end)*sr)
_,v=signal.istft(z[0]*g,sr,nperseg=256,noverlap=240)
q=v[start_sample:end_sample].copy();fade=96;q[:fade]*=np.linspace(0,1,fade);q[-fade:]*=np.linspace(1,0,fade)
gain=min(1.,30000/max(abs(q).max(),1));q*=gain
# Test recorded held-out attack correlation in 1–7 kHz common sound band.
sos=signal.butter(4,[1000,7000],btype='bandpass',fs=sr,output='sos')
qhp=signal.sosfiltfilt(sos,q);hh=signal.sosfiltfilt(sos,hold[start_sample:end_sample])
def corr(x,y):return float(np.dot(x,y)/max(np.linalg.norm(x)*np.linalg.norm(y),1))
held=corr(qhp,hh);assert held>.55,held
pcm=np.clip(np.rint(q/256),-127,127).astype(np.int8);ns=(len(pcm)+3)//4*4;pcm=np.pad(pcm,(0,ns-len(pcm)))
raw=pcm.tobytes()+bytes(4096);(P/'game_audio/sword.bin').write_bytes(raw)
# Evidence chart compare source attack and source-derived masked cue.
def chart(a):
 d=20*np.log10(abs(a)+1e-3);return np.uint8(np.clip((d-4)/46,0,1)[::-1]*255)
o=Image.new('RGB',(960,440),(15,19,29));d=ImageDraw.Draw(o)
for k,(v,label) in enumerate([(z[0],'Primary mixed source'),(z[0]*g,'Repeated source sword coefficients')]):
 x0=k*480;d.text((x0+8,8),label,fill='white');o.paste(Image.fromarray(chart(v)).resize((465,384)),(x0+8,30))
o.save(Q/'sword-spectral-mask.png')
report=dict(observed_events=meta['matches'],training_events=len(train),held_out_seconds=meta['matches'][-1]['source_peak'],held_out_band_correlation=held,source_primary_range=[meta['center_seconds']+start,meta['center_seconds']+end],native_sample_rate=sr,native_samples=ns,nonzero_samples=int(np.count_nonzero(pcm)),rms=float(np.sqrt(np.mean(q*q))),native_pcm_sha256=hashlib.sha256(raw).hexdigest(),source_stem_verified=False)
json.dump(report,open(Q/'sword-audio-report.json','w'),indent=2);print(report)
