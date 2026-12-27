"""Actual source enemy reach, animated energy pickup, owl and player swing frames."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'skyway-frames';A=P/'assets';a=np.load(R/'frames.npy');hi=np.load(P/'high-frames'/'frames.npy')
def f(t):return a[round((t-264)*30)] if t<=301 else hi[round((t-301)*30)]
def pose(n,t,box,poly,sky=True,flip=False):
 q=Image.fromarray(f(t)).convert('RGBA');m=Image.new('L',q.size);ImageDraw.Draw(m).polygon(poly,fill=255);q.putalpha(m);q=np.array(q.crop(box));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);mask=q[:,:,3]>0
 if sky:mask &= ~((r>=48)&(g-r>=10)&(b-g>=3)&(b-g<=47)&(b-r>=20)&(g-r<=65)&(b>98))
 lab,k=ndimage.label(mask);cnt=np.bincount(lab.flatten());cnt[0]=0;mask&=cnt[lab]>=2;q[:,:,3]=mask*255
 im=Image.fromarray(q)
 if flip:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 im.save(A/f'{n}.png')
# Enemy is visibly a short weapon reach, not a proven detached projectile.
# The separate blue object is world-stationary and is collected at 268.5s.
pose('reach-idle',268.0,(74,74,103,120),[(83,77),(88,75),(94,77),(97,81),(96,87),(99,89),(101,93),(98,96),(94,96),(90,94),(90,101),(91,107),(90,111),(91,116),(89,119),(84,119),(81,117),(79,119),(76,118),(77,112),(78,108),(77,104),(75,102),(75,97),(77,91),(79,87),(80,81)])
pose('reach-windup',268.5,(65,100,98,151),[(68,105),(72,103),(76,106),(79,102),(84,101),(88,105),(88,111),(86,114),(92,115),(96,117),(96,121),(92,122),(87,119),(87,124),(88,129),(91,135),(91,140),(94,144),(93,148),(88,149),(85,146),(84,141),(82,138),(81,143),(81,148),(76,149),(75,146),(76,140),(76,135),(73,130),(73,124),(71,120),(69,115),(67,113)])
pose('reach-extend',271.0,(91,32,140,75),[(96,41),(100,35),(108,33),(113,34),(116,37),(115,40),(120,39),(127,38),(131,35),(134,33),(138,36),(139,40),(137,42),(133,41),(129,43),(124,44),(119,44),(115,47),(111,50),(108,53),(107,57),(104,62),(107,65),(108,70),(105,73),(100,73),(98,70),(97,67),(94,67),(92,64),(94,61),(95,57),(93,53),(94,48)])
# Source stagger/star frame; source enemy white-flash is a real game effect.
pose('reach-stagger',273.5,(100,27,135,72),[(101,30),(106,28),(110,30),(110,35),(113,36),(118,35),(119,39),(123,35),(125,36),(123,41),(127,44),(124,46),(126,49),(132,50),(134,53),(132,57),(129,55),(126,58),(123,57),(122,63),(124,67),(122,70),(117,71),(114,68),(112,65),(113,61),(109,58),(106,54),(104,51),(102,47),(102,41)])
# Source blue orb appears at the same world location through camera pans.
for n,t,box in [('blue-wing-a',265.5,(69,92,86,105)),('blue-wing-b',268.0,(150,87,164,103))]:
 x,y,X,Y=box;q=f(t)[y:Y,x:X];r,g,b=np.moveaxis(q.astype(int),-1,0)
 m=((b>166)&(b-r>42)&(g-r>8))|((q.min(axis=-1)>178)&(b>195))
 im=Image.new('L',(q.shape[1],q.shape[0]));d=ImageDraw.Draw(im)
 d.polygon([(1,4),(4,2),(8,1),(12,2),(15,4),(15,7),(12,10),(9,12),(6,11),(3,9),(1,7)] if n.endswith('a') else [(2,5),(4,2),(8,1),(11,3),(12,6),(11,10),(8,13),(4,12),(2,9)],fill=255)
 m&=np.asarray(im)>0
 m=ndimage.binary_fill_holes(m)
 lab,k=ndimage.label(m);c=np.bincount(lab.flatten());c[0]=0;m&=c[lab]>=2
 Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/f'{n}.png')
# Source air attack and separate standing slash follow-through; standardized
# right-facing with pixel-exact horizontal mirroring of the left-facing pose.
pose('sia-air-slash',272.5,(130,65,181,109),[(147,72),(153,69),(158,67),(166,67),(168,71),(167,76),(164,80),(162,83),(166,87),(171,88),(177,93),(179,98),(176,103),(173,107),(168,107),(168,101),(164,99),(162,105),(159,105),(157,101),(156,96),(153,93),(150,89),(148,84),(143,84),(141,89),(143,94),(149,99),(158,102),(161,105),(160,108),(151,107),(143,103),(136,97),(132,90),(131,84),(134,80),(136,84),(135,91),(139,95),(145,96),(148,89),(146,82)],True,True)
pose('sia-slash-follow',303.0,(84,65,136,107),[(86,67),(89,68),(88,72),(92,77),(95,79),(99,80),(103,78),(105,72),(107,70),(115,68),(120,66),(126,69),(128,73),(127,77),(123,79),(119,79),(118,83),(121,87),(125,90),(129,94),(133,100),(134,105),(128,105),(125,101),(122,96),(119,94),(115,97),(114,104),(109,104),(107,101),(108,97),(103,96),(97,93),(91,88),(87,82),(86,75)],True,True)
pose('reach-fallen',309.0,(128,120,192,137),[(127,125),(130,122),(134,122),(139,124),(143,125),(147,124),(151,122),(154,124),(156,128),(161,130),(166,128),(171,126),(173,129),(172,132),(178,132),(183,131),(190,130),(192,133),(190,135),(182,135),(175,134),(168,135),(160,134),(151,134),(143,132),(136,133),(130,130),(126,129)],False)
# Actual source pickup dissolve: white skeleton then loose particles.
for n,t,box in [('skull-dissolve-a',265.5,(136,112,162,149)),('skull-dissolve-b',265.8,(135,111,161,148))]:
 x,y,X,Y=box;q=f(t)[y:Y,x:X];m=(q.min(axis=-1)>172)&(q.max(axis=-1)-q.min(axis=-1)<80);m[:,24:]=False
 Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/f'{n}.png')
# Pink companion resting and three distinct source flight frames. Default
# flight faces left in source; mirror right-facing takeoff to maintain pivots.
pose('companion-rest',285.0,(46,117,80,144),[(48,127),(50,123),(54,121),(58,119),(65,119),(69,121),(74,125),(76,129),(78,134),(78,138),(75,141),(70,142),(66,141),(61,143),(55,142),(51,140),(47,138),(47,134)])
pose('companion-wing-up',296.5,(119,28,166,66),[(122,45),(125,42),(129,41),(134,43),(137,46),(139,41),(141,36),(144,30),(147,29),(149,32),(148,36),(150,33),(152,31),(154,34),(154,38),(157,35),(160,33),(161,36),(160,41),(158,46),(159,50),(162,52),(165,54),(162,57),(158,58),(158,62),(154,64),(150,63),(146,61),(141,61),(137,63),(131,64),(126,62),(123,59),(121,55),(120,51),(121,48)],True)
pose('companion-wing-down',297.0,(51,31,96,72),[(54,43),(56,38),(60,35),(67,33),(71,35),(74,38),(77,36),(84,35),(88,33),(91,34),(93,38),(91,42),(94,45),(91,48),(86,48),(87,52),(90,55),(87,57),(83,58),(79,57),(77,62),(74,67),(71,70),(67,69),(65,64),(61,64),(57,61),(55,57),(53,53),(53,49)])
pose('companion-wing-fold',290.2,(100,76,146,104),[(102,84),(105,81),(109,84),(113,82),(118,81),(123,83),(129,82),(132,78),(138,78),(141,82),(143,86),(143,91),(141,95),(138,99),(132,101),(126,100),(123,101),(120,103),(115,101),(112,98),(109,99),(106,96),(104,92),(102,89)],True,True)
# Source second guard corpse from 309 actual frame: select source visible
# horizontal enemy, not the wood beneath it. Exact source pose used for both.
# High-frame source positions derived from native screenshots.
# HUD 16/17/18 actual digit glyphs, cropped from the recording.
for n,t in [('16',283.0),('17',297.0),('18',309.0)]:
 q=f(t)[27:46,121:143];v=q.astype(int);white=q.min(axis=-1)>145;dark=(q.max(axis=-1)<125)&ndimage.binary_dilation(white)
 im=Image.new('L',(22,19));d=ImageDraw.Draw(im);d.polygon([(1,5),(5,3),(8,2),(9,4),(8,8),(7,12),(7,17),(2,17),(2,13),(3,9),(3,8),(1,8)],fill=255);d.polygon([(10,3),(14,2),(18,2),(21,4),(20,9),(20,15),(17,18),(11,18),(9,14),(10,9)],fill=255)
 m=np.asarray(im)>0;m&=ndimage.binary_fill_holes((ndimage.binary_dilation(dark)&white)|dark);Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/f'hud-{n}.png')
# Actual source portrait/dialogue, source sky/terrain remains independently
# rendered. Right-side owl portrait and ellipsis use actual source placement.
ref=f(290.0).astype(int)
for i,t in enumerate([286.0,287.0,288.0]):
 q=f(t);delta=np.max(abs(q.astype(int)-ref),axis=-1);mask=np.zeros((160,240),bool)
 if i==1:
  mask[101:160,176:240]=True
  w=(q.min(axis=-1)>148)&(delta>20);w[:108]=False;w[123:]=False;w[:,:142]=False;w[:,174:]=False
  d=(q.max(axis=-1)<125)&ndimage.binary_dilation(w);mask|=w|d
 else:
  mask[101:160,:64]=True
  w=(q.min(axis=-1)>155)&(delta>20);w[:101]=False;w[:,:70]=False;w[152:]=False
  d=(q.max(axis=-1)<125)&ndimage.binary_dilation(w)
  txt=ndimage.binary_closing(w|d);txt=ndimage.binary_fill_holes(txt);txt|=w|d;txt[:101]=False;txt[:,:70]=False;txt[152:]=False
  mask|=txt
 Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/f'companion-tutorial-{i}.png')
out=Image.new('RGB',(960,440),'#52778e');d=ImageDraw.Draw(out)
for i,n in enumerate(['reach-idle','reach-windup','reach-extend','reach-stagger','sia-air-slash','companion-rest','companion-wing-up','companion-wing-down']):
 q=Image.open(A/f'{n}.png');x=i%4*240;y=i//4*220;d.text((x+4,y+2),n,fill='white');q=q.resize((q.width*3,q.height*3),0);out.paste(q,(x+4,y+20),q)
out.save(A/'skyway-actor-preview.png')
