"""Actual source cels, manually bounded and backdrop-colour isolated."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
P=Path(__file__).parent
a=np.load(P/'finalcliff-frames/frames.npy',mmap_mode='r')
finish=np.load(P/'finish-frames/allframes.npy',mmap_mode='r')
def pose(name,t,box,polys,sky=True):
 q=(a[round((t-335)*30)] if t<355 else finish[round((t-355)*30)])
 im=Image.fromarray(q).convert('RGBA');m=Image.new('L',im.size);d=ImageDraw.Draw(m)
 for pts in polys:d.polygon(pts,fill=255)
 im.putalpha(m);p=np.array(im.crop(box));rgb=p[:,:,:3].astype(int);r,g,b=np.moveaxis(rgb,-1,0);mx=rgb.max(-1);mask=p[:,:,3]>0
 # Remove only near-sky backdrop touching the traced exterior. Preserve
 # actual blue clothing and the white blade highlights.
 cand=((b-r>=7)&(g-r>=3)&(b-g<=34)&(r>=65)&(g>=100)&(b>=130))|((r>=145)&(g>=145)&(b>=145)&(b>=r)&(b>=g-3)&(b-r<45))
 if sky:
  for i in range(3):mask&=~(mask&~ndimage.binary_erosion(mask,np.ones((3,3)))&cand)
 if name=='sia-land':
  yy=np.arange(p.shape[0])[:,None]
  floor=(yy>=36)&(r>145)&(g>135)&(r-g<40)&(b<g-25)
  mask&=~(floor&~ndimage.binary_erosion(mask,np.ones((3,3))))
 if name=='tanboar-hit-stars':mask&=~((r>g+8)&(r>b+15))
 p[:,:,3]=mask*255;res=Image.fromarray(p);res.save(P/'assets'/f'{name}.png');return res
spec=[
 # Head, sword drawn back, feet airborne. At 352.200 the hero is entirely
 # unobscured against the sky.
 ('sia-air-wind',352.2,(50,15,88,69),[[(53,16),(55,16),(57,18),(57,22),(58,25),(59,27),(61,28),(61,25),(61,23),(63,21),(66,20),(70,21),(72,24),(75,25),(78,25),(80,27),(80,31),(79,34),(78,37),(77,39),(79,41),(80,42),(83,43),(86,43),(87,45),(86,47),(83,48),(80,47),(79,48),(78,51),(79,54),(80,56),(81,59),(80,61),(77,62),(80,65),(81,67),(79,68),(75,68),(73,66),(74,62),(73,59),(71,58),(70,61),(69,65),(65,66),(64,64),(64,61),(66,57),(67,52),(69,49),(67,47),(67,44),(68,41),(65,40),(62,39),(60,37),(57,36),(55,34),(55,32),(58,30),(57,27),(55,25),(54,22),(52,21),(51,19),(52,17)]],True),
 # Full circular slash from adjacent source frame; green arc separately
 # masked so the open center retains transparency.
 ('sia-air-arc',352.2333333333,(60,27,109,75),[
 [(70,32),(73,31),(77,32),(80,34),(83,34),(87,35),(89,38),(89,42),(87,46),(85,48),(85,51),(82,54),(83,56),(81,59),(78,61),(75,61),(74,65),(75,69),(74,74),(69,73),(68,70),(69,66),(70,62),(67,62),(64,63),(62,61),(62,58),(64,54),(67,52),(70,52),(76,51),(78,47),(79,44),(78,42),(75,43),(71,42),(68,40),(66,37),(68,35)],
 [(71,28),(75,28),(81,28),(86,29),(91,31),(95,34),(99,38),(103,43),(106,48),(108,53),(107,57),(104,62),(100,66),(96,68),(90,70),(84,72),(81,72),(78,69),(77,64),(77,60),(79,58),(80,62),(81,66),(83,67),(87,66),(92,64),(96,61),(99,57),(101,53),(101,48),(100,44),(97,39),(94,36),(90,33),(85,31),(78,30),(73,30)]],True),
 # Landing on the lower corridor at 358.700, source boot tip at y104.
 # Rock behind the blade is excluded by the traced contour.
 ('sia-land',358.7,(50,56,90,108),[
 [(70,59),(71,58),(72,59),(73,61),(75,61),(77,63),(77,66),(79,66),(82,67),(84,69),(84,72),(83,74),(81,77),(81,79),(82,81),(86,82),(87,84),(87,86),(86,87),(83,87),(82,85),(81,85),(81,88),(80,90),(81,95),(82,98),(85,99),(87,102),(88,104),(88,106),(82,106),(80,105),(80,102),(79,98),(78,95),(78,92),(77,92),(76,95),(76,98),(75,100),(76,103),(76,106),(71,107),(70,105),(70,102),(70,99),(70,97),(71,94),(72,91),(70,90),(69,88),(67,87),(67,84),(65,86),(64,87),(63,88),(61,88),(60,86),(61,84),(63,83),(64,80),(66,78),(67,76),(69,74),(70,73),(68,72),(67,70),(66,68),(66,64),(67,62),(68,61)],
 [(51,72),(52,72),(53,73),(55,73),(56,75),(57,76),(57,78),(59,79),(59,81),(61,82),(62,84),(61,86),(59,84),(58,82),(56,80),(55,78),(54,77),(53,75),(52,75)]],True),
 # Actual separate effect, three bright star shapes around source tan boar.
 ('tanboar-hit-stars',352.4333333333,(89,61,125,100),[
 [(99,68),(103,71),(109,68),(111,69),(109,75),(114,79),(113,81),(108,81),(104,87),(102,85),(102,81),(97,81),(93,83),(91,80),(94,76),(98,75)],
 [(120,63),(122,66),(124,66),(123,69),(121,72),(119,69),(116,68),(117,65)],
 [(111,91),(114,93),(116,93),(115,96),(112,98),(110,96),(107,96),(108,93)]],True),
]
preview=Image.new('RGB',(960,480),'#547a92');d=ImageDraw.Draw(preview)
for i,(name,t,box,poly,sky) in enumerate(spec):
 im=pose(name,t,box,poly,sky);q=im.resize((im.width*4,im.height*4),0);x=i%2*480;y=i//2*240
 preview.paste(q,(x+8,y+18),q);d.text((x+8,y+4),f'{name} / {t:.3f}',fill='white')
preview.save(P/'qa/v16-source-animation-poses.png')
