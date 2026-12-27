"""Reconstruct the last source plateau, drop, sign and destination island.
Use only registered supplied frames. Animated tree and enemies are separate."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'finish-frames';Q=P/'finalcliff-frames';A=P/'assets'
Y=-1460;H=1620;W=2640
old=np.asarray(Image.open(A/'bridge-terrain-v13.png').convert('RGBA'));out=np.zeros((H,W,4),np.uint8);out[:old.shape[0],:old.shape[1]]=old
def load(r,dx=0,dy=0):
 m=np.asarray(Image.open(r/'mosaic.png').convert('RGBA'));o=json.load(open(r/'origin.json'));return m,o['x']+dx,o['y']+dy
m,X0,Y0=load(Q,30,-40)
def poly(points,w=None,h=None,x=None,y=None):
 w=m.shape[1] if w is None else w;h=m.shape[0] if h is None else h;x=X0 if x is None else x;y=Y0 if y is None else y
 im=Image.new('L',(w,h));ImageDraw.Draw(im).polygon([(a-x,b-y) for a,b in points],fill=255);return np.asarray(im)>0
def warm_mask(q):
 r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);return (r>b+2)|(g>b+3)|(r>g+8)|(q[:,:,:3].max(-1)<95)
def merge(points):
 keep=poly(points)&warm_mask(m)&(m[:,:,3]>0);dst=out[Y0-Y:Y0-Y+m.shape[0],X0:X0+m.shape[1]];dst[keep,:3]=m[keep,:3];dst[keep,3]=255
# Late source boar terrace: preserve actual slope already delivered, extend
# contiguous yellow/purple floor through both source tan boar positions.
merge([(1448,-1313),(1490,-1318),(1518,-1315),(1540,-1316),(1560,-1315),(1600,-1317),(1640,-1318),(1664,-1316),(1690,-1319),(1736,-1318),(1780,-1319),(1820,-1321),(1850,-1320),(1850,-1250),(1790,-1250),(1760,-1250),(1720,-1252),(1680,-1252),(1650,-1252),(1621,-1255),(1590,-1255),(1570,-1254),(1548,-1251),(1524,-1259),(1504,-1260),(1492,-1269),(1472,-1281),(1450,-1291)])
m,X0,Y0=load(R)
# upper path and actual right cliff face with intermediate ledge.
merge([(1592,-1318),(1640,-1319),(1680,-1319),(1720,-1318),(1760,-1318),(1800,-1320),(1825,-1327),(1841,-1327),(1850,-1320),(1851,-1307),(1848,-1292),(1846,-1280),(1847,-1269),(1855,-1270),(1873,-1270),(1883,-1266),(1882,-1260),(1870,-1254),(1856,-1256),(1848,-1259),(1847,-1243),(1845,-1239),(1853,-1229),(1853,-1208),(1802,-1208),(1780,-1252),(1740,-1253),(1700,-1253),(1660,-1255),(1620,-1260),(1592,-1261)])
# lower corridor, purple floor and exit sign's long platform. Preserve
# naturally jagged rock at the final edge.
merge([(1846,-1235),(1865,-1233),(1884,-1232),(1904,-1238),(1940,-1239),(1980,-1238),(2020,-1238),(2060,-1238),(2090,-1235),(2120,-1235),(2160,-1236),(2196,-1234),(2215,-1240),(2245,-1240),(2280,-1240),(2305,-1238),(2320,-1236),(2325,-1230),(2318,-1225),(2310,-1219),(2300,-1208),(2289,-1197),(2272,-1184),(2240,-1174),(2230,-1168),(1847,-1168),(1844,-1215)])
# Mossy rock formation and source skull sign, both stationary scenery.
merge([(1912,-1250),(1919,-1259),(1927,-1255),(1932,-1244),(1944,-1241),(1947,-1235),(1908,-1235)])
merge([(2268,-1236),(2275,-1247),(2282,-1252),(2281,-1261),(2289,-1264),(2301,-1261),(2310,-1257),(2311,-1251),(2301,-1245),(2293,-1245),(2291,-1236)])
# overhead source rock face above third (purple) boar.
merge([(2082,-1410),(2092,-1412),(2089,-1376),(2093,-1350),(2090,-1329),(2093,-1322),(2110,-1323),(2134,-1323),(2160,-1322),(2193,-1323),(2196,-1314),(2185,-1304),(2173,-1299),(2155,-1294),(2144,-1288),(2133,-1285),(2119,-1288),(2104,-1291),(2090,-1297),(2082,-1310)])
# The actual source floating destination island, not a generic platform.
merge([(2384,-1278),(2395,-1280),(2410,-1279),(2430,-1279),(2450,-1278),(2471,-1276),(2485,-1271),(2486,-1266),(2478,-1260),(2470,-1255),(2457,-1255),(2447,-1250),(2436,-1252),(2421,-1255),(2409,-1256),(2398,-1254),(2389,-1259),(2384,-1266)])
a=np.load(R/'frames.npy',mmap_mode='r');cam=json.load(open(R/'camera.json'))
b=np.load(Q/'frames.npy',mmap_mode='r');c=json.load(open(Q/'camera.json'))
def patch(t,points,sky=True,clip=None):
 if t>=355:i=round((t-355)*30);q=a[i];cx=cam[i]['x'];cy=cam[i]['y']
 else:i=round((t-335)*30);q=b[i];cx=c[i]['x']+30;cy=c[i]['y']-40
 mm=poly(points,240,160,0,0)
 if sky:mm&=warm_mask(q)
 mm[:13]=False;mm[13:32,206:]=False
 if clip:
  l,rr=clip;xx=np.arange(240)+cx;mm&=(xx[None,:]>=l)&(xx[None,:]<rr)
 rr=out[cy-Y:cy-Y+160,cx:cx+240]
 if rr.shape[:2]!=(160,240):raise ValueError((t,cx,cy,rr.shape))
 rr[mm,:3]=q[mm,:3];rr[mm,3]=255
# Real broad cap exposed after the tan boars: 354.5 and 355.0. 
# Source purple and yellow floor used unmodified (except player occlusion).
patch(355,[(0,97),(62,97),(62,111),(54,129),(34,145),(0,146)],sky=False,clip=(1592,1652))
patch(355.5,[(0,96),(55,96),(55,112),(45,133),(32,150),(0,150)],sky=False,clip=(1652,1707))
patch(356,[(0,96),(51,96),(51,114),(44,136),(32,152),(0,152)],sky=False,clip=(1712,1762))
# Tree is separately animated. Clear source trunk/canopy and remove
# boot/AI-like residue above the solid cap; patch natural cap underneath.
out[-1371-Y:-1322-Y,1748:1790,3]=0
# source plateau cap under tree from clean neighboring source cap pixels.
for yy in range(-1320,-1302):
 for xx in range(1750,1790):
  if out[yy-Y,xx,3]:
   q=out[yy-Y,1740+(xx-1750)%8]
   if q[3]:out[yy-Y,xx]=q
# preserve intermediate ledge from t356.5/t357 when no actor on ledge.
patch(356.5,[(64,147),(83,147),(101,149),(104,155),(99,159),(63,159)])
patch(357,[(58,124),(79,124),(92,128),(97,132),(91,137),(75,138),(59,134)],sky=True)
# Source moss-covered rock formation on the final lower platform.
patch(358.5,[(40,126),(45,113),(55,113),(56,122),(62,126),(71,131),(73,136),(38,136)],sky=True)
# Remove any medoid gem/tree/actors above lower floor except the genuine
# stationary moss rock and sign. Source static plateau itself remains.
out[-1279-Y:-1239-Y,1945:2079,3]=0
out[-1279-Y:-1241-Y,2200:2266,3]=0
# Clean uninterrupted source corridor after boar has moved off camera.
patch(361.5,[(0,97),(102,97),(102,114),(91,147),(80,159),(0,159)],sky=False,clip=(2074,2175))
patch(362.0,[(18,97),(120,97),(125,113),(106,139),(96,159),(18,159)],sky=False,clip=(2152,2248))
# Gate-side sign and real grassy cap are exposed in 363.5.
patch(363.5,[(12,84),(30,83),(34,90),(27,96),(25,104),(21,108),(18,107),(20,97),(13,95),(12,90)],sky=True)
# End island, source 363.0 clean right side and 365.5 clean left side.
patch(363,[(180,80),(229,79),(239,81),(239,95),(226,100),(210,101),(195,96),(180,92)],sky=True)
patch(365.5,[(115,91),(135,92),(139,95),(137,101),(128,107),(117,105),(110,101),(110,97)],sky=True)
# Remove baked player/guard silhouette, then recover the exposed cap.
out[-1305-Y:-1280-Y,2383:2488,3]=0
for yy in range(-1280,-1266):
 for xx in range(2394,2437):
  if out[yy-Y,xx,3] and out[yy-Y,xx,:3].max()<115:
   q=out[yy-Y,2440+(xx-2394)%9]
   if q[3]:out[yy-Y,xx]=q
# Fill source solid dark rock under lower plateau where permanently
# obscured by crop, not an extra exposed platform. Actual bottom continuation
# seen on source camera. Remove recording residue and stray sky components.
rock=a[180][128:152,8:36]
for yy in range(-1215,-1164):
 for xx in range(1850,2254):
  if not out[yy-Y,xx,3]:out[yy-Y,xx,:3]=rock[(yy+1215)%len(rock),(xx-1850)%rock.shape[1]];out[yy-Y,xx,3]=255
# v13 visible small disconnected ceiling shard already removed; no change
# to earlier art outside the newly observed route.
# Correct the destination island using genuinely unobstructed source
# regions from the two camera views. Clear all baked Sia/guard pixels.
out[-1305-Y:-1240-Y,2382:2491,3]=0
patch(365.5,[(114,100),(124,98),(134,98),(136,100),(136,113),(137,120),(132,127),(120,125),(115,119),(114,110)],sky=True)
patch(363.5,[(153,64),(170,63),(188,63),(205,64),(220,68),(229,70),(229,79),(224,85),(218,88),(208,87),(202,90),(187,93),(179,90),(168,89),(160,86),(154,83)],sky=True)
# Join a few source pixels between overlapping clean crops.
for yy in range(-1279,-1256):
 for xx in range(2407,2413):
  if not out[yy-Y,xx,3]:
   q=out[yy-Y,2414]
   if q[3]:out[yy-Y,xx]=q
# Actual skull sign and its entire pole from t362: source background
# chroma stays transparent around the real graphic.
out[-1267-Y:-1233-Y,2288:2318,3]=0
patch(362,[(156,65),(162,65),(169,66),(176,67),(180,69),(181,75),(179,83),(174,87),(169,86),(165,85),(164,91),(162,96),(160,96),(161,88),(162,82),(157,79),(156,70)])
# Source rock heap by the sign, unobstructed at t362.
patch(362,[(84,94),(88,89),(93,86),(103,85),(109,80),(118,77),(128,80),(130,86),(136,89),(141,87),(142,91),(143,97),(139,100),(89,100)])
# Direct source ceiling contours from the two stable views, including
# non-warm grey rock that a colour mask would have removed.
out[-1416-Y:-1276-Y,2080:2202,3]=0
patch(359.5,[(133,13),(239,13),(239,32),(225,33),(210,35),(199,38),(187,44),(173,48),(162,49),(148,46),(137,43),(132,36)],sky=False)
patch(361.5,[(0,13),(108,13),(108,20),(102,27),(93,30),(81,34),(68,36),(54,43),(41,47),(29,47),(16,44),(5,38),(0,33)],sky=False)
# Extend only the top recorder-hidden rock where contiguous observed
# source rocks reach it, to keep above-screen camera panning natural.
q=a[135]
for xx in range(2082,2194):
 if out[-1315-Y,xx,3]:
  for yy in range(-1415,-1315):
   out[yy-Y,xx,:3]=q[20+(yy+1415)%12,154+(xx-2082)%35];out[yy-Y,xx,3]=255
# Remove a seam from the edge of two exact source destination views.
for yy in range(-1280,-1267):
 for xx in range(2405,2416):
  col=out[yy-Y,xx,:3]
  if out[yy-Y,xx,3] and col.max()<115:
   q=out[yy-Y,2420+(xx-2405)%5]
   if q[3]:out[yy-Y,xx]=q
# Actual overhead vertical edge is shown in t358.5 on the right, and
# the unseen interior up to the source cut is solid dark stone. Sample
# the dominant source stone colour rather than repeating visible squares.
q=a[135];rock=q[18:29,147:210]
vals,cnt=np.unique(rock.reshape(-1,3),axis=0,return_counts=True);dark=vals[np.argmax(cnt)]
for xx in range(2086,2196):
 for yy in range(-1415,-1321):
  if out[yy-Y,xx,3]:
   out[yy-Y,xx,:3]=dark
patch(358.5,[(232,32),(239,32),(239,96),(234,94),(229,86),(228,74),(228,60),(229,47)],sky=False)
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'source-parallax-panorama.png').convert('RGBA').crop((0,0,240,160));preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(1450,-1412),(1680,-1412),(1910,-1340),(2264,-1376)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)));preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'finish-preview.png')
