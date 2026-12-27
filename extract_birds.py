"""Small visible cliff birds: source footage poses, alpha extracted only."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
from scipy import ndimage
P=Path(__file__).parent;R=P.parent/'native-gba-v03-prep/ledge-frames';A=P/'assets'
def sky_pose(name,t,box):
 a=np.array(Image.open(R/f'{t}.png').convert('RGB'),dtype=np.int16)
 x0,y0,x1,y1=box;q=a[y0:y1,x0:x1]
 l=np.median(a[y0:y1,x0-3:x0],axis=1);r=np.median(a[y0:y1,x1:x1+3],axis=1)
 f=np.linspace(0,1,q.shape[1]).reshape(1,-1,1);base=l[:,None,:]*(1-f)+r[:,None,:]*f
 m=(np.max(abs(q-base),axis=2)>25)&(q[:,:,2]-q[:,:,0]<16)
 lab,n=ndimage.label(m);cnt=np.bincount(lab.flatten());cnt[0]=0;m=lab==cnt.argmax()
 m=ndimage.binary_fill_holes(m)
 out=np.concatenate([q.astype(np.uint8),(m*255).astype(np.uint8)[:,:,None]],axis=2)
 Image.fromarray(out).save(A/f'{name}.png')
 print(name,box,'pixels',m.sum())
# Source native 126.0: wings out, beige bird on blue sky.
sky_pose('bird-fly-a','126.0',(90,69,115,85))
sky_pose('bird-fly-b','126.2',(116,50,136,68))
# Resting bird on ledge: compare exact source pose against later exposed
# terrain at matching world coordinates. 125.0 camera x272,y-62.
a=np.array(Image.open(R/'125.0.png').convert('RGB'))
bg=np.array(Image.open(A/'bridge-world.png').convert('RGB'))
box=(167,79,187,94);x0,y0,x1,y1=box
q=a[y0:y1,x0:x1];ref=bg[y0-62+118:y1-62+118,x0+272:x1+272]
m=(np.max(np.abs(q.astype(np.int16)-ref.astype(np.int16)),axis=2)>30)&(q[:,:,2].astype(int)-q[:,:,0].astype(int)<16)
lab,n=ndimage.label(m);cnt=np.bincount(lab.flatten());cnt[0]=0;m=lab==cnt.argmax();m=ndimage.binary_fill_holes(m)
out=np.concatenate([q,(m*255).astype(np.uint8)[:,:,None]],axis=2);Image.fromarray(out).save(A/'bird-rest.png')
print('bird-rest',m.sum())
preview=Image.new('RGB',(480,140),'#52677a');d=ImageDraw.Draw(preview)
for j,n in enumerate(['bird-rest','bird-fly-a','bird-fly-b']):
 q=Image.open(A/f'{n}.png');q=q.resize((q.width*4,q.height*4),0);x=j*160+6;d.text((x,5),n,fill='white');preview.paste(q,(x,30),q)
preview.save(A/'bird-extraction-preview.png')
