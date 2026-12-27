"""Recover original source water animation masks from the static darkened
camera before/after the spell. Source pixels only, no replacement art.
Source fixed caster foot anchor (85,108); spell anchor at (85,79)."""
from pathlib import Path
import subprocess,json
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
P=Path(__file__).parent;A=P/'assets';R=P/'qa/water-v20';R.mkdir(exist_ok=True)
def frame(t):
 data=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(P.parent/'reference/videoplayback.mp4'),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'])
 return np.frombuffer(data,np.uint8).reshape(160,240,3)
ref0,ref1=frame(257.0),frame(258.4)
actor=np.zeros((160,240),bool);q=np.array(Image.open(A/'sia-cast-water.png'));actor[59:110,65:101]=q[:,:,3]>0
# Source cels are registered in a single camera and use identical pivot.
# The later column moves up to the recording's obstructed top strip;
# preserve only actually visible game pixels, never the recorder overlay.
spec=[
 ('water-swirls',257.2,(52,47,116,95)),
 ('water-rise-a',257.3,(52,32,116,96)),
 ('water-rise-b',257.5,(52,26,116,90)),
 ('water-spirit-a',257.6,(48,25,112,89)),
 ('water-rise-c',257.7,(56,24,112,88)),
 ('water-spirit-b',257.8,(56,21,114,77)),
 ('water-lift',257.9,(55,12,119,76)),
 ('water-column',258.0,(57,12,117,68)),
 ('water-trails',258.066667,(62,12,112,58))]
report=[]
out=Image.new('RGB',(960,3*228),'#587886');d=ImageDraw.Draw(out)
for i,(n,t,box) in enumerate(spec):
 src=frame(t);r,g,b=np.moveaxis(src.astype(int),-1,0);mx=src.max(-1);mn=src.min(-1)
 da=np.max(abs(src.astype(int)-ref0.astype(int)),-1);db=np.max(abs(src.astype(int)-ref1.astype(int)),-1)
 delta=np.minimum(da,db)
 # Source blues and white/mauve spirals are chromatically distinct from
 # the dim grey sky. Source camera unchanged. Exclude captured Sia's
 # own cel; her independent hardware sprite occupies the same anchor.
 blue=(b>80)&(b-r>18)&(b-g>5)
 light=(mn>142)&(b>=r-12)
 mauve=(b>105)&(b-r>0)&(r-g>10)
 color=blue|light|mauve
 m=color&(delta>16)
 m &= ~ndi.binary_dilation(actor,iterations=1)
 # Dark blue outline touches observed brighter water, allowing low-light
 # source pixels that are not blue sky. Difference requirement retained.
 ink=(b>r+15)&(b>g+5)&(delta>20)&ndi.binary_dilation(m,iterations=1)
 m |= ink & ~ndi.binary_dilation(actor,iterations=1)
 x,y,X,Y=box;rgb=src[y:Y,x:X];mask=m[y:Y,x:X].copy()
 # Isolated compression specks are not original visible spiral streaks.
 lab,k=ndi.label(mask,np.ones((3,3)));cnt=np.bincount(lab.ravel());cnt[0]=0
 mask &= cnt[lab]>=2
 if y==12:mask[0]=False # source recorder boundary, not game art
 q=np.dstack([rgb,mask.astype(np.uint8)*255]);im=Image.fromarray(q)
 if (A/f'{n}.png').exists() and not (R/f'{n}-before.png').exists() and n in ('water-swirls','water-spirit-a','water-spirit-b','water-column'):
  old=Image.open(A/f'{n}.png');old.save(R/f'{n}-before.png')
 im.save(A/f'{n}.png')
 report.append(dict(name=n,source=t,box=box,pivot=[85-x,79-y],opaque=int(mask.sum())))
 x0=i%4*240;y0=i//4*228;d.text((x0+2,y0+2),f'{n} / {t:.1f}',fill='white')
 z=im.resize((im.width*3,im.height*3),0);out.paste(z,(x0+4,y0+22),z)
(R/'report.json').write_text(json.dumps(report,indent=2));out.save(R/'preview.png');print(report)
