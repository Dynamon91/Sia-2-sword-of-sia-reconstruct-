"""Upper ledges, diagonal walkway, lever shelf, and cleared crawl corridor.
Uses registered source medoid pixels and actual post-lever exposed terrain.
Thorns and lever are separate source-derived world overlays, not baked in."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'climb-frames';C=P/'crawl-frames';A=P/'assets'
Y=-660;H=820;W=1540
old=np.array(Image.open(P.parent/'native-gba-v06/assets/bridge-terrain.png').convert('RGBA'));out=np.zeros((H,W,4),np.uint8);out[-400-Y:-400-Y+old.shape[0],:old.shape[1]]=old
# Later exposed source now shows real upper shelf and wall. Erase the old
# v06 provisional visible upper diagonal/roots only, not the playable route.
out[:(-280-Y),1100:,3]=0
m=np.array(Image.open(R/'mosaic.png').convert('RGBA'));o=json.load(open(R/'origin.json'));X0=o['x'];Y0=o['y']
def poly(q,origin,points):
 im=Image.new('L',(q.shape[1],q.shape[0]));ImageDraw.Draw(im).polygon([(x-origin[0],y-origin[1]) for x,y in points],fill=255);return np.asarray(im)>0
def warmmask(q):
 r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);return (r>b+2)|(g>b+3)|(q[:,:,:3].max(axis=-1)<100)
def apply(q,origin,mask):
 x0,y0=origin;sx=max(0,-x0);ex=min(q.shape[1],W-x0);sy=max(0,Y-y0);ey=min(q.shape[0],Y+H-y0)
 mm=mask[sy:ey,sx:ex]&(q[sy:ey,sx:ex,3]>0);dst=out[y0-Y+sy:y0-Y+ey,x0+sx:x0+ex];dst[mm,:3]=q[sy:ey,sx:ex][mm,:3];dst[mm,3]=255
w=warmmask(m);p=lambda points:poly(m,(X0,Y0),points)
# Original hanging shelf and diagonal bridge, slender rope/post geometry.
hang=p([(1270,-333),(1278,-340),(1290,-341),(1307,-340),(1321,-336),(1329,-330),(1328,-320),(1319,-310),(1313,-308),(1318,-296),(1311,-295),(1305,-306),(1302,-295),(1299,-286),(1295,-299),(1290,-291),(1286,-304),(1281,-301),(1283,-311),(1276,-316)])&w
diag=p([(1195,-413),(1205,-409),(1284,-333),(1285,-328),(1275,-331),(1260,-344),(1235,-369),(1210,-394),(1200,-403),(1197,-397),(1193,-404)])&w
small=p([(1148,-408),(1153,-413),(1177,-414),(1194,-412),(1204,-407),(1202,-397),(1190,-393),(1175,-392),(1154,-396)])&w
# Upper lever plateau. The lever is excluded from static source art.
upper=p([(884,-503),(906,-504),(948,-504),(954,-511),(967,-516),(977,-515),(993,-507),(1030,-504),(1044,-498),(1055,-494),(1066,-487),(1065,-478),(1060,-468),(1049,-467),(1036,-474),(1024,-475),(1013,-471),(1001,-467),(1000,-439),(995,-438),(990,-453),(983,-441),(977,-440),(973,-456),(969,-447),(962,-455),(957,-442),(952,-444),(951,-462),(943,-476),(924,-475),(909,-479),(894,-478),(884,-468),(882,-481)])&w
# Remove lever post and handle above the shelf so it can visibly toggle.
upper &= ~p([(905,-535),(938,-535),(938,-505),(905,-505)])
# Left rock wall and a distant shelf above are only scenery; actual source
# shows blocked left path at the top of the lever platform.
left=p([(837,-643),(892,-643),(887,-612),(890,-578),(885,-550),(887,-530),(885,-512),(887,-495),(890,-468),(881,-458),(869,-457),(864,-468),(861,-480),(846,-489),(829,-500),(817,-511),(824,-536),(831,-566),(829,-598),(834,-624)])&w
far=p([(1110,-630),(1123,-633),(1146,-632),(1173,-628),(1210,-626),(1234,-620),(1235,-604),(1228,-599),(1214,-590),(1202,-590),(1179,-582),(1173,-570),(1165,-565),(1159,-552),(1152,-561),(1148,-553),(1143,-571),(1136,-582),(1126,-592),(1118,-605)])&w
# Right vertical wall real exposed at successive camera heights. Include
# only actual opaque rock pixels rather than extending a rectangular cutout.
right=p([(1410,-475),(1535,-475),(1535,-181),(1432,-181),(1417,-202),(1416,-229),(1414,-248),(1423,-264),(1420,-280),(1412,-304),(1415,-329),(1404,-352),(1408,-372),(1402,-395),(1405,-419),(1406,-440)])&w
fg=(hang|diag|small|upper|left|far|right)
lab,n=ndimage.label(fg);ct=np.bincount(lab.flatten());ct[0]=0;fg&=(ct[lab]>=5)|diag
apply(m,(X0,Y0),fg)
# Cleared lower corridor is taken from source after the lever. It contains
# the actual purple walkway and the guard's clean underlying terrain.
cm=np.array(Image.open(C/'mosaic.png').convert('RGBA'));co=json.load(open(C/'origin.json'));CX,CY=co['x'],co['y'];cw=warmmask(cm)
cp=lambda points:poly(cm,(CX,CY),points)
floor=cp([(747,-415),(770,-419),(792,-417),(813,-414),(835,-412),(890,-412),(930,-414),(967,-413),(1003,-413),(1037,-412),(1063,-413),(1081,-411),(1093,-410),(1093,-398),(1085,-387),(1070,-385),(1054,-389),(1032,-379),(1017,-382),(998,-376),(980,-379),(960,-374),(944,-375),(933,-380),(917,-374),(898,-382),(881,-380),(861,-383),(851,-380),(824,-385),(806,-380),(791,-387),(775,-382),(755,-385),(746,-392)])
# Purple path colors may not be warm, keep solid polygon and reject sky only
# at contours. Source medoid contains no original thorn pixels post-lever.
rr,gg,bb=np.moveaxis(cm[:,:,:3].astype(int),-1,0);purple=(rr>bb-28)&(gg<rr+8)&(rr>50)
floor=ndimage.binary_fill_holes(ndimage.binary_closing(floor&(cw|purple),iterations=1))
# Retain source ladder visible at the left approach but no future ladder
# progression until its higher source terrain has been recovered.
lad=cp([(764,-452),(779,-452),(780,-417),(763,-417)])&cw
apply(cm,(CX,CY),floor)
# The medoid ladder crop contains a moving guard; replace it with genuine
# exposed rungs from the later source, and keep the guard independent.
import subprocess
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss','189.5','-i',str(P.parent/'reference/videoplayback.mp4'),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(160,240,3)
q=a[13:63,130:153];r,g,b=np.moveaxis(q.astype(int),-1,0);mask=(r>b+2)|(g>b+3)|(q.max(axis=-1)<100)
dst=out[-465-Y:-415-Y,762:785];dst[mask,:3]=q[mask];dst[mask,3]=255
# Replace any tiny source guard-foot residue at exact floor lip with nearby
# source stone pixels from the same original plateau.
for xx in range(772,779):
 yy=-416-Y
 out[yy:yy+4,xx]=out[yy:yy+4,790]

# Build dynamic source thorn overlay (active prior to the lever).
thorns=p([(891,-414),(891,-429),(896,-438),(900,-432),(902,-421),(908,-438),(912,-424),(917,-438),(921,-418),(928,-435),(933,-429),(934,-419),(941,-437),(945,-430),(949,-416),(956,-437),(960,-431),(964,-416),(967,-411),(891,-411)])&w
tx,ty,tw,th=888,-442,86,34
q=np.zeros((th,tw,4),np.uint8)
src=m[ty-Y0:ty-Y0+th,tx-X0:tx-X0+tw];mask=thorns[ty-Y0:ty-Y0+th,tx-X0:tx-X0+tw]
q[:,:,:3]=src[:,:,:3];q[:,:,3]=(mask&(src[:,:,3]>0))*255
Image.fromarray(q).save(A/'thorn-overlay.png')
Image.fromarray(out).save(A/'bridge-terrain.png')
b=np.array(Image.open(A/'bridge-parallax.png').convert('RGB'));dark=b.max(axis=-1)<72
if np.any(dark):
 _,idx=ndimage.distance_transform_edt(dark,return_indices=True);b[dark]=b[idx[0],idx[1]][dark]
Image.fromarray(b).save(A/'bridge-parallax.png')
bg=Image.fromarray(b).convert('RGBA').crop((0,0,240,160))
preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(1200,-400),(1080,-490),(880,-520),(750,-510)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'climb-route-preview.png')
