"""Pack screen-space source UI as RGBA layers. Energy state variants retain
the original meter silhouette and use actual depleted-stone source colors."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
P=Path(__file__).parent;A=P/'assets'
full=np.array(Image.open(A/'energy-full.png'));part=np.array(Image.open(A/'energy-part.png'))
# Source UI shown at bottom left exactly as in footage. Use source full and
# observed partial; progressively darken actual blue stones with the source
# dark-blue donor, never altering the hardware-independent shape.
r,g,b=np.moveaxis(full[:,:,:3].astype(int),-1,0)
blue=(b>r+22)&(g>r+10)&(full[:,:,3]>0)
depleted=np.median(part[5:10,17:25,:3].reshape(-1,3),axis=0).astype(np.uint8)
from PIL import Image
for count in range(6):
 q=full.copy()
 if count<5:
  q=part.copy()
  # Centre stone already dark in observed partial. Remaining stones are
  # darkened symmetrically in the same captured color range.
  xs=np.indices(blue.shape)[1]
  for l,h in [(10,17),(25,33),(3,10),(33,42)][:4-count]:
   m=blue&(xs>=l)&(xs<h)&(np.indices(blue.shape)[0]<17)
   q[m,:3]=depleted
 im=Image.new('RGBA',(240,160));a=Image.fromarray(q);im.paste(a,(4,131),a);im.save(A/f'ui-energy-{count}.png')
im=Image.new('RGBA',(240,160));a=Image.open(A/'heart-hud.png');im.paste(a,(211,137),a);im.save(A/'ui-heart.png')
