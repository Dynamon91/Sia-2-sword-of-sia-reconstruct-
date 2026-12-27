"""Trace source silhouettes at native resolution; no new/drawn content."""
from pathlib import Path
import numpy as np
from scipy import ndimage
from PIL import Image,ImageDraw
P=Path(__file__).parent
a=np.load(P/'finalcliff-frames/frames.npy',mmap_mode='r')
finish=np.load(P/'finish-frames/allframes.npy',mmap_mode='r')
# crop and mask from actual supplied frame. Pivots are contact reference,
# relative to the selected box, and integrated by pack_obj.
def pose(name,t,box,pts):
 im=Image.fromarray((a[round((t-335)*30)] if t<355 else finish[round((t-355)*30)])).convert('RGBA')
 m=Image.new('L',im.size);ImageDraw.Draw(m).polygon(pts,fill=255)
 im.putalpha(m)
 im=im.crop(box)
 q=np.asarray(im).copy()
 # Only remove source backdrop colors connected to the outside of the
 # traced silhouette; keep blue garment, white blade, and eye pixels.
 rgb=q[:,:,:3].astype(int);r,g,b=np.moveaxis(rgb,-1,0);mask=q[:,:,3]>0
 sky=((b-r>=7)&(g-r>=3)&(b-g<=34)&(r>=65)&(g>=100)&(b>=130))
 pale=(r>=145)&(g>=145)&(b>=145)&(b>=r)&(b>=g-3)&(b-r<45)
 purple=(r>=85)&(r<=180)&(g<r-9)&(b>=g+5)&(b>=r-20)&(b<=r+35)
 candidates=sky|pale
 if name.startswith('tan'):candidates|=purple
 if name in ('finalguard-idle','sia-victory-start'):
  yy=np.arange(q.shape[0])[:,None]
  candidates|=(yy>=q.shape[0]-10)&(r>145)&(g>140)&(r-g<45)&(b<g-20)
 for _ in range(3):
  edge=mask&~ndimage.binary_erosion(mask,np.ones((3,3)))
  mask &= ~(edge&candidates)
 q[:,:,3]=mask*255
 im=Image.fromarray(q)
 im.save(P/'assets'/f'{name}.png')
 return im
# Two unobscured gait poses, both facing left, not mirrored substitutes
# of the purple lower corridor boar, plus the real tan down pose.
spec=[
 ('tanboar-a',351.4,(144,75,188,107),[(149,80),(149,78),(151,80),(153,80),(154,77),(155,80),(158,80),(159,75),(161,78),(166,78),(175,82),(179,84),(180,88),(184,89),(186,92),(186,95),(184,94),(182,91),(180,91),(178,96),(178,100),(180,103),(179,105),(176,105),(174,102),(174,98),(170,96),(166,95),(166,101),(164,101),(162,96),(160,95),(159,99),(155,99),(154,101),(151,100),(153,97),(146,99),(145,96),(148,92),(149,88),(151,86),(149,84)]),
 ('tanboar-b',351.533,(105,77,150,106),[(112,80),(113,78),(115,81),(117,80),(118,77),(119,81),(122,81),(125,78),(127,82),(132,82),(138,83),(140,85),(142,86),(146,84),(148,85),(145,87),(141,88),(141,93),(143,96),(146,97),(147,100),(144,100),(141,98),(139,100),(137,96),(134,96),(129,98),(126,98),(124,101),(121,104),(119,103),(122,100),(121,98),(117,99),(116,102),(113,101),(114,98),(110,99),(107,98),(106,96),(109,94),(111,91),(113,89),(114,85),(112,83)]),
 ('tanboar-down',354.4,(20,84,58,108),[(26,91),(27,89),(32,90),(36,86),(39,85),(45,85),(49,88),(51,92),(54,95),(56,97),(56,99),(52,99),(55,101),(53,103),(48,101),(46,103),(44,104),(43,106),(38,106),(35,104),(30,106),(27,104),(23,104),(22,102),(26,100),(24,99),(26,96)]),
 # Grounded stagger and one-foot recoil observed repeatedly under sacks.
 ('sia-hurt-a',348.6,(45,60,88,106),[(55,63),(57,61),(63,61),(66,64),(66,65),(72,65),(75,67),(76,71),(77,73),(81,72),(84,69),(87,70),(87,72),(84,74),(80,74),(76,76),(74,77),(74,80),(77,82),(81,84),(83,88),(83,92),(85,95),(86,100),(84,102),(78,102),(77,98),(78,94),(76,90),(73,88),(70,91),(69,95),(67,98),(67,104),(63,105),(60,103),(61,100),(62,96),(64,93),(64,89),(61,88),(59,91),(56,90),(54,86),(49,82),(46,77),(46,74),(49,74),(51,77),(56,82),(59,82),(62,79),(62,74),(59,73),(56,76),(54,74),(53,69),(54,66)]),
 ('sia-hurt-b',349.8,(34,57,90,107),[(47,65),(49,63),(55,63),(58,65),(60,68),(63,69),(65,66),(64,63),(65,60),(67,57),(70,57),(71,60),(69,62),(68,65),(67,67),(67,69),(69,71),(69,75),(67,79),(66,80),(71,81),(74,80),(78,82),(80,85),(84,85),(85,83),(88,84),(88,87),(85,90),(82,93),(80,92),(78,88),(77,87),(74,88),(72,90),(69,91),(68,94),(68,97),(70,100),(69,105),(64,105),(61,104),(62,101),(63,97),(63,93),(62,90),(59,92),(56,95),(52,96),(51,98),(47,97),(44,100),(39,101),(34,100),(34,98),(38,96),(43,95),(47,94),(48,90),(51,90),(54,89),(58,85),(58,81),(61,79),(60,77),(60,74),(58,74),(55,75),(50,74),(47,72),(46,70)]),
]
spec += [
 ('sia-victory-start',365.1,(133,62,168,108),[(141,65),(144,63),(150,63),(153,65),(156,68),(157,72),(159,74),(161,74),(163,72),(165,73),(166,75),(165,78),(162,79),(159,80),(157,79),(156,82),(157,86),(157,90),(155,91),(158,95),(160,98),(162,101),(162,104),(155,104),(153,102),(153,99),(151,96),(150,93),(148,97),(148,100),(146,104),(140,104),(140,101),(142,97),(144,94),(145,92),(143,90),(142,88),(140,90),(141,94),(139,100),(136,104),(134,103),(134,99),(136,94),(137,91),(136,90),(135,88),(136,85),(138,83),(138,80),(140,78),(141,75),(139,75),(139,72),(139,68)]),
 ('finalguard-idle',363.6,(120,44,145,91),[(129,45),(136,45),(139,48),(139,50),(140,53),(139,56),(141,58),(141,60),(139,63),(141,65),(141,69),(140,72),(141,75),(141,78),(139,80),(139,84),(141,86),(141,88),(138,89),(134,88),(132,86),(130,87),(126,87),(125,85),(127,83),(129,81),(129,77),(128,74),(129,70),(128,67),(129,65),(126,63),(123,66),(121,66),(120,64),(122,61),(125,59),(127,58),(128,56),(125,58),(122,58),(122,55),(125,52),(127,51),(127,48)]),
]
preview=Image.new('RGB',(960,660),'#547a92');d=ImageDraw.Draw(preview)
for i,(n,t,box,pts) in enumerate(spec):
 im=pose(n,t,box,pts);q=im.resize((im.width*4,im.height*4),0);x=i%3*320;y=i//3*220
 preview.paste(q,(x+8,y+18),q);d.text((x+8,y+4),f'{n} / {t:.3f}',fill='white')
preview.save(P/'qa/polish-source-poses.png')
q=np.array(Image.open(P/'assets/finalguard-idle.png'))
q[:,:,:3]=[248,248,240] # white flash color measured in source at 363.8
Image.fromarray(q).save(P/'assets/finalguard-flash.png')
# Final helmet guard's grounded fall frame. Both source frames have the
# same camera origin (2272,-1376). The player's leg occludes the left half
# at 364.600 and the middle/right at 364.900; retain the visible source
# weapon/boots from the latter and the visible raised torso from the former.
# The resulting pose is a source composite, not an original unoccluded cel.
x0,y0,x1,y1=112,84,176,107
q=finish[round((364.9-355)*30),y0:y1,x0:x1].copy()
q[:,144-x0:]=finish[round((364.6-355)*30),y0:y1,144:x0+64]
mask=Image.new('L',(64,23));md=ImageDraw.Draw(mask)
parts=[[(113,100),(115,100),(117,101),(120,101),(130,100),(130,95),(133,95),(136,97),(136,98),(138,98),(140,97),(142,99),(143,100),(144,102),(144,105),(141,105),(138,103),(136,102),(134,103),(131,102),(128,103),(120,104),(117,104),(116,106),(113,105),(112,103)],
 [(143,95),(145,94),(147,93),(148,91),(149,89),(151,90),(154,92),(156,94),(159,94),(161,92),(163,90),(164,88),(167,86),(170,86),(172,88),(174,89),(175,91),(175,95),(173,96),(173,99),(171,101),(171,103),(168,104),(144,104),(142,102),(142,100),(144,98)]]
for pts in parts:md.polygon([(x-x0,y-y0) for x,y in pts],fill=255)
rgb=q.astype(int);r,g,b=np.moveaxis(rgb,-1,0);m=np.array(mask)>0
bg=((b-r>=7)&(g-r>=3)&(b-g<=34)&(r>=65)&(g>=100)&(b>=130))|((r>155)&(g>145)&(r-g<40)&(b<g-25))
for _ in range(2):m &= ~(m&~ndimage.binary_erosion(m,np.ones((3,3)))&bg)
im=Image.fromarray(np.dstack([q,m.astype(np.uint8)*255]))
im.save(P/'assets/finalguard-down.png')
