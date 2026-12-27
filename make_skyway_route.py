"""Source-only floating island chain, owl shelf, tall ladder and upper bridge."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;A=P/'assets'
Y=-1160;H=1320;W=2320
old=np.asarray(Image.open(P.parent/'native-gba-v10/assets/bridge-terrain.png').convert('RGBA'));out=np.zeros((H,W,4),np.uint8);out[-960-Y:-960-Y+old.shape[0],:old.shape[1]]=old
def load(name):
 R=P/name;m=np.asarray(Image.open(R/'mosaic.png').convert('RGBA'));o=json.load(open(R/'origin.json'));return R,m,o['x'],o['y']
R,m,X0,Y0=load('skyway-frames')
def poly(points):
 im=Image.new('L',(m.shape[1],m.shape[0]));ImageDraw.Draw(im).polygon([(x-X0,y-Y0) for x,y in points],fill=255);return np.asarray(im)>0
def warm_mask():
 r,g,b=np.moveaxis(m[:,:,:3].astype(int),-1,0);return (r>b+2)|(g>b+3)|(m[:,:,:3].max(axis=-1)<95)
warm=warm_mask()
# Actual rounded island grass cap and tapering moss-rock silhouette. Avoid
# the medoid of the shooter standing on it; clear cap patched below.
grass=poly([(1889,-860),(1895,-865),(1905,-869),(1918,-872),(1930,-871),(1942,-868),(1954,-864),(1958,-857),(1957,-846),(1950,-833),(1946,-821),(1942,-809),(1935,-803),(1924,-797),(1917,-799),(1910,-809),(1904,-823),(1897,-837),(1892,-847)])
small1=poly([(1810,-861),(1817,-867),(1828,-869),(1841,-868),(1851,-866),(1854,-862),(1848,-855),(1844,-849),(1836,-845),(1826,-847),(1818,-851),(1812,-855)])
small2=poly([(1730,-847),(1739,-851),(1753,-853),(1768,-852),(1781,-849),(1784,-846),(1777,-838),(1767,-832),(1753,-830),(1739,-835),(1730,-840)])
cap=poly([(1984,-830),(1991,-832),(2003,-833),(2017,-830),(2029,-830),(2033,-825),(2026,-820),(2018,-815),(2005,-814),(1991,-820),(1985,-823)])
bridge=poly([(2018,-832),(2119,-832),(2121,-828),(2116,-823),(2106,-821),(2098,-825),(2085,-820),(2076,-825),(2065,-820),(2053,-825),(2043,-820),(2033,-826),(2018,-824)])
# Pink companion shelf: actual rising stairs, rock holes, irregular lip.
owl=poly([(1537,-837),(1545,-842),(1562,-843),(1575,-846),(1587,-851),(1601,-858),(1615,-868),(1630,-868),(1644,-869),(1658,-869),(1675,-868),(1680,-865),(1678,-855),(1673,-846),(1675,-833),(1677,-821),(1675,-812),(1680,-805),(1680,-795),(1669,-791),(1549,-793),(1544,-801),(1547,-818),(1540,-829)])
# Ladder to the source high bridge and genuine cliff/roots on right.
ladder=poly([(1615,-951),(1639,-951),(1640,-866),(1615,-866)])
high=poly([(1540,-959),(1550,-963),(1570,-963),(1595,-962),(1615,-961),(1635,-958),(1653,-960),(1674,-961),(1687,-960),(1689,-952),(1680,-942),(1668,-937),(1655,-935),(1640,-940),(1627,-941),(1616,-944),(1605,-941),(1590,-938),(1577,-941),(1564,-943),(1547,-947),(1540,-952)])
cliff=poly([(1674,-1101),(1702,-1101),(1720,-1084),(1735,-1068),(1744,-1050),(1748,-1030),(1744,-1009),(1728,-1000),(1716,-1001),(1707,-1010),(1701,-1005),(1698,-989),(1698,-975),(1690,-957),(1682,-948),(1673,-948),(1668,-960),(1671,-975),(1670,-990),(1673,-1006),(1675,-1026),(1674,-1042),(1676,-1063)])
# Source right cliff remains continuous above the old v0.10 camera crop.
# Use the newly exposed dark stone from frames after climbing, keeping
# the real irregular left rock edge instead of the prior clipped top.
rightcliff=poly([(2193,-944),(2205,-945),(2218,-939),(2231,-931),(2240,-924),(2247,-908),(2251,-890),(2245,-874),(2244,-860),(2236,-845),(2205,-845),(2191,-851),(2192,-872),(2190,-888),(2192,-908),(2194,-926)])
fg=(grass|small1|small2|cap|bridge|owl|ladder|high|cliff|rightcliff)&warm
fg|=(owl|cliff)&(m[:,:,3]>0)&(m[:,:,:3].max(axis=-1)<125)
fg=ndimage.binary_closing(fg,iterations=1)
# Replace only provisional source bridge tip; keep old source art, tree
# remains its own independently animated OBJ, not baked in terrain.
out[-850-Y:-805-Y,1972:2120,3]=0
dst=out[Y0-Y:Y0-Y+m.shape[0],X0:X0+m.shape[1]]
mask=fg&(m[:,:,3]>0);dst[mask,:3]=m[mask,:3];dst[mask,3]=255
# At right rock's top, recorder conceals a few rows. Continue only the
# confirmed connected dark interior using nearby actual source rock.
for wx in range(2203,2239):
 for wy in range(-952,-918):
  if out[wy-Y,wx,3]==0:
   d=out[-907-Y,wx]
   if d[3]:out[wy-Y,wx]=d
frames=np.load(R/'frames.npy',mmap_mode='r');cam=json.load(open(R/'camera.json'))
def patch(t,points,start=264):
 i=round((t-start)*30);q=frames[i];cx=cam[i]['x'];cy=cam[i]['y'];im=Image.new('L',(240,160));ImageDraw.Draw(im).polygon(points,fill=255);mm=np.asarray(im)>0
 rr=out[cy-Y:cy-Y+160,cx:cx+240]
 if rr.shape[:2]!=(160,240):return
 rr[mm,:3]=q[mm,:3];rr[mm,3]=255
# At 282 source island is genuinely empty following the enemy encounter.
# Draw only the grass/rock pixels, never the character overhead.
# Remove previous actor ghost above the source rock cap.
out[-885-Y:-867-Y,1890:1960,3]=0
patch(280.5,[(47,141),(53,135),(65,131),(80,129),(94,130),(106,133),(110,139),(110,143),(101,147),(86,147),(69,146),(55,145),(48,144)])
patch(282.0,[(119,117),(125,112),(136,109),(147,108),(158,109),(172,111),(183,115),(186,121),(180,128),(155,130),(132,127),(120,124)])
# Source owl shelf clear after the flying companion leaves at 291.
# At 285 Sia is airborne, exposing the clean right standing surface.
patch(285.0,[(111,118),(122,116),(137,116),(153,115),(167,115),(176,117),(173,125),(169,131),(156,133),(142,131),(127,130),(116,131),(109,129)])
# At 292 the left stairs and resting-companion spot are unoccupied.
patch(292.0,[(64,120),(77,116),(98,115),(112,110),(128,103),(138,99),(149,99),(148,109),(133,111),(121,116),(105,123),(87,130),(73,133),(64,131)])
# Remove actual gem from the static ladder layer. Copy the same source
# ladder rung texture twelve native pixels higher, keep sky transparent.
for wx in range(1629,1647):
 for wy in range(-929,-907):
  if wx>=1640:out[wy-Y,wx,3]=0
  else:out[wy-Y,wx]=out[wy-12-Y,wx]
# Clear residual Sia boots on original platform using adjacent actual cap,
# leaving source natural rock boundary intact.
for wx in range(1641,1663):
 for wy in range(-867,-856):
  if out[wy-Y,wx,3] and out[wy-Y,wx,:3].max()<110:out[wy-Y,wx]=out[wy-Y,1670]

# New high bridge from independently registered source 301–310.
R,m,X0,Y0=load('high-frames');warm=warm_mask()
hbridge=poly([(1334,-961),(1541,-961),(1543,-956),(1535,-951),(1525,-952),(1516,-949),(1510,-954),(1500,-951),(1490,-955),(1480,-949),(1471,-953),(1460,-949),(1450,-954),(1438,-949),(1429,-954),(1418,-949),(1408,-954),(1397,-949),(1384,-953),(1372,-949),(1360,-954),(1347,-949),(1334,-955)])
isle=poly([(1402,-958),(1410,-965),(1427,-964),(1442,-963),(1450,-960),(1450,-951),(1446,-945),(1432,-942),(1418,-943),(1404,-947),(1400,-953)])
hleft=poly([(1209,-961),(1230,-963),(1260,-963),(1280,-963),(1300,-962),(1320,-963),(1334,-961),(1337,-957),(1333,-949),(1323,-943),(1306,-938),(1288,-938),(1275,-939),(1260,-938),(1244,-940),(1227,-940),(1209,-944)])
hright=poly([(1538,-959),(1551,-962),(1574,-962),(1598,-962),(1615,-961),(1637,-961),(1656,-960),(1674,-959),(1687,-959),(1683,-949),(1674,-942),(1657,-937),(1643,-940),(1627,-940),(1614,-945),(1602,-941),(1585,-940),(1568,-944),(1552,-947),(1540,-951)])
nextladder=poly([(1280,-1070),(1302,-1070),(1303,-961),(1280,-961)])
nextledge=poly([(1258,-1079),(1272,-1081),(1290,-1081),(1308,-1077),(1326,-1073),(1339,-1068),(1350,-1067),(1355,-1061),(1348,-1054),(1333,-1050),(1318,-1055),(1302,-1057),(1288,-1059),(1274,-1061),(1258,-1063)])
nextcliff=poly([(1209,-1063),(1258,-1063),(1270,-1061),(1272,-1051),(1266,-1046),(1254,-1043),(1237,-1041),(1209,-1040)])
hcliff=poly([(1675,-1117),(1718,-1117),(1719,-1010),(1711,-996),(1705,-980),(1696,-964),(1686,-949),(1676,-950),(1673,-967),(1675,-983),(1677,-1002)])
vine=poly([(1654,-1030),(1667,-1030),(1676,-1024),(1676,-1014),(1670,-1006),(1660,-1008),(1654,-1018)])
leaf=poly([(1668,-984),(1679,-984),(1683,-977),(1673,-972),(1668,-977)])
fg=(hbridge|isle|hleft|hright|nextladder|nextledge|nextcliff|hcliff|vine|leaf)&warm
fg=ndimage.binary_closing(fg,iterations=1)
# Same world registration, overwrite only previous high shelf/bridge in
# observed source range. Keep dynamic owl/guards out of static art.
out[-1085-Y:-953-Y,1209:1690,3]=0
dst=out[Y0-Y:Y0-Y+m.shape[0],X0:X0+m.shape[1]];mask=fg&(m[:,:,3]>0);dst[mask,:3]=m[mask,:3];dst[mask,3]=255
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'source-parallax-panorama.png').convert('RGBA').crop((0,0,240,160))
preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(1800,-930),(1630,-930),(1470,-980),(1209,-1070)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'skyway-route-preview.png')
