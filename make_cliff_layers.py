"""Combine earlier independent terrain with later registered footage.
Only opaque visible source-derived pixels are used for later geometry.
Actor/HUD contamination removed by source color/contour selection."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'reference-frames';A=P/'assets'
old=np.asarray(Image.open(P.parent/'native-gba-v03/assets/bridge-terrain.png').convert('RGBA'))
m=np.array(Image.open(R/'mosaic.png').convert('RGBA'))
rows=json.load(open(R/'camera.json')); frames=np.load(R/'frames.npy')
W,H,Y=960,440,-280;out=np.zeros((H,W,4),np.uint8)
out[-118-Y:-118-Y+278,:640]=old
# Replace prior distant shelf and cliff with new source registration.
out[-110-Y:-48-Y,345:485,3]=0;out[:,500:,3]=0
# Later registration anchored to shared first-cliff edge. +15,+16 aligns
# the originally observed second-cliff and upper shelf landmarks.
X0=215+15;Y0=-276+16
def mask_polygon(points):
 im=Image.new('L',(m.shape[1],m.shape[0]));ImageDraw.Draw(im).polygon([(x-X0,y-Y0) for x,y in points],fill=255)
 return np.asarray(im)>0
r,g,b=np.moveaxis(m[:,:,:3].astype(np.int16),-1,0)
warm=((r>b+3)|(g>b+3)|(np.maximum(np.maximum(r,g),b)<80))
# Main floor and tree-trunk boundary.
main=mask_polygon([(520,-3),(528,-15),(539,-19),(547,-25),(561,-31),(572,-20),(586,-16),(610,-13),(635,-9),(666,-1),(880,-1),(893,-10),(908,-10),(909,70),(892,94),(555,94),(540,60),(532,27)])
# Restrict rock peaks at top then keep purple floor as seen.
main &= ((np.indices(main.shape)[0]+Y0>=-7)|warm)
# Upper rock and roots over the crawl corridor. The roots are separate visual
# collision geometry; visible trunk and stone pixels copied from source.
ceiling=mask_polygon([(563,-109),(650,-109),(662,-99),(658,-85),(648,-71),(640,-60),(641,-52),(631,-49),(627,-60),(620,-50),(615,-58),(605,-52),(600,-62),(591,-55),(586,-67),(576,-65),(580,-79),(569,-89)])&warm
# Spectral source mask removes thin background remnants at terrain edges.
ledge=mask_polygon([(379,-83),(390,-87),(406,-84),(426,-80),(447,-76),(469,-76),(471,-68),(461,-59),(442,-56),(427,-62),(400,-64),(384,-70)])&warm
upper=mask_polygon([(338,-181),(370,-183),(415,-182),(462,-183),(499,-181),(502,-169),(485,-165),(461,-164),(442,-158),(425,-163),(404,-165),(388,-160),(366,-156),(351,-165)])&warm
ladder=mask_polygon([(384,-178),(404,-178),(404,-80),(384,-80)])&warm
# Clean ladder from a later actual exposed frame: use source pixels before the
# player climbs, register with the same atlas. Mask dark/green/yellow rung colors.
wall=mask_polygon([(856,-131),(903,-133),(910,-131),(913,-105),(909,-77),(908,-54),(907,-28),(915,-9),(915,52),(900,73),(884,62),(886,18),(875,-5),(877,-43),(867,-69),(868,-88),(852,-113)])&warm
ceiling2=mask_polygon([(697,-133),(856,-133),(870,-123),(876,-112),(854,-111),(837,-122),(796,-128),(751,-124),(710,-115)])&warm
# Remove green HUD 4 from ceiling edge; no fictitious prop.
hud=mask_polygon([(790,-135),(829,-135),(829,-109),(790,-109)])
ceiling2 &= ~hud
fg=(main|ceiling|ledge|upper|ladder|wall|ceiling2)&(m[:,:,3]>0)
# Remove tiny independent medoid ghost specks from non-solid regions.
lab,n=ndimage.label(fg);ct=np.bincount(lab.flatten());ct[0]=0
fg &= ct[lab]>=4
q=m.copy();q[:,:,3]=fg*255
dst=out[Y0-Y:Y0-Y+q.shape[0],X0:X0+q.shape[1]];dst[fg]=q[fg]
# Remove visible HUD-like green pixels in the right ceiling only, already
# excluded from alpha. Missing region remains backdrop rather than black mask.
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'bridge-parallax.png').convert('RGBA')
for i,(cx,cy) in enumerate([(404,-118),(500,-108),(560,-100),(660,-106),(350,-180),(260,-196)]):
 base=bg.crop((cx//4,0,cx//4+240,160))
 base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 base.convert('RGB').resize((480,320),0).save(A/f'cliff-preview-{i}.png')
print(f'new visible pixels {fg.sum()} total {np.count_nonzero(out[:,:,3])}')
