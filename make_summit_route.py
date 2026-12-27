"""Extend terrain from the original recording; retain prior stage below it."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import json,numpy as np
P=Path(__file__).parent;R=P/'summit-frames';A=P/'assets'
Y=-860;H=1020;W=1840
old=np.asarray(Image.open(P.parent/'native-gba-v08/assets/bridge-terrain.png').convert('RGBA'));out=np.zeros((H,W,4),np.uint8);out[-840-Y:-840-Y+old.shape[0],:old.shape[1]]=old
m=np.asarray(Image.open(R/'mosaic.png').convert('RGBA'));o=json.load(open(R/'origin.json'));X0=o['x'];Y0=o['y']
def poly(points):
 im=Image.new('L',(m.shape[1],m.shape[0]));ImageDraw.Draw(im).polygon([(x-X0,y-Y0) for x,y in points],fill=255);return np.asarray(im)>0
r,g,b=np.moveaxis(m[:,:,:3].astype(int),-1,0);warm=(r>b+2)|(g>b+3)|(m[:,:,:3].max(axis=-1)<95)
# Connected terrain: summit, lower cave cutout, far raised walkway and ceiling
# (the actual recording leaves the top/right rock partly obscured).
plateau=poly([(1290,-688),(1302,-690),(1322,-686),(1350,-686),(1380,-686),(1411,-688),(1436,-689),(1445,-682),(1435,-669),(1425,-662),(1408,-660),(1399,-665),(1389,-664),(1368,-665),(1357,-668),(1343,-673),(1324,-675),(1307,-681),(1290,-684)])
pillar=poly([(1371,-668),(1403,-664),(1407,-651),(1400,-642),(1402,-625),(1399,-603),(1394,-591),(1400,-576),(1401,-511),(1342,-511),(1337,-536),(1335,-559),(1338,-587),(1344,-611),(1350,-628),(1356,-642),(1365,-654)])
floor=poly([(1391,-604),(1408,-605),(1429,-601),(1450,-600),(1470,-601),(1490,-602),(1511,-603),(1540,-603),(1554,-609),(1556,-595),(1565,-576),(1570,-557),(1568,-511),(1396,-511),(1389,-553),(1386,-580)])
ridge=poly([(1553,-686),(1566,-690),(1580,-694),(1600,-690),(1631,-688),(1660,-689),(1698,-689),(1720,-687),(1750,-688),(1774,-688),(1806,-689),(1810,-675),(1810,-625),(1710,-625),(1710,-511),(1554,-511),(1554,-566),(1559,-578),(1553,-590),(1548,-603),(1556,-620),(1562,-634),(1564,-643),(1559,-652),(1551,-665),(1549,-677)])
bridge=poly([(1418,-688),(1557,-688),(1562,-685),(1560,-681),(1547,-677),(1533,-683),(1519,-678),(1511,-683),(1494,-678),(1487,-683),(1472,-678),(1465,-684),(1453,-678),(1447,-684),(1435,-678),(1418,-680)])
ladder=poly([(1406,-672),(1429,-672),(1431,-604),(1405,-604)])
ceiling=poly([(1518,-834),(1659,-834),(1662,-796),(1664,-777),(1655,-760),(1651,-750),(1636,-745),(1619,-748),(1604,-747),(1590,-734),(1580,-722),(1571,-735),(1557,-743),(1546,-735),(1539,-745),(1525,-739),(1505,-741),(1506,-750),(1521,-759),(1534,-752),(1539,-764),(1537,-782),(1526,-799)])
statue=poly([(1730,-687),(1738,-695),(1742,-704),(1735,-708),(1738,-715),(1745,-720),(1742,-725),(1748,-725),(1754,-716),(1756,-707),(1752,-699),(1760,-694),(1770,-691),(1773,-687)])
# Preserve original barrel props as terrain only in the exposed clear frame.
barrels=poly([(1456,-600),(1457,-609),(1461,-616),(1462,-626),(1467,-631),(1475,-630),(1482,-625),(1485,-616),(1485,-609),(1491,-600)])|poly([(1490,-600),(1493,-611),(1493,-622),(1498,-630),(1505,-631),(1514,-628),(1521,-622),(1521,-611),(1524,-601)])
diagonal=poly([(1228,-624),(1235,-637),(1245,-650),(1265,-669),(1287,-689),(1295,-687),(1290,-680),(1268,-661),(1248,-643),(1234,-628),(1228,-615)])
fg=(diagonal|plateau|pillar|floor|ridge|bridge|ladder|ceiling|statue|barrels)&warm
# Keep actual dark terrain interiors and preserve sky cutout between the pillars.
fg|=(pillar|floor|ridge)&(m[:,:,3]>0)&(m[:,:,:3].max(axis=-1)<120)
fg=ndimage.binary_closing(fg,iterations=1)
# Replace prior provisional summit/pillar only above original lower route.
out[:(-515-Y),1290:1540,3]=0
dst=out[Y0-Y:Y0-Y+m.shape[0],X0:X0+m.shape[1]]
mask=fg&(m[:,:,3]>0);dst[mask,:3]=m[mask,:3];dst[mask,3]=255
# Source ceiling extends beyond recorder crop at top; fill only that occluded interior
# with adjacent observed dark-rock color, not sky or arbitrary white.
for wx in range(1541,1661):
 for wy in range(-831,-759):
  if ceiling[wy-Y0,wx-X0] and (out[wy-Y,wx,3]==0 or int(out[wy-Y,wx,2])>int(out[wy-Y,wx,0])+8):
   out[wy-Y,wx]=(*m[-771-Y0,1600-X0,:3],255)
# Gate and lever are separate source props, not a medoid of two states.
# Source medoid contains lever at x1533; clear the precise gate/lever silhouette.
out[-640-Y:-604-Y,1527:1550,3]=0
# Source far terrace is solid dark rock all the way to the bottom of every
# visible frame. Extend only the occluded interior by a few pixels, using
# actual dark texels from the last recorded rows, to avoid a hard sky cut.
for wx in range(1711,1809):
 for wy in range(-650,-590):
  if out[wy-Y,wx,3]==0:
   out[wy-Y,wx]=(*m[-635-Y0,wx-X0,:3],255)
# Keep source actual ground at contact line, remove sky/character ghosts from
# the newly visible walkway, and source ladder natural edges.
# Explicitly avoid recorder avatar, top black strips and detached HUD.
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'bridge-parallax.png').convert('RGBA').crop((0,0,240,160))
preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(1260,-786),(1310,-712),(1400,-710),(1540,-790)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'summit-route-preview.png')
