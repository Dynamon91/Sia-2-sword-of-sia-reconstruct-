"""Actual source ledge-hang/pull poses, lever and dialogue. Alpha drawn on
native recording pixels and cleans adjacent source sky/terrain halos."""
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
from pathlib import Path
P=Path(__file__).parent;R=P/'climb-frames';A=P/'assets';a=np.load(R/'frames.npy')
def f(t):return a[round(t*30)-4884]
def pose(n,t,box,poly,sky=True):
 q=Image.fromarray(f(t)).convert('RGBA');m=Image.new('L',q.size);ImageDraw.Draw(m).polygon(poly,fill=255);q.putalpha(m);q=np.array(q.crop(box))
 r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);mask=q[:,:,3]>0
 if sky:mask&=~((r>=48)&(g-r>=10)&(b-g>=3)&(b-g<=47)&(b-r>=20)&(g-r<=65)&(b>98))
 lab,k=ndimage.label(mask);cnt=np.bincount(lab.flatten());cnt[0]=0;mask&=cnt[lab]>=4;q[:,:,3]=mask*255
 Image.fromarray(q).save(A/f'{n}.png')
# Source facing left. Hand holds right lip, body below the platform.
pose('sia-hang',165.3,(70,55,104,97),[(85,57),(90,56),(96,58),(101,61),(102,68),(100,71),(96,70),(93,73),(94,77),(95,81),(91,85),(87,87),(86,91),(83,96),(79,95),(77,92),(79,88),(82,85),(79,81),(75,81),(71,78),(73,75),(78,73),(82,70),(82,64)])
# Two real stages of the pull-up, not a generic ladder sprite.
pose('sia-pull-a',165.4,(70,51,104,89),[(86,53),(92,52),(96,55),(101,58),(103,62),(101,66),(97,67),(94,66),(94,70),(98,73),(98,78),(97,85),(94,88),(91,87),(91,83),(88,80),(85,78),(83,80),(81,85),(77,87),(72,85),(71,83),(75,80),(78,75),(82,73),(81,70),(84,67),(85,63),(85,58)])
pose('sia-pull-b',165.5,(65,50,90,92),[(69,52),(75,51),(80,52),(85,55),(87,59),(85,63),(81,66),(83,69),(86,73),(84,78),(82,83),(81,88),(77,91),(73,90),(73,86),(74,82),(71,80),(67,85),(66,84),(67,78),(71,72),(72,68),(69,65),(67,60),(67,55)])
# Source running guard from the lever shelf, distinct from stationary/raised poses.
pose('guard-walk',178.2,(50,30,87,72),[(69,33),(75,32),(80,33),(82,36),(81,41),(78,44),(81,48),(84,53),(83,57),(78,57),(76,62),(80,65),(80,69),(75,70),(71,67),(69,62),(65,60),(61,63),(59,67),(56,70),(54,68),(55,64),(58,58),(61,54),(61,49),(55,49),(52,47),(52,44),(60,43),(65,40),(68,37)])
# Source ninth and tenth counter (single and double digit).
pose('hud-9',171.3,(128,27,141,46),[(132,29),(136,29),(138,32),(138,37),(136,40),(134,44),(130,44),(130,40),(133,37),(130,35),(130,31)],False)
pose('hud-10',176.3,(121,27,141,46),[(122,30),(126,28),(130,29),(130,34),(132,29),(136,28),(140,30),(140,43),(137,45),(133,44),(131,40),(129,45),(125,44),(125,34),(122,35)],False)
# Digit silhouettes: reject source yellow-rock background adjacent to
# the double digit; preserve white core and dark outline from source.
q=np.array(Image.open(A/'hud-10.png'));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0)
core=(r>150)&(g>120)&(b>100)&(r-b<100)&(q[:,:,3]>0)
# true glyph is bright neutral with reddish outline, not gold rock.
core&=(q[:,:,:3].min(axis=-1)>150)
keep=ndimage.binary_dilation(core,iterations=1)&(q[:,:,3]>0)
q[~keep,3]=0;Image.fromarray(q).save(A/'hud-10.png')
# Lever off and on are actual object art; anchor both bases at same floor.
def lever(name,t,box,points,bottom):
 q=Image.fromarray(f(t)).convert('RGBA');m=Image.new('L',q.size);ImageDraw.Draw(m).polygon(points,fill=255);q.putalpha(m);q=q.crop(box)
 out=Image.new('RGBA',(40,44));out.paste(q,(2,44-bottom),q);out.save(A/f'lever-{name}.png')
lever('off',178.3,(20,41,50,84),[(22,55),(26,53),(32,54),(47,42),(49,43),(36,57),(35,61),(34,77),(38,80),(37,83),(23,83),(21,80),(24,75),(22,63)],43)
lever('on',181.8,(99,121,129,151),[(101,124),(105,121),(111,122),(115,126),(127,140),(128,142),(126,143),(114,131),(113,140),(115,147),(117,150),(101,150),(100,147),(102,141),(100,131)],30)
# Actual source tutorial text, independent from terrain and original UI portrait.
ref=f(177.3).astype(int)
for i,t in enumerate([176.3,176.8]):
 q=f(t);delta=np.max(abs(q.astype(int)-ref),axis=-1);mask=np.zeros((160,240),bool);mask[101:160,:64]=True
 white=(q.min(axis=-1)>148)&(delta>20);white[:102]=False;white[:,:70]=False;white[150:]=False
 if i==1:white[136:]=False
 ink=(q.max(axis=-1)<115)&ndimage.binary_dilation(white,iterations=1)&(delta>15)
 txt=(ndimage.binary_dilation(white)&(delta>24))|white|ink
 txt=ndimage.binary_fill_holes(txt);txt|=(q.min(axis=-1)>155)&ndimage.binary_dilation(ink)
 txt[:101]=False;txt[:,:65]=False;txt[150:]=False;mask|=txt
 Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/f'lever-tutorial-{i}.png')
out=Image.new('RGB',(960,344),'#52778e')
for i,n in enumerate(['sia-hang','sia-pull-a','sia-pull-b','lever-off','lever-on','thorn-overlay','hud-9','hud-10']):
 q=Image.open(A/f'{n}.png');q=q.resize((q.width*3,q.height*3),0);x=(i%5)*192;y=(i//5)*160;out.paste(q,(x,y),q)
out.save(A/'climb-actor-preview.png')
