"""Actual source foliage poses, aligned to the same trunk contact point."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'ridge-frames';A=P/'assets'
spec=[(264.8,(135,40,190,113),(171,111)),(265.0,(172,52,226,126),(209,124)),(265.2,(181,68,238,138),(223,136))]
for i,(t,box,anchor) in enumerate(spec):
 q=np.asarray(Image.open(R/f'tree-source-{t}.png').convert('RGB'));x,y,X,Y=box;z=q[y:Y,x:X];r,g,b=np.moveaxis(z.astype(int),-1,0)
 m=((g>b+3)|(r>b+3))&(z.max(axis=-1)<205)
 # only true vegetation, avoid foreground yellow sand at the trunk and
 # source actor/HUD. The crown and trunk use fixed source contact.
 m[-2:,:]=False
 lab,k=ndimage.label(m);cnt=np.bincount(lab.flatten());cnt[0]=0;m&=cnt[lab]>=2
 q=Image.fromarray(np.dstack([z,m.astype(np.uint8)*255]));canvas=Image.new('RGBA',(64,80));canvas.paste(q,(48-(anchor[0]-x),77-(anchor[1]-y)),q)
 arr=np.array(canvas);mask=arr[:,:,3]>0;lab,k=ndimage.label(mask);cnt=np.bincount(lab.flatten());cnt[0]=0;mask&=(cnt[lab]>=4);mask[72:,:40]=False;mask[72:,52:]=False;arr[:,:,3]=mask*255;Image.fromarray(arr).save(A/f'ridge-tree-{i}.png')
out=Image.new('RGB',(768,320),'#52778e')
for i in range(3):
 q=Image.open(A/f'ridge-tree-{i}.png').resize((256,320),0);out.paste(q,(256*i,0),q)
out.save(A/'ridge-tree-animation.png')
