from PIL import Image,ImageDraw
import numpy as np
from scipy import ndimage
from pathlib import Path
P=Path(__file__).parent;A=P/'assets';a=np.load(P/'energy-frames/frames.npy')
def pose(n,t,box,poly):
 f=Image.fromarray(a[round(t*30)-4530]).convert('RGBA');m=Image.new('L',f.size);ImageDraw.Draw(m).polygon(poly,fill=255);f.putalpha(m);q=np.array(f.crop(box));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);mask=q[:,:,3]>0
 sky=(r>=48)&(g-r>=10)&(b-g>=3)&(b-g<=47)&(b-r>=20)&(g-r<=65)&(b>98)
 mask&=~sky
 if n=='sia-walk-d':
  pale=(r>150)&(g>128)&(r>=g-8)&(g>b+12)&(b<190)
  mask&=~(pale&(np.indices(mask.shape)[0]>=mask.shape[0]-13))
 lab,k=ndimage.label(mask);cnt=np.bincount(lab.flatten());cnt[0]=0;mask&=cnt[lab]>=2;q[:,:,3]=mask*255;Image.fromarray(q).save(A/f'{n}.png')
pose('sia-walk-d',162.8,(54,61,99,107),[(67,65),(75,63),(82,66),(86,68),(90,72),(94,69),(95,68),(97,69),(94,79),(92,85),(91,89),(90,94),(88,99),(91,102),(90,105),(84,105),(80,100),(77,96),(72,92),(68,95),(62,93),(58,96),(56,93),(57,88),(61,85),(66,83),(63,79),(64,74),(66,70)])
pose('sia-jump-b',160.2,(44,57,94,105),[(70,62),(77,60),(84,61),(88,65),(89,73),(91,77),(90,82),(86,84),(82,84),(80,88),(83,92),(82,96),(77,97),(74,93),(71,97),(69,102),(65,103),(63,101),(66,96),(66,90),(63,87),(62,85),(59,86),(46,86),(46,82),(59,80),(61,77),(63,71),(65,67),(68,65)])
