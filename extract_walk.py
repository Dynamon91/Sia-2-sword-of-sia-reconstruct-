from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
R=Path(__file__).parent.parent/'analysis/start'
A=Path(__file__).parent/'assets';A.mkdir(exist_ok=True)
def extract(t,box,threshold,margin=4):
 a=np.asarray(Image.open(R/f'{t}.png').convert('RGB').resize((240,160),Image.Resampling.NEAREST),dtype=np.int16)
 x0,y0,x1,y1=box;im=a[y0:y1,x0:x1]
 l=np.median(a[y0:y1,x0-margin:x0],axis=1);r=np.median(a[y0:y1,x1:x1+margin],axis=1)
 w=im.shape[1];ramp=np.linspace(0,1,w).reshape(1,w,1)
 base=l[:,None,:]*(1-ramp)+r[:,None,:]*ramp
 d=np.max(abs(im-base),axis=2)
 m=d>threshold;labels,n=ndimage.label(m);counts=np.bincount(labels.flatten());counts[0]=0;m=labels==counts.argmax()
 # leave actual gaps between limbs; fill interior only if enclosed and nearly same color.
 m=ndimage.binary_fill_holes(m)
 out=np.zeros((*m.shape,4),np.uint8);out[:,:,:3]=im;out[:,:,3]=m*255
 return Image.fromarray(out)

# Original right-facing walking pose, from the later gameplay recording.
q=extract(261.0,(65,60,95,107),30)
a=np.array(q);a[46,:,3]=0
# No new colors: retain source pixels only.
Image.fromarray(a).save(A/'sia-walk.png')
q=extract(120.6,(95,14,125,37),25);q.save(A/'hud-gem.png')
q=extract(120.6,(129,27,139,45),25);q.save(A/'hud-one.png')
