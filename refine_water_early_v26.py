"""Actual source early Water cels; fixed caster/effect anchor as v20."""
from pathlib import Path
import numpy as np,subprocess,json
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
P=Path(__file__).parent;R=P/'qa/water-v26';A=P/'assets';R.mkdir(exist_ok=True)
def frame(i):
 b=subprocess.check_output(['ffmpeg','-v','error','-i',str(P.parent/'reference/videoplayback.mp4'),'-vf',f'select=eq(n\\,{i}),scale=240:160:flags=neighbor','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
 return np.frombuffer(b,np.uint8).reshape(160,240,3)
ref0=frame(7710);ref1=frame(7752)
actor=np.zeros((160,240),bool);q=np.array(Image.open(A/'sia-cast-water.png'));actor[59:110,65:101]=q[:,:,3]>0
out=Image.new('RGB',(800,410),'#587886');d=ImageDraw.Draw(out);report=[]
for j,(n,i) in enumerate([('water-swirls-early-a',7712),('water-swirls-early-b',7714)]):
 src=frame(i);v=src.astype(int);r,g,b=v.transpose(2,0,1);mx=v.max(2);mn=v.min(2)
 delta=np.minimum(np.max(abs(v-ref0.astype(int)),2),np.max(abs(v-ref1.astype(int)),2))
 cyan=((b>90)&(b-r>18)&(g-r>7)&(b-g>-12)) | ((mn>145)&(b>=r-12))
 m=cyan&(delta>16)&~actor
 # Only observed pixels nearby the clearly visible effect, not blue
 # clothing or bright character pixels. Protect original cyan strokes.
 x,y,X,Y=52,49,116,95;q=np.dstack([src[y:Y,x:X],m[y:Y,x:X].astype(np.uint8)*255]);mask=q[:,:,3]>0
 lab,k=ndi.label(mask,np.ones((3,3)));cnt=np.bincount(lab.ravel());cnt[0]=0;mask &= cnt[lab]>=2;q[:,:,3]=mask*255
 im=Image.fromarray(q);im.save(A/f'{n}.png')
 ix=j*400;d.text((ix+2,2),f'Source {i/30:.3f}s: extracted effect',fill='white')
 z=im.resize((320,230),0);out.paste(z,(ix+6,25),z)
 o=Image.fromarray(src[42:112,50:113]).resize((126,140),0);out.paste(o,(ix+8,260));report.append(dict(name=n,frame=i,t=i/30,box=[x,y,X,Y],pivot=[85-x,79-y],pixels=int(mask.sum())))
out.save(R/'early-preview.png');json.dump(report,open(R/'early-swirls.json','w'),indent=2);print(report)
