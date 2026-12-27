"""Refine alpha masks from actual source colors, keeping opaque source pixels.
Remove source sky/ground halos and disconnected remnants; never erase genuine
white spell glows or inner clothing highlights. Extract extra real poses."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'energy-frames';A=P/'assets'
a=np.load(R/'frames.npy')
def pose(name,t,box,polygon):
 f=Image.fromarray(a[round(t*30)-4530]).convert('RGBA');mask=Image.new('L',f.size);ImageDraw.Draw(mask).polygon(polygon,fill=255);f.putalpha(mask);f.crop(box).save(A/f'{name}.png')
# Source running frames from 151.4, 151.5 and 158.0. Each pose has a
# different foot/body position. Coordinates are native source pixels.
pose('sia-walk-b',151.4,(53,60,92,108),[(65,63),(71,62),(77,65),(79,69),(84,69),(88,72),(88,79),(85,83),(90,85),(89,89),(85,91),(87,96),(90,100),(88,105),(84,107),(81,102),(78,98),(75,94),(68,94),(64,97),(56,97),(56,93),(60,89),(65,88),(63,84),(60,84),(60,79),(64,76),(69,75),(65,72)])
pose('sia-walk-c',151.5,(60,63,90,108),[(67,65),(72,64),(78,68),(83,68),(88,71),(88,79),(85,83),(86,90),(83,94),(82,100),(85,104),(84,107),(77,107),(74,101),(75,96),(72,93),(69,97),(65,99),(62,96),(62,92),(65,87),(62,86),(62,82),(65,78),(68,76),(66,72)])
pose('sia-walk-d',158.0,(58,53,97,103),[(63,56),(73,54),(79,59),(83,62),(85,68),(89,73),(86,78),(82,84),(86,90),(93,97),(90,101),(85,100),(79,94),(76,88),(73,91),(68,96),(63,96),(60,92),(63,87),(66,84),(64,80),(61,80),(61,74),(63,69)])
# Original sword swing hold/arc from source 155.2 (green crescent is real).
pose('sia-swing-b',163.5,(59,55,119,108),[(68,67),(74,65),(80,68),(82,70),(86,70),(88,73),(88,79),(86,84),(91,87),(94,90),(98,87),(101,79),(104,70),(105,64),(96,59),(95,57),(103,59),(109,65),(115,71),(118,80),(117,88),(113,94),(108,98),(98,98),(94,94),(91,91),(88,94),(89,99),(92,104),(91,107),(85,107),(83,101),(80,96),(75,95),(71,99),(68,104),(61,106),(59,104),(63,98),(67,94),(70,90),(64,87),(64,84),(67,81),(71,79),(69,74)])
# Source charge from 164.0, away from the sign. Genuine white hand highlight
# kept; the orb to its right is a separate captured effect.
pose('sia-charge',164.0,(51,61,89,108),[(57,65),(62,62),(68,64),(74,66),(78,68),(78,75),(76,79),(81,78),(85,75),(87,76),(87,81),(85,83),(79,83),(77,87),(76,91),(79,98),(82,104),(80,107),(74,107),(71,101),(72,95),(68,95),(65,102),(63,106),(58,107),(60,99),(60,93),(56,96),(54,103),(52,106),(51,102),(54,93),(56,89),(56,83),(58,78),(57,74),(57,69)])
# Clean masks for all existing actor poses and the new extra poses.
names=['sia-idle','sia-walk','sia-walk-b','sia-walk-c','sia-walk-d','sia-jump','sia-attack','sia-swing-b','sia-charge','sia-climb','sia-crawl-a','sia-crawl-b','guard-idle','guard-raised','guard-fallen','mace-idle','mace-raise','mace-down','bird-rest','bird-fly-a','bird-fly-b']
stats=[]
for n in names:
 q=np.array(Image.open(A/f'{n}.png').convert('RGBA'));m=q[:,:,3]>0;before=int(m.sum())
 r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0)
 # Actual unoccupied source sky is blue gray, unlike the heroine's saturated
 # blue costume and the guards' olive/purple/brown clothes.
 sky=(r>=48)&(g-r>=10)&(b-g>=3)&(b-g<=47)&(b-r>=20)&(g-r<=65)&(b>98)
 pale=(r>150)&(g>128)&(r>=g-8)&(g>b+12)&(b<190)
 nearwhite=(q[:,:,:3].min(axis=-1)>172)&(q[:,:,:3].max(axis=-1)-q[:,:,:3].min(axis=-1)<28)
 if n in ['sia-walk-b','sia-walk-c','sia-walk-d','sia-swing-b','sia-charge']:
  m&=~sky
  low=np.indices(m.shape)[0]>=max(0,m.shape[0]-15)
  m&=~(pale&low)
 for _ in range(4):
  edge=m&~ndimage.binary_erosion(m)
  remove=edge&sky
  if n.startswith(('guard','mace')):
   # Remove only pale terrain along exposed feet/corpse edges.
   low=np.indices(m.shape)[0]>=max(0,m.shape[0]-18)
   remove|=edge&pale&(low|('down' in n or 'fallen' in n))
  # White near-neutral unconnected edge highlights retained unless farther
  # than two pixels from a genuine dark outline; this rejects halo islands.
  dark=(q[:,:,:3].max(axis=-1)<80)&m
  remove|=edge&nearwhite&~ndimage.binary_dilation(dark,iterations=2)
  m&=~remove
 lab,num=ndimage.label(m);cnt=np.bincount(lab.flatten());cnt[0]=0;m&=cnt[lab]>=2
 q[:,:,3]=m*255;Image.fromarray(q).save(A/f'{n}.png')
 stats.append((n,before,int(m.sum())))
print('source alpha pixel counts',stats)
out=Image.new('RGB',(960,210*5),'#355b79');d=ImageDraw.Draw(out)
for i,n in enumerate(names):
 q=Image.open(A/f'{n}.png');q=q.resize((q.width*3,q.height*3),0);x=i%5*192;y=i//5*210;d.text((x+4,y),n,fill='white');out.paste(q,(x+4,y+18),q)
out.save(A/'animation-edge-preview.png')
