"""Replace banded sky and a cut wall top with actual unoccupied source
scenery. The visible real clouds remain; only recorder/actors/terrain and
unobserved fill areas are repaired. No white rectangular artifact."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'energy-frames';A=P/'assets'
a=np.load(R/'frames.npy')
def f(t):return a[round(t*30)-4530].copy()
# Continuous real cloud/scenery source at 160.2, free of HUD. The character
# and bridge briefly cover part of the picture; patch only those regions
# using other actually exposed sky and cloud pixels from adjacent frames.
q=f(160.2);d=f(160.0);alt=f(160.4)
# Recorder line/portrait and foreground diagonal rope upper-right:
q[13:58]=d[13:58] # genuine clear-cloud source; removes the top-left rock and upper rope
q[13:32,206:]=d[32:51,206:] # source clean sky below recorder
# Player occupies center-left. Source sky at the same rows immediately
# to its right is clean and has very similar observed color/dither.
q[58:106,43:94]=q[58:106,96:147]
# Guard overlaps right cloud strip; choose source cloud immediately left
# of the guard at the same height, without the wooden bridge.
q[108:146,198:]=q[108:146,148:190]
# Preserve real source clouds, remove platform remnants at the last rows
# by using the exposed lower source cloud from the open center.
q[146:160,:57]=q[146:160,57:114]
q[146:160,122:]=np.concatenate([q[146:160,55:114],q[146:160,55:114]],axis=1)[:,:118]
# Top banner completely concealed original 13 rows; continue only same-source
# exposed sky across the hidden strip. Do not retain recording mask.
q[:17]=q[17] # no dark recorder-edge pixels from row13
# Smooth only the joins in repaired portions, never existing source pixels.
m=np.zeros((160,240),bool);m[:17]=1;m[13:59,193:]=1;m[58:106,43:94]=1;m[108:146,198:]=1;m[146:160,:57]=1;m[146:160,122:]=1
blur=ndimage.gaussian_filter(q.astype(float),sigma=(2.0,4.0,0)).astype(np.uint8);q[m]=blur[m]
Image.fromarray(np.concatenate([q,np.repeat(q[:,-1:],240,axis=1)],axis=1)).save(A/'bridge-parallax.png')
# Later observed source at 165.0 reveals more of the right-hand cliff top.
# Extend its genuine rock pixels into the previously clipped camera space.
out=np.array(Image.open(A/'bridge-terrain.png').convert('RGBA'));Y=-400
src=f(165.0);im=Image.new('L',(240,160));ImageDraw.Draw(im).polygon([(142,13),(239,13),(239,159),(156,159),(157,150),(155,134),(154,120),(152,108),(153,94),(151,83),(150,73),(146,63),(143,52),(145,42),(143,35)],fill=255)
mask=np.asarray(im)>0;mask[:13]=False;mask[13:32,206:]=False
r,g,b=np.moveaxis(src.astype(int),-1,0);mask&=((r>b+2)|(g>b+3)|(src.max(axis=-1)<100))
cx,cy=1268,-409;sy=max(0,Y-cy);ey=min(160,-240-cy);ex=min(240,out.shape[1]-cx)
mm=mask[sy:ey,:ex];dst=out[cy-Y+sy:cy-Y+ey,cx:cx+ex];dst[mm,:3]=src[sy:ey,:ex][mm];dst[mm,3]=255
Image.fromarray(out).save(A/'bridge-terrain.png')
