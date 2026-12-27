from pathlib import Path
from PIL import Image
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'cliffhigh-frames';A=P/'assets';a=np.load(R/'frames.npy',mmap_mode='r')
def frame(t):return a[round((t-310)*30)]
# Source glyphs use dark outlines and cream/white interiors, distinct from sky.
for name,t in [('19',315.7),('20',327.33)]:
 q=frame(t)[27:46,121:143];v=q.astype(int)
 white=(q.min(-1)>140)&(v[:,:,0]>=v[:,:,2]-8)
 dark=q.max(-1)<132
 # Keep white interiors and immediately adjoining outlines; reject rock/sky.
 m=white|((dark)&ndimage.binary_dilation(white,iterations=2))
 m=ndimage.binary_fill_holes(m)
 lab,k=ndimage.label(m);cnt=np.bincount(lab.flatten());cnt[0]=0;m &= cnt[lab]>=9
 # Restrict to actual two glyph contours, removing nearby white speckles.
 m[:,17:]=False if name=="19" else m[:,17:]
 if name=="20":m[:4,:]=False
 Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/f'hud-{name}.png')
# Same exact skull icon as previous confirmed source overlay. The source
# number 3 is visible below and clear of recording avatar at t314.
im=np.array(Image.open(A/'ui-skull-two.png').convert('RGBA'));im[26:48,221:240]=0
q=frame(314)[28:48,221:239];v=q.astype(int);white=(q.min(-1)>145)&(v[:,:,0]>=v[:,:,2]-8);dark=q.max(-1)<125
m=ndimage.binary_fill_holes(white|(dark&ndimage.binary_dilation(white,iterations=2)))
im[28:48,221:239,:3]=q;m[:1,:]=False;m[:,0:3]=False;m[:3,3:7]=False;im[28:48,221:239,3]=m*255
Image.fromarray(im).save(A/'ui-skull-three.png')
