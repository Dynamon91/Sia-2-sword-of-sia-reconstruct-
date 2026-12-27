"""Source-backed cliff wall, upper ledge, animated sack chamber, bridge/slope.
Fixed local anchors correct cumulative drift from sparsely textured sky."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'finalcliff-frames';A=P/'assets'
Y=-1460;H=1620;W=2320
old=np.asarray(Image.open(A/'bridge-terrain-v12.png').convert('RGBA'));out=np.zeros((H,W,4),np.uint8);out[-1320-Y:-1320-Y+old.shape[0]]=old
m=np.asarray(Image.open(R/'mosaic.png').convert('RGBA'));o=json.load(open(R/'origin.json'));X0,Y0=o['x']+30,o['y']-40
def poly(points,w=m.shape[1],h=m.shape[0],x=X0,y=Y0):
 im=Image.new('L',(w,h));ImageDraw.Draw(im).polygon([(a-x,b-y) for a,b in points],fill=255);return np.asarray(im)>0
r,g,b=np.moveaxis(m[:,:,:3].astype(int),-1,0);warm=(r>b+2)|(g>b+3)|(m[:,:,:3].max(axis=-1)<95)
# Outer source rock shapes, not rectangular crops; dynamic skull, bags,
# birds, guard and Sia are explicitly excluded from the static layer.
left=poly([(825,-1370),(918,-1378),(934,-1360),(946,-1344),(949,-1315),(956,-1292),(956,-1260),(955,-1245),(963,-1240),(980,-1241),(991,-1238),(997,-1233),(990,-1228),(978,-1223),(963,-1220),(956,-1219),(953,-1199),(958,-1180),(958,-1150),(969,-1145),(991,-1144),(1005,-1139),(1007,-1135),(997,-1130),(992,-1128),(956,-1128),(948,-1119),(825,-1119)])
right=poly([(1066,-1278),(1080,-1281),(1100,-1279),(1140,-1281),(1180,-1278),(1206,-1276),(1242,-1275),(1245,-1269),(1238,-1258),(1225,-1250),(1206,-1249),(1192,-1244),(1186,-1220),(1193,-1213),(1208,-1203),(1219,-1189),(1223,-1174),(1221,-1158),(1209,-1159),(1199,-1150),(1183,-1153),(1165,-1147),(1144,-1141),(1124,-1144),(1107,-1151),(1093,-1152),(1082,-1164),(1074,-1171),(1072,-1175),(1083,-1182),(1097,-1182),(1100,-1208),(1093,-1213),(1085,-1225),(1080,-1236),(1080,-1248),(1074,-1258),(1066,-1268)])
ceiling=poly([(1055,-1420),(1220,-1420),(1240,-1400),(1300,-1400),(1365,-1412),(1390,-1408),(1384,-1392),(1373,-1380),(1358,-1371),(1338,-1363),(1320,-1349),(1305,-1352),(1289,-1358),(1272,-1352),(1257,-1361),(1240,-1357),(1225,-1359),(1206,-1356),(1193,-1344),(1178,-1354),(1165,-1351),(1150,-1359),(1136,-1350),(1122,-1348),(1106,-1353),(1097,-1360),(1080,-1357),(1066,-1366),(1055,-1378)])
bridge=poly([(1235,-1277),(1368,-1277),(1370,-1271),(1361,-1263),(1346,-1266),(1334,-1261),(1320,-1266),(1305,-1262),(1294,-1265),(1279,-1261),(1260,-1265),(1244,-1262),(1236,-1265)])
slope=poly([(1365,-1273),(1376,-1279),(1386,-1284),(1397,-1288),(1407,-1294),(1419,-1301),(1434,-1308),(1448,-1313),(1463,-1317),(1490,-1317),(1500,-1312),(1493,-1300),(1488,-1290),(1483,-1282),(1470,-1280),(1463,-1266),(1453,-1260),(1438,-1254),(1424,-1249),(1410,-1237),(1395,-1239),(1381,-1246),(1370,-1254),(1364,-1264)])
# Remove prior uncertain top wall/overhang within newly observed region.
out[-1408-Y:-1150-Y,947:1248,3]=0
dst=out[Y0-Y:Y0-Y+m.shape[0],X0:X0+m.shape[1]]
keep=(left|right|ceiling|bridge|slope)&warm&(m[:,:,3]>0);dst[keep,:3]=m[keep,:3];dst[keep,3]=255
# Extend uninterrupted observed dark rock above and left of the visible edge
# to cover concealed recorder pixels; do not extend any walkable geometry.
a=np.load(R/'frames.npy',mmap_mode='r');cam=json.load(open(R/'camera.json'))
def patch(t,points,dx=30,dy=-40,sky=True,clip=None):
 i=round((t-335)*30);q=a[i];cx=cam[i]['x']+dx;cy=cam[i]['y']+dy
 mm=poly(points,240,160,0,0)
 if sky:
  r,g,b=np.moveaxis(q.astype(int),-1,0);mm &= ((r>b+2)|(g>b+3)|(q.max(-1)<95))
 mm[:13]=False;mm[13:32,206:]=False
 if clip:
  l,rr=clip;xx=np.arange(240)+cx;mm&=(xx[None,:]>=l)&(xx[None,:]<rr)
 rr=out[cy-Y:cy-Y+160,cx:cx+240]
 if rr.shape[:2]!=(160,240):raise ValueError((t,cx,cy,rr.shape))
 rr[mm,:3]=q[mm,:3];rr[mm,3]=255
# The source right lower lip is empty at 335.0 just after the guard falls.
patch(335,[(168,102),(185,102),(196,99),(204,95),(208,102),(204,114),(204,123),(197,127),(189,127),(177,121),(169,116)])
# Left upper lip visible in the same frame and after the jump.
patch(335,[(48,37),(65,37),(79,39),(88,43),(83,49),(67,56),(54,53),(48,49)])
# The cap at 339.5/340 is occupied by Sia at the left, while the central
# section is clean. Take a later unobstructed cap view for left edge.
patch(340,[(48,141),(174,141),(178,146),(178,159),(46,159)],sky=False,clip=(1080,1200))
patch(344,[(0,106),(91,106),(91,118),(84,132),(66,159),(0,159)],sky=False,clip=(1084,1160))
# Clear isolated player pixels from the static cap using actual adjacent
# clean cap pixels sampled from 341 (the same platform).
for yy in range(-1279,-1266):
 for xx in range(1080,1104):
  if out[yy-Y,xx,3]:
   q=out[yy-Y,1110+(xx-1080)%8]
   if q[3]:out[yy-Y,xx]=q
# Skull on the right lip and bridge bird move independently. Restore
# the unoccupied bridge and nearby cap using the same wood from 349.
for yy in range(-1285,-1269):
 for xx in range(1224,1254):
  if out[yy-Y,xx,3] and out[yy-Y,xx,:3].max()<130:
   donor=out[yy-Y,1207+(xx-1224)%8]
   if donor[3]:out[yy-Y,xx]=donor
# Source terrain top of slope, actual clear path at 350. Keep only the
# wood/rock area, excluding the two resting birds (independent actors).
patch(350,[(131,104),(146,96),(158,89),(169,83),(184,77),(197,72),(210,68),(239,68),(239,90),(220,98),(202,110),(177,128),(155,137),(141,135),(132,121)],sky=True)
# Clean feather artifacts from the slope cap by copying neighboring
# exposed source cap along the measured incline rather than painting shapes.
for xx in range(1403,1438):
 yy=-1270-(xx-1368)*39//83
 for y in range(yy-7,yy+2):
  if out[y-Y,xx,3] and out[y-Y,xx,:3].max()<95:
   nx=min(xx+8,1447);dy=-(nx-xx)*39//83;donor=out[y+dy-Y,nx]
   if donor[3]:out[y-Y,xx]=donor
# Direct clean source right rock interior from 336, excluding Sia at x55–82.
patch(336,[(85,13),(205,13),(199,23),(190,31),(186,39),(188,50),(180,62),(182,75),(181,88),(188,106),(188,113),(195,130),(185,142),(171,144),(159,149),(145,157),(125,158),(111,158),(99,154),(85,149)],sky=False)
# Direct unoccupied source ceiling 342.17. Restrict its serrated bottom
# shape, never bake any suspended cord or owl into the rock.
patch(342.17,[(36,13),(239,13),(239,67),(225,61),(212,64),(198,68),(183,61),(170,68),(153,75),(142,76),(128,71),(118,66),(109,71),(102,74),(88,62),(78,59),(68,64),(57,67),(48,69),(40,65),(32,60),(34,48),(36,39)],sky=False)
# Source clean top of slope after the birds fly, old cap no bird baked in.
patch(351.5,[(0,119),(12,113),(27,108),(39,103),(55,99),(64,98),(65,105),(57,114),(40,127),(22,139),(0,146)],sky=True,clip=(1406,1466))
# Remove baked bird/guard/skull or player outlines above known cap. Keep
# original alpha below ledge top and clear its transparent boundary.
out[-1292-Y:-1280-Y,1066:1245,3]=0
out[-1287-Y:-1277-Y,1226:1368,3]=0
# A small part of the old source skull silhouette sits in the wood. Reuse
# the unoccupied source wood texture visible to its right to recover it.
for x0,x1,donor in [(1227,1250,1255),(1298,1320,1331)]:
 for yy in range(-1278,-1264):
  for xx in range(x0,x1):
   q=out[yy-Y,donor+(xx-x0)%7]
   if q[3]:out[yy-Y,xx]=q
# Bound the upper ceiling beyond recorder-hidden region using actual
# continuous dark rock interior, not the spotted silhouette's underside.
rock=a[0][31:135,3:35]
for yy in range(Y,-1130):
 for xx in range(780,946):
  if not out[yy-Y,xx,3]:
   out[yy-Y,xx,:3]=rock[(yy-Y)%len(rock),(xx-780)%rock.shape[1]];out[yy-Y,xx,3]=255
rock=a[215][18:45,55:90] # stable dark ceiling source
for yy in range(Y,-1380):
 for xx in range(1069,1325):
  if not out[yy-Y,xx,3]:
   out[yy-Y,xx,:3]=rock[(yy-Y)%len(rock),(xx-1069)%rock.shape[1]];out[yy-Y,xx,3]=255
# Repaint the continuous plateau cap from real unobstructed pixels in
# the stationary source view; the later right-cliff patch had occluded
# this overlap. Preserve irregular lip silhouette and nonrepeating rock.
q=a[215] # 342.166..., clean plateau between Sia and skull
cap=q[139:159,88:180]
for xx in range(1080,1240):
 for yy in range(-1277,-1257):
  out[yy-Y,xx,:3]=cap[yy+1277,(xx-1080)%cap.shape[1]]
  out[yy-Y,xx,3]=255
# Genuine left-lip silhouette (source 343) before Sia's foot.
patch(343,[(48,135),(57,135),(62,137),(62,146),(55,152),(51,152),(48,147)],sky=False)
# Remove tiny baked source actor remnants directly above the cap.
out[-1291-Y:-1277-Y,1080:1238,3]=0
# Right vertical wall from 335, including visible vine and stone shape.
patch(335,[(197,13),(239,13),(239,99),(204,99),(200,89),(199,70),(196,56),(195,41)],sky=False)
# Only restore the observed continuous vertical stone at the overlapping
# gap, not the sky along its jagged edge.
for yy in range(-1237,-1200):
 for xx in range(1098,1116):
  if not out[yy-Y,xx,3]:
   q=out[yy-Y,1120+(xx-1098)%6]
   if q[3]:out[yy-Y,xx]=q
# No top-row recorder artifacts: fill hidden band from dark actual
# source interior; the visible jagged silhouette below remains intact.
q=a[215]
for yy in range(Y,-1403):
 for xx in range(1064,1325):
  if out[-1403-Y,xx,3]:
   out[yy-Y,xx,:3]=q[24+(yy-Y)%22,70+(xx-1064)%45];out[yy-Y,xx,3]=255
# Correct the far ceiling from a clean source still at 349.0. The
# median mask can leave square sky holes because grey rock is not warm.
# Here the true irregular source edge is hand traced and copied opaque.
out[-1416-Y:-1331-Y,1234:1372,3]=0
patch(349,[(0,13),(134,13),(127,18),(118,23),(109,28),(100,31),(96,35),(86,34),(76,29),(66,25),(57,21),(47,26),(35,30),(25,23),(18,20),(9,20),(0,23)],sky=False)
# The recording banner obscures the top 13 rows; fill contiguous rock only
# in columns where a visible dark ceiling is actually connected.
q=a[215]
for xx in range(1234,1368):
 if out[-1361-Y,xx,3]:
  for yy in range(Y,-1361):
   out[yy-Y,xx,:3]=q[24+(yy-Y)%22,70+(xx-1234)%45];out[yy-Y,xx,3]=255
# Remove the disconnected few-pixel ceiling fragment created at the
# right edge of overlapping camera crops. The real ceiling is attached
# to the left-hand rock body, not a floating shard.
clear=out[Y-Y:-1330-Y,1320:1420]
lab,n=ndimage.label(clear[:,:,3]>0,np.ones((3,3)));attached=set(lab[:,0]);attached.discard(0)
for k in range(1,n+1):
 if k not in attached:clear[lab==k,3]=0
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'source-parallax-panorama.png').convert('RGBA').crop((0,0,240,160));preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(878,-1280),(930,-1375),(1026,-1416),(1234,-1374)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)));preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'finalcliff-preview.png')
