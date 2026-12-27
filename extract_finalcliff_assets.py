"""Actual source guard poses, suspended obstacle shapes and HUD glyphs."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'finalcliff-frames';A=P/'assets'
a=np.load(R/'frames.npy',mmap_mode='r');b=np.load(P/'cliffhigh-frames/frames.npy',mmap_mode='r')
def frame(t):return a[round((t-335)*30)] if t>=335 else b[round((t-310)*30)]
def pose(name,t,box,points):
 q=Image.fromarray(frame(t)).convert('RGBA');m=Image.new('L',q.size);ImageDraw.Draw(m).polygon(points,fill=255);q.putalpha(m);q=np.array(q.crop(box));r,g,bl=np.moveaxis(q[:,:,:3].astype(int),-1,0);mask=q[:,:,3]>0
 mask &= ~((r>=48)&(g-r>=10)&(bl-g>=3)&(bl-g<=47)&(bl-r>=20)&(g-r<=65)&(bl>98))
 # Remove background rock/sky around boots and fallen weapon.
 yy=np.arange(q.shape[0])[:,None]
 mask &= ~((bl-r>14)&(bl>120))
 mask &= ~((yy>=q.shape[0]-10)&(r>135)&(g>120)&(bl<145)&(r-g<60))
 lab,k=ndimage.label(mask,np.ones((3,3)));cnt=np.bincount(lab.flatten());cnt[0]=0;mask &= cnt[lab]>=2;q[:,:,3]=mask*255
 Image.fromarray(q).save(A/f'{name}.png')
# Source right-facing wall guard poses face left (toward the player).
pose('wallguard-idle',331,(178,43,207,96),[(185,45),(193,44),(199,46),(198,49),(201,54),(202,62),(204,70),(202,75),(203,86),(205,92),(202,94),(194,94),(191,91),(189,92),(185,92),(185,88),(188,83),(187,78),(184,73),(182,69),(178,67),(178,63),(181,60),(182,56),(183,50)])
pose('wallguard-wind',328.5,(157,48,190,97),[(169,49),(177,48),(185,51),(188,55),(188,61),(185,64),(182,70),(181,76),(181,83),(179,87),(180,93),(177,96),(173,96),(169,94),(165,96),(161,94),(163,89),(166,86),(166,80),(165,74),(166,69),(163,68),(159,70),(157,67),(160,62),(161,56),(165,52)])
pose('wallguard-extend',333,(178,69,211,115),[(194,69),(201,70),(205,74),(205,80),(208,84),(207,90),(209,100),(210,109),(207,113),(201,113),(199,111),(195,113),(190,111),(195,106),(197,100),(196,94),(192,90),(189,89),(188,87),(184,87),(183,84),(179,85),(178,82),(179,80),(184,79),(187,82),(190,83),(193,80),(193,75)])
pose('wallguard-fallen',333.33,(158,76,213,108),[(161,90),(164,91),(166,95),(173,94),(177,89),(180,86),(178,82),(180,80),(184,83),(189,86),(196,88),(202,84),(203,77),(210,76),(212,81),(211,88),(206,93),(202,96),(197,99),(191,98),(185,96),(183,101),(179,101),(176,103),(168,103),(163,106),(158,104),(159,98)])
# Source sack cycles: source camera is stationary 340–342.83; clip the
# second fixed suspension x169 and its original cord/body, not the sky.
# Four actual captured lengths and silhouettes, including high brown pose.
for k,t in enumerate([342.67,342.5,340.67,340.0,341.67,341.17]):
 q=frame(t)[73:133,155:185].copy();r,g,bl=np.moveaxis(q.astype(int),-1,0)
 mask=((r>bl+2)|(g>bl+4)|(q.max(-1)<95)) 
 # Connected suspension body is the only object in this crop.
 lab,n=ndimage.label(mask,np.ones((3,3)));ct=np.bincount(lab.ravel());ct[0]=0;mask=ct[lab]>=3
 # Source sky chroma may be pale; preserve only components touching the cord or sack.
 mask=ndimage.binary_fill_holes(mask)
 Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/f'sack-{k}.png')
# Gem21 source HUD from 339; preserve dark outline and cream glyph.
q=frame(339)[27:46,121:143];v=q.astype(int);white=(q.min(-1)>140)&(v[:,:,0]>=v[:,:,2]-8);dark=q.max(-1)<132
mask=ndimage.binary_fill_holes(white|(dark&ndimage.binary_dilation(white,iterations=2)));lab,n=ndimage.label(mask);cnt=np.bincount(lab.ravel());cnt[0]=0;mask&=cnt[lab]>=8
mask[:,18:]=False
Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/'hud-21.png')
# Source fourth skull number visible at 347.0; original icon already clean.
im=np.array(Image.open(A/'ui-skull-three.png').convert('RGBA'));im[25:49,218:240]=0
q=frame(347)[25:49,218:240];v=q.astype(int);white=(q.min(-1)>145)&(v[:,:,0]>=v[:,:,2]-8);dark=q.max(-1)<132
mask=ndimage.binary_fill_holes(white|(dark&ndimage.binary_dilation(white,iterations=1)))
mask[:]=False
# Manually traced source glyph 4, including every dark outline and cream interior.
for yy,(l,r) in enumerate([(10,12),(8,12),(7,12),(7,12),(6,12),(6,12),(5,12),(5,12),(5,12),(5,11),(6,11),(7,10),(6,10),(6,10),(7,9)],29):mask[yy-25,l:r+1]=True
im[25:49,218:240,:3]=q;im[25:49,218:240,3]=mask*255
Image.fromarray(im).save(A/'ui-skull-four.png')
# The separate bright white particle visible near the lower floor at 330.
# Trajectory/ownership remains inferred; only its actual observed graphic is used.
q=frame(330)[120:130,146:156];m=(q.min(-1)>170)&(q.max(-1)-q.min(-1)<70)
if m.sum()<2:
 q=frame(330)[116:132,140:162];m=(q.min(-1)>190)&(q.max(-1)-q.min(-1)<60)
Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/'wallshot.png')
# Preview source sprites on a clean backdrop.
out=Image.new('RGB',(960,440),'#547a92');d=ImageDraw.Draw(out)
names=['wallguard-idle','wallguard-wind','wallguard-extend','wallguard-fallen']+[f'sack-{i}' for i in range(6)]+['hud-21','ui-skull-four']
for i,n in enumerate(names):
 q=Image.open(A/f'{n}.png');q=q.crop(q.getbbox());x=i%6*160;y=i//6*220;d.text((x+4,y+2),n,fill='white');q=q.resize((q.width*3,q.height*3),0);out.paste(q,(x+4,y+20),q)
out.save(R/'asset-preview.png')
