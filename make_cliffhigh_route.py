"""Reconstruct observed upper ladder, optional skull branch and plateau.
Use only decoded user footage. Direct regions avoid medoid actor imprints."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'cliffhigh-frames';A=P/'assets'
Y=-1320;H=1480;W=2320
old=np.asarray(Image.open(A/'bridge-terrain-v11.png').convert('RGBA'))
out=np.zeros((H,W,4),np.uint8);out[-1160-Y:-1160-Y+old.shape[0]]=old
m=np.asarray(Image.open(R/'mosaic.png').convert('RGBA'));o=json.load(open(R/'origin.json'));X0,Y0=o['x'],o['y']
def poly(points,w=m.shape[1],h=m.shape[0],x=X0,y=Y0):
 im=Image.new('L',(w,h));ImageDraw.Draw(im).polygon([(a-x,b-y) for a,b in points],fill=255);return np.asarray(im)>0
r,g,b=np.moveaxis(m[:,:,:3].astype(int),-1,0);warm=(r>b+2)|(g>b+3)|(m[:,:,:3].max(axis=-1)<95)
# Extend the existing shelf at the foot of the original tall ladder.
left=poly([(1188,-963),(1204,-966),(1220,-965),(1238,-963),(1250,-962),(1263,-963),(1282,-963),(1300,-962),(1327,-962),(1337,-957),(1324,-948),(1305,-942),(1284,-939),(1260,-939),(1246,-940),(1234,-943),(1220,-946),(1210,-942),(1206,-925),(1199,-919),(1202,-941),(1195,-946),(1188,-950)])
upper=poly([(1080,-1088),(1100,-1089),(1140,-1089),(1180,-1089),(1220,-1089),(1260,-1088),(1295,-1087),(1320,-1085),(1340,-1080),(1350,-1076),(1354,-1069),(1348,-1063),(1335,-1059),(1320,-1062),(1304,-1067),(1290,-1066),(1270,-1069),(1250,-1061),(1230,-1060),(1210,-1062),(1190,-1057),(1170,-1060),(1160,-1048),(1145,-1044),(1130,-1038),(1127,-1021),(1118,-1013),(1110,-1002),(1094,-997),(1080,-998)])
# Preserve the known branch endpoints and clear baked actors before replacing.
out[-1095-Y:-950-Y,1188:1356,3]=0
dst=out[Y0-Y:Y0-Y+m.shape[0],X0:X0+m.shape[1]]
keep=(upper|left)&warm&(m[:,:,3]>0)
dst[keep,:3]=m[keep,:3];dst[keep,3]=255
a=np.load(R/'frames.npy',mmap_mode='r');cam=json.load(open(R/'camera.json'))
def patch(t,points,dx=0,dy=0,sky=True,clip=None):
 i=round((t-310)*30);q=a[i];cx=cam[i]['x']+dx;cy=cam[i]['y']+dy
 mm=poly(points,240,160,0,0)
 if sky:
  r,g,b=np.moveaxis(q.astype(int),-1,0)
  mm &= ((r>b+2)|(g>b+3)|(q.max(axis=-1)<95))
 mm[:13]=False;mm[13:32,206:]=False
 if clip:
  l,rr=clip;xx=np.arange(240)+cx;mm&=(xx[None,:]>=l)&(xx[None,:]<rr)
 rr=out[cy-Y:cy-Y+160,cx:cx+240]
 assert rr.shape[:2]==(160,240),(t,cx,cy,rr.shape)
 rr[mm,:3]=q[mm,:3];rr[mm,3]=255
# Original upper ladder from 311 and 310.5. Source y 41 to 148 on t311.
patch(311,[(137,36),(159,36),(159,149),(137,149)],sky=True)
# At 310.5 the ladder's lower segment is clear except at player overlap.
patch(310.5,[(133,13),(153,13),(153,99),(133,99)],dx=10,sky=True)
# Lower ladder and small shelf exposed as Sia comes back up at 318.
# Exact x coordinate registered at ~1240; align measured endpoints.
patch(313,[(103,13),(128,13),(127,78),(105,78)],dx=0)
patch(312,[(112,81),(135,81),(135,151),(112,151)],dx=0)
# Lower shelf: direct 314 cap masked to exclude Sia's torso, then patch
# from 313 around the source skull, and clean from 316 left edge.
patch(314,[(8,48),(36,48),(47,51),(58,53),(59,59),(58,66),(45,69),(34,69),(23,64),(9,60)])
patch(313,[(101,77),(123,77),(142,78),(157,84),(178,84),(191,88),(189,92),(181,97),(164,101),(151,98),(138,97),(124,94),(114,91),(101,86)])
# Clean right cap with exact rock visible after pickup at 314.4.
patch(314.4,[(0,51),(16,51),(34,52),(52,54),(65,56),(80,56),(89,58),(95,63),(86,70),(70,74),(57,73),(45,69),(31,68),(15,63),(0,60)])
# Actual small bird island (bird independent, not baked). 314 frame has
# pitch and underside; its left cap is recovered from 316 after takeoff.
patch(314,[(126,89),(143,87),(160,86),(173,88),(178,92),(174,98),(167,102),(158,107),(147,106),(135,102),(128,99),(125,94)])
# Clear source bird contamination and retain actual clean strip from right.
for wx in range(1346,1362):
 for wy in range(-830,-820):
  if out[wy-Y,wx,3] and out[wy-Y,wx,:3].max()<115:
   q=out[wy-Y,1365+(wx-1346)%6]
   if q[3]:out[wy-Y,wx]=q
# Direct source broad plateau, free of actor. Align the camera and local
# floor with the visible walkable cap. Use adjacent views to fill seams.
patch(326.33,[(8,95),(109,95),(109,109),(118,116),(122,139),(110,159),(0,159),(0,113)],clip=(936,1036),sky=False)
patch(325.5,[(0,95),(100,95),(100,111),(94,127),(88,143),(83,159),(0,159)],clip=(1024,1110),sky=False)
patch(324,[(0,97),(94,97),(94,113),(85,125),(74,143),(61,159),(0,159)],clip=(1084,1177),sky=False)
# Upper cap beneath guard from t319, untouched left/right around ladder.
patch(319,[(0,88),(105,88),(109,93),(109,114),(101,120),(91,119),(79,122),(65,119),(52,117),(42,120),(26,116),(14,118),(0,113)],clip=(1178,1287))
patch(320,[(94,122),(135,122),(135,139),(122,142),(114,153),(99,152),(94,149)],clip=(1245,1286))
# Upper cliff left wall and source lower stepping ledge. This scene first
# exposes the wall, floor and tiny ledge before gem20 is collected.
# 326.83 camera registers a few pixels high versus the static floor;
# align directly with the continuous plateau cap (y -1087).
patch(326.83,[(0,13),(78,13),(83,30),(89,58),(88,76),(98,76),(126,81),(123,87),(112,94),(87,94),(87,122),(104,124),(104,159),(0,159)],dx=0,dy=3,sky=False)
patch(326.67,[(0,13),(68,13),(73,38),(77,58),(75,93),(84,97),(112,97),(112,112),(99,159),(0,159)],sky=False,clip=(886,972))
# Overhead stone is visible in t324–326, with natural jagged underside.
patch(324,[(0,13),(132,13),(129,31),(117,31),(106,40),(91,46),(79,45),(66,48),(45,49),(39,45),(23,51),(13,45),(0,49)],sky=True)
patch(326.33,[(107,13),(181,13),(178,27),(169,35),(153,38),(133,30),(125,28),(111,22)],sky=True)
# Fix upper ladder top using exact source 320 ladder edge (no player).
patch(319.0,[(111,90),(132,90),(132,104),(109,104)],sky=True)
# Replace both ladder rectangles with actual unoccupied source rungs.
# Sampling at 310.5 has the original wood and transparent sky gaps. A
# repeated source rung cycle is preferable to a baked Sia silhouette.
q=a[15];tile=q[31:53,133:155].copy()
r,g,b=np.moveaxis(tile.astype(int),-1,0);alpha=((r>b+2)|(g>b+3)|(tile.max(axis=-1)<95))
# Mask the ladder rectangle to observed posts, rung and connectors.
# A handful of antialiased sky pixels are removed by chroma test.
rt=np.dstack([tile,alpha.astype(np.uint8)*255])
# Restore existing bridge after the extended shelf, preserving original
# v0.11 bridge's left cap and uninterrupted wood. Exclude old upper ladder.
out[-963-Y:-938-Y,1334:1540]=old[-963+1160:-938+1160,1334:1540]
# Clean source character/ladder ghosts by replacing only known wood region.
out[-1068-Y:-964-Y,1270:1320,3]=0
out[-947-Y:-870-Y,1226:1253,3]=0
# Keep shelf and natural cap pixels; remove only identified dark boot artifacts.
def heal(x0,x1,y0,y1,donor_x):
 for yy in range(y0,y1):
  for xx in range(x0,x1):
   if out[yy-Y,xx,3]:
    d=out[yy-Y,donor_x+(xx-x0)%5].copy()
    if d[3]:out[yy-Y,xx]=d
heal(1233,1250,-965,-947,1252)
out[-870-Y:-843-Y,1226:1321,3]=0
# Source 316.5 shows the platform entirely unoccupied as Sia jumps back.
patch(316.5,[(0,107),(16,107),(26,108),(39,108),(52,110),(68,111),(79,114),(78,121),(68,127),(54,129),(40,126),(27,123),(16,120),(4,115),(0,113)],dx=-13,dy=10)

# Remove any leftover actor on top ladder lip; copy clean neighbor cap.
heal(1279,1286,-1087,-1072,1271)
# The source posts run between actual cap heights. Make the final
# source-aligned ladder foreground, keeping transparent gaps.
for x0,y0,y1 in [(1281,-1074,-952),(1234,-949,-858)]:
 for yy in range(y0,y1):
  row=rt[(yy-y0)%len(rt)]
  r=out[yy-Y,x0:x0+len(row)]
  # Transparent rung gaps must not erase foreground rock or shelf near ends.
  mask=row[:,3]>0;r[mask]=row[mask]
# Prevent visible pixels outside the source underside left of the new bridge.
# Recover the plateau sky/rock boundary from the exact unoccupied source
# face, not the player or right guard feet.
out[-1103-Y:-1094-Y,950:1080,3]=0
# Source upper overhang near stepping column: remove the small baked guard
# boots from the upper margin, leaving original rocky underside untouched.
for xx in range(1064,1096):
 for yy in range(-1198,-1180):
  if out[yy-Y,xx,3] and out[yy-Y,xx,:3].max()<95:
   d=out[yy-Y,1098+(xx-1064)%4]
   if d[3]:out[yy-Y,xx]=d

# Source left wall fills the visible left half of this room. The
# earlier mosaic was limited to the camera's right edge. Use direct
# source dark rock interior, extended only into the concealed left/top
# continuation; do not make a floating rectangle against the sky.
q=a[505] # 326.8333: dark wall is clean below the recorder strip.
dark=q[36:141,5:62].copy()
for yy in range(Y,-1035):
 for xx in range(780,946):
  if not out[yy-Y,xx,3]:
   out[yy-Y,xx,:3]=dark[(yy-Y)%len(dark),(xx-780)%dark.shape[1]]
   out[yy-Y,xx,3]=255
# At y above observed upper crop copy the actual jagged distant wall edge
# from the nearest unobstructed section, keeping interior continuously dark.
for yy in range(Y,-1203):
 srcy=-1196+(yy-Y)%25
 for xx in range(946,961):
  if not out[yy-Y,xx,3] and out[srcy-Y,xx,3]:
   out[yy-Y,xx]=out[srcy-Y,xx]
# Clean the next guard's boots from the upper shelf (only terrain for
# this milestone; its encounter will be implemented in the next slice).
# The pixels are visible at the left lip around 1067–1092.
for yy in range(-1199,-1167):
 for xx in range(1064,1096):
  col=out[yy-Y,xx,:3]
  if out[yy-Y,xx,3] and (col.max()<115 or (col.max()>205 and col.min()>180)):
   donor=out[yy-Y,1097+(xx-1064)%5]
   if donor[3]:out[yy-Y,xx]=donor
# Source shelf underside ends above this small stray row from registration.
out[-843-Y:-839-Y,1260:1321,3]=0
Image.fromarray(out).save(A/'bridge-terrain.png')
# Preview the exact world layer at a few playable viewports.
bg=Image.open(A/'source-parallax-panorama.png').convert('RGBA').crop((0,0,240,160))
preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(1130,-975),(1190,-940),(1130,-1190),(908,-1210)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'cliffhigh-preview.png')
