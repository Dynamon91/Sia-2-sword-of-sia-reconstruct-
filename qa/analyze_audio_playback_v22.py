"""Matched native mGBA PCM audit; compare real pickup to independently booted miss.
Measurements are on playback outputs, not reconstructed original music."""
from pathlib import Path
import numpy as np,json
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent.parent/'qa/audio-v22'
summary={}; curves={}
for test,ctrl in [('test-early','control-early'),('test-wrap','control-wrap'),('baseline-wrap','baseline-control')]:
 a=np.fromfile(P/f'{test}.pcm','<i2').reshape(-1,2).astype(float);b=np.fromfile(P/f'{ctrl}.pcm','<i2').reshape(-1,2).astype(float)
 m=json.load(open(P/f'{test}.json'))['rows'];e=next(i for i,r in enumerate(m) if r['gem'])
 left=m[e-1]['pcm_end'];right=m[e+15]['pcm_end'];pre=m[e-9]['pcm_end'];delta=a[left:right]-b[left:right]
 def rms(x):return float(np.sqrt(np.mean(x*x)))
 summary[test]=dict(gem_frame=e,pre_event_difference=rms(a[pre:left]-b[pre:left]),post_wrap_loud_tail_rms=rms(a[m[e+8]['pcm_end']:right]-b[m[e+8]['pcm_end']:right]),cue_rms=rms(delta),sample_count=len(delta))
 if test.startswith('test'):assert summary[test]['pre_event_difference']==0
 if test=='test-early':early=delta
 if test=='test-wrap':
  n=min(len(early),len(delta));cr=np.corrcoef(early[:n,0],delta[:n,0])[0,1];summary['cross_phase_correlation']=float(cr);assert cr>.95
  assert any(r['audio']['wrap_with_effect']==1 and r['audio']['active']==2 for r in m)
  assert m[-1]['audio']['started']==[0,1,0,1]
  assert json.load(open(P/f'{ctrl}.json'))['rows'][-1]['audio']['started']==[0]*4
 curves[test]=[rms(a[m[e+i-1]['pcm_end']:m[e+i]['pcm_end']]-b[m[e+i-1]['pcm_end']:m[e+i]['pcm_end']]) for i in range(-4,24)]
assert summary['test-wrap']['post_wrap_loud_tail_rms']>100*summary['baseline-wrap']['post_wrap_loud_tail_rms']
(P/'playback-audit.json').write_text(json.dumps(summary,indent=2))
# Visual evidence: per-frame RMS difference, not a reconstruction of music.
im=Image.new('RGB',(800,410),'#19222e');d=ImageDraw.Draw(im)
d.text((24,16),'Lady Sia 2 | Native GBA pickup sound across music loop',fill='#ffffff')
d.text((24,36),'Matched gameplay vs no-pickup control; actual mGBA 0.10.5 audio',fill='#cbd5e1')
X0,X1,Y0,Y1=74,770,90,338
for val in [0,1000,2000,3000,4000]:
 y=Y1-(Y1-Y0)*val/4000;d.line((X0,y,X1,y),fill='#344353');d.text((21,y-6),str(val),fill='#aebdcc')
def x(i):return X0+(X1-X0)*i/27
def y(v):return Y1-(Y1-Y0)*v/4000
for i,caption in [(4,'Pickup'),(12,'BGM wraps')]:
 xx=x(i);d.line((xx,Y0,xx,Y1),fill='#eab308',width=2);d.text((xx-16,Y0-18),caption,fill='#eab308')
for key,col,w in [('test-early','#94a3b8',1),('baseline-wrap','#fb7185',3),('test-wrap','#34d399',3)]:
 d.line([(x(i),y(v)) for i,v in enumerate(curves[key])],fill=col,width=w)
d.text((74,356),'v0.20/0.21: cue truncated at loop',fill='#fb7185')
d.text((74,376),'v0.22: cue preserved across loop',fill='#34d399')
d.text((470,356),'v0.22 early-phase cue (control)',fill='#94a3b8')
im.save(P.parent.parent/'Lady-Sia-2-v0.22-audio-verification.png')
print(json.dumps(summary,indent=2))
