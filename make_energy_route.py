"""Registered source terrain from the real energy-ball gap and next bridge.
Opaque pixels are selected from the actual source medoid, without recorder
overlay, player/HUD or invented white filler. Future diagonal bridge is art
only until its source traversal is implemented."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'energy-frames';A=P/'assets'
Y=-400;H=560;W=1480
out=np.zeros((H,W,4),np.uint8)
old=np.array(Image.open(P.parent/'native-gba-v05/assets/bridge-terrain.png').convert('RGBA'));out[-360-Y:-360-Y+old.shape[0],:old.shape[1]]=old
# Fix v0.5 inferred high wall extension: actual newly exposed sky/gap above
# the lower wall is clear in this footage. Keep lower original cave/wall.
out[:(-225-Y),860:960,3]=0
m=np.array(Image.open(R/'mosaic.png').convert('RGBA'));origin=json.load(open(R/'origin.json'));X0=origin['x'];Y0=origin['y']
def poly(points):
 im=Image.new('L',(m.shape[1],m.shape[0]));ImageDraw.Draw(im).polygon([(x-X0,y-Y0) for x,y in points],fill=255);return np.asarray(im)>0
r,g,b=np.moveaxis(m[:,:,:3].astype(int),-1,0);warm=(r>b+2)|(g>b+3)|(m[:,:,:3].max(axis=-1)<90)
# Original next ledge starts at the right side of the gap and rises to a
# narrow cliff tip. The cliff face extends below the observed viewport.
ledge=poly([(932,-217),(938,-221),(958,-221),(979,-219),(992,-222),(1000,-228),(1013,-236),(1025,-244),(1038,-246),(1055,-246),(1072,-244),(1080,-239),(1076,-232),(1067,-228),(1057,-219),(1059,-194),(1060,-175),(1058,-154),(951,-149),(944,-169),(940,-192),(934,-206)])
ledge=ndimage.binary_fill_holes(ndimage.binary_closing(ledge&warm,iterations=1))
# Bridge across the second gap; source plank/rope and rock pier at left.
bridge=poly([(1152,-242),(1190,-244),(1234,-242),(1288,-242),(1297,-240),(1297,-231),(1288,-225),(1284,-233),(1271,-230),(1268,-235),(1255,-228),(1251,-236),(1237,-233),(1228,-225),(1222,-236),(1205,-231),(1202,-225),(1196,-236),(1179,-232),(1175,-225),(1171,-236),(1152,-233)])&warm
pier=poly([(1152,-239),(1160,-237),(1157,-227),(1150,-219),(1148,-201),(1151,-185),(1154,-154),(1139,-153),(1138,-180),(1140,-206),(1145,-228)])&warm
# Right rocky platform and source wall. The wall is continuous to top of
# viewport but no climb behavior is invented for the unimplemented area.
right=poly([(1290,-242),(1300,-244),(1310,-244),(1320,-250),(1335,-260),(1355,-262),(1376,-260),(1397,-259),(1412,-258),(1430,-261),(1434,-277),(1440,-299),(1447,-315),(1455,-324),(1474,-324),(1477,-151),(1300,-151),(1288,-170),(1293,-185),(1291,-204),(1295,-219)])
right=ndimage.binary_fill_holes(ndimage.binary_closing(right&warm,iterations=1))
# Observed diagonal wood bridge and hanging root shelf, no collision yet.
upper=poly([(1223,-395),(1234,-395),(1248,-381),(1264,-367),(1276,-354),(1294,-337),(1310,-335),(1323,-331),(1329,-325),(1325,-314),(1319,-310),(1314,-299),(1309,-288),(1304,-298),(1300,-311),(1296,-300),(1290,-289),(1284,-298),(1288,-312),(1279,-305),(1275,-315),(1269,-321),(1270,-333),(1255,-346),(1241,-360),(1226,-377)])&warm
fg=(ledge|bridge|pier|right|upper)&(m[:,:,3]>0)
# Remove tiny detached pixel specks from the medoid alpha edge; retain real
# dark-outline ropes and visible stone. This does not alter opaque RGB.
lab,n=ndimage.label(fg);ct=np.bincount(lab.flatten());ct[0]=0;fg&=ct[lab]>=3
sx=max(0,-X0);ex=min(m.shape[1],W-X0);sy=max(0,Y-Y0);ey=min(m.shape[0],Y+H-Y0)
q=m[sy:ey,sx:ex];mm=fg[sy:ey,sx:ex];dst=out[Y0-Y+sy:Y0-Y+ey,X0+sx:X0+ex];dst[mm,:3]=q[mm,:3];dst[mm,3]=255
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'bridge-parallax.png').convert('RGBA').crop((0,0,240,160))
preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(760,-310),(910,-320),(1050,-340),(1220,-350)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'energy-route-preview.png')
