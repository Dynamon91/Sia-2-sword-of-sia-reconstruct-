"""Extract the visible opening area art from the user's recording.

No generated or borrowed art; conservative cropped viewport excludes the
source's permanent creator banner/avatar. Reconstructed occluded background
uses pixels visible in another recorded frame at the same camera position.
Sprite alpha is derived from the motion mask and source; compression can
leave edge pixels, so this is not original game tile data.
"""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
import json
P=Path(__file__).parent;R=P.parent/'analysis/start';A=P/'assets'
def frame(t):
 return np.asarray(Image.open(R/f'{t}.png').convert('RGB').resize((240,160),Image.Resampling.NEAREST),dtype=np.uint8).copy()
a=frame('114.5');b=frame('120.5');bg=a.copy()
c=frame('120.6')
# In B the heroine is on the central ladder, revealing the left ground.
bg[111:160,29:67]=b[111:160,29:67]
# In B the gem has been collected; preserve newly revealed same-camera sky.
bg[65:79,108:126]=c[66:80,108:126]
# Strict safe viewport excludes all recording elements; upper part of level
# and far right are unavailable, not invented. Scene pixels are only observed.
safe=(0,13,206,160)
visible=bg.copy();visible[:13]=0;visible[13:32,206:]=0
Image.fromarray(visible).save(A/'opening-background.png')
def extract(name,t,box,threshold,base=bg,dy=0):
 q=frame(t);x0,y0,x1,y1=box
 im=q[y0:y1,x0:x1];ref=base[y0-dy:y1-dy,x0:x1]
 dist=np.max(np.abs(im.astype('int16')-ref.astype('int16')),axis=2)
 m=dist>threshold
 # Repair only simple mask holes; preserve all opaque source RGB.
 label,n=ndimage.label(m)
 if n:
  counts=np.bincount(label.ravel());counts[0]=0
  largest=counts.argmax();m=label==largest
 m=ndimage.binary_fill_holes(m)
 out=np.zeros((*m.shape,4),dtype=np.uint8);out[:,:,:3]=im;out[:,:,3]=m*255
 Image.fromarray(out).save(A/f'{name}.png')
 print(name,box,'pixels',np.count_nonzero(m))
 return {'name':name,'timestamp':t,'source_box':box,'alpha_pixels':int(np.count_nonzero(m))}
meta=[]
meta.append(extract('sia-idle','114.5',(29,111,67,159),26))
meta.append(extract('sia-jump','119.5',(39,66,79,115),31))
meta.append(extract('sia-attack','117.5',(49,109,113,159),29))
# climbing at 120.5 overlaps the ladder, background from 114.5 has same foreground.
meta.append(extract('sia-climb','120.6',(98,79,132,142),30,dy=1))

meta.append(extract('gem','114.5',(108,65,127,81),24))
(A/'provenance.json').write_text(json.dumps({'safe_source_native_grid':safe,'full_view_mask':[[0,0,240,13],[206,13,34,19]],'source_resolution':[540,360],'analysis_grid':[240,160],'background_source_frames':['114.5','120.5','120.6'],'sprites':meta},indent=2))
# Contact sheet for visual-only extraction QA.
out=Image.new('RGB',(960,570),'#52677a');d=ImageDraw.Draw(out)
for i,n in enumerate(['sia-idle','sia-jump','sia-attack','sia-climb','gem']):
 q=Image.open(A/f'{n}.png');q=q.resize((q.width*3,q.height*3),Image.Resampling.NEAREST)
 x=10+i*155;d.text((x,10),n,fill='white');out.paste(q,(x,30),q)
q=Image.open(A/'opening-background.png');out.paste(q.resize((412,294),Image.Resampling.NEAREST),(10,265))
out.save(P/'qa/extraction-preview.png')
