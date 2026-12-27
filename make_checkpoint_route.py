"""Source-registered ladder, floating moss/skull rock and checkpoint terrain.
Only observed source RGB pixels form terrain and props. Separate masks keep
HUD, characters, pickups, checkpoint statue and birds out of baked scenery."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'checkpoint-frames';A=P/'assets'
Y=-840;H=1000;W=1540
old=np.array(Image.open(P.parent/'native-gba-v07/assets/bridge-terrain.png').convert('RGBA'));out=np.zeros((H,W,4),np.uint8);out[-660-Y:-660-Y+old.shape[0],:old.shape[1]]=old
m=np.array(Image.open(R/'mosaic.png').convert('RGBA'));o=json.load(open(R/'origin.json'));X0=o['x'];Y0=o['y']
def poly(points):
 im=Image.new('L',(m.shape[1],m.shape[0]));ImageDraw.Draw(im).polygon([(x-X0,y-Y0) for x,y in points],fill=255);return np.asarray(im)>0
r,g,b=np.moveaxis(m[:,:,:3].astype(int),-1,0);warm=(r>b+2)|(g>b+3)|(m[:,:,:3].max(axis=-1)<95)
# Genuine left cliff and two exposed ledges. The source HUD medoid ghost
# on the dark wall is removed using adjacent observed plain cliff pixels.
# Use the largest connected actual dark/warm wall component instead of
# imposing an arbitrary clipped polygon on the original irregular face.
XX,YY=np.meshgrid(np.arange(m.shape[1])+X0,np.arange(m.shape[0])+Y0)
left=(XX>=490)&(XX<=748)&(YY>=-704)&(YY<=-348)&warm
lab,n=ndimage.label(left);ct=np.bincount(lab.flatten());ct[0]=0
left=ndimage.binary_fill_holes(lab==ct.argmax())
# Upper ladder platform and actual branch/stone on top, no baked characters.
upper=poly([(642,-520),(664,-521),(685,-520),(701,-525),(717,-523),(735,-521),(760,-521),(780,-520),(803,-518),(815,-516),(822,-509),(818,-498),(803,-493),(778,-493),(751,-495),(728,-493),(706,-495),(681,-492),(658,-489),(642,-497)])&warm
tree=poly([(703,-557),(716,-556),(717,-545),(719,-540),(725,-534),(722,-527),(718,-522),(711,-520),(709,-534),(704,-540),(700,-547)])&warm
stone=poly([(699,-527),(705,-535),(714,-538),(722,-535),(728,-539),(735,-534),(741,-529),(743,-521),(700,-521)])&warm
# Source ladder rungs, actual texture; earlier visible partial ladder is
# replaced by newly registered entire ladder between the two levels.
ladder=poly([(763,-511),(782,-511),(783,-416),(763,-416)])&warm
# Left wall shelf and floating island, gnarled stone silhouettes.
small1=poly([(633,-590),(646,-592),(658,-592),(665,-589),(673,-586),(672,-578),(665,-573),(653,-572),(643,-577),(632,-580)])&warm
small2=np.zeros_like(left)
# Skull-shaped moss islands are actual source scenery, not newly designed
# blocks. Dark eye holes are source pixels, preserve moss color.
skull1=poly([(762,-640),(768,-644),(785,-645),(801,-644),(815,-642),(835,-644),(851,-643),(863,-638),(865,-630),(860,-616),(853,-610),(845,-606),(839,-604),(837,-591),(836,-580),(848,-573),(858,-567),(859,-548),(875,-540),(887,-537),(891,-512),(889,-473),(879,-465),(865,-457),(852,-451),(841,-466),(834,-481),(826,-492),(822,-503),(824,-519),(829,-540),(829,-557),(830,-572),(831,-591),(820,-601),(812,-609),(802,-612),(795,-607),(787,-605),(782,-602),(776,-611),(770,-619),(765,-630)])
skull1=ndimage.binary_fill_holes(ndimage.binary_closing(skull1&warm,iterations=1))
skull2=poly([(910,-639),(917,-643),(934,-644),(950,-644),(962,-640),(970,-636),(973,-628),(967,-613),(957,-607),(948,-603),(944,-595),(948,-585),(951,-583),(936,-580),(927,-591),(925,-605),(920,-612),(913,-625)])&warm
# Actual checkpoint shelf: separate sparkle, birds, and activated statue from
# terrain. Guard/player/gem/heart ghosts are excluded by precise contours.
cp=poly([(1051,-602),(1055,-607),(1070,-609),(1080,-611),(1091,-610),(1102,-610),(1115,-605),(1120,-605),(1130,-606),(1150,-608),(1170,-608),(1190,-608),(1210,-608),(1226,-605),(1227,-598),(1221,-582),(1214,-579),(1199,-576),(1187,-574),(1176,-574),(1165,-576),(1153,-574),(1139,-574),(1121,-581),(1108,-579),(1096,-575),(1083,-570),(1072,-561),(1061,-557),(1053,-570)])&warm
# Source moss-covered tree and stones. Keep the actual evergreen silhouette.
pine=poly([(1064,-697),(1073,-699),(1080,-689),(1082,-681),(1088,-676),(1094,-666),(1097,-660),(1102,-650),(1106,-641),(1101,-636),(1097,-632),(1096,-624),(1092,-615),(1089,-615),(1083,-631),(1077,-635),(1069,-643),(1065,-652),(1069,-661),(1062,-670),(1064,-679)])&warm
stones=poly([(1055,-616),(1061,-627),(1072,-635),(1085,-636),(1097,-631),(1106,-625),(1117,-620),(1119,-609),(1053,-609)])&warm
# Source next diagonal bridge/upper ledge visible after checkpoint. Do not
# draw future collision beyond the captured checkpoint approach on speculation.
diag=poly([(1217,-608),(1226,-609),(1306,-688),(1314,-685),(1310,-677),(1230,-599),(1220,-600)])&warm
far=poly([(1307,-687),(1324,-689),(1350,-686),(1386,-686),(1414,-686),(1442,-687),(1467,-686),(1468,-675),(1458,-669),(1448,-668),(1432,-660),(1411,-662),(1392,-661),(1379,-668),(1357,-668),(1341,-671),(1324,-676),(1312,-681)])&warm
wall=poly([(1370,-663),(1425,-662),(1430,-640),(1424,-626),(1413,-610),(1407,-575),(1398,-555),(1360,-551),(1356,-572),(1357,-598),(1364,-629)])&warm
fg=left|upper|tree|stone|ladder|small1|small2|skull1|skull2|diag|far|wall
# Clear v07 temporary ladder and overlap above the lower passage only where
# the newly visible original frame proves the terrain. Shape permits real
# cloud/sky behind islands; earlier lever passage and route preserved.
out[:(-410-Y),490:885,3]=0
out[:(-520-Y),885:1468,3]=0
# Keep only observed opaque pixels; discard small isolated source ghosts.
lab,k=ndimage.label(fg);cnt=np.bincount(lab.flatten());cnt[0]=0;fg&=(cnt[lab]>=4)|ladder
# Fill HUD ghost in main cliff with actual observed same rock colors nearby.
q=m.copy()
for x,y,w,h in [(490,-525,66,34),(575,-486,45,33)]:
 xx=x-X0;yy=y-Y0
 if xx>=0 and yy>=0:
  donor=q[yy:yy+h,xx+70:xx+70+w,:3]
  if donor.shape==(h,w,3):q[yy:yy+h,xx:xx+w,:3]=donor
sx=max(0,-X0);ex=min(m.shape[1],W-X0);sy=max(0,Y-Y0);ey=min(m.shape[0],Y+H-Y0)
mm=fg[sy:ey,sx:ex]&(m[sy:ey,sx:ex,3]>0);dst=out[Y0-Y+sy:Y0-Y+ey,X0+sx:X0+ex]
dst[mm,:3]=q[sy:ey,sx:ex][mm,:3];dst[mm,3]=255
# Use actual source clear ground under the checkpoint Sia/white sparkles.
# Stable camera at 204 before the prompt: source crop chosen just right
# of the sprite, avoiding the two source birds. If unresolved, retain
# medoid ground below the source top edge, not source actor pixels.
frames=np.load(R/'frames.npy')
# Checkpoint plateau direct clean floor patch from 203.5 and 205.5; actual
# source pixels where the player is not standing, align to medoid.
def patch(t,cam,polygon,lo,hi):
 q=frames[round(t*30)-5625];cx,cy=cam;im=Image.new('L',(240,160));ImageDraw.Draw(im).polygon(polygon,fill=255);mask=np.asarray(im)>0;mask &= (np.arange(240)[None,:]+cx>=lo)&(np.arange(240)[None,:]+cx<hi)
 sy=max(13,Y-cy);ey=min(160,Y+H-cy);sx=max(0,-cx);ex=min(240,W-cx)
 if ey<=sy or ex<=sx:return
 dst=out[cy-Y+sy:cy-Y+ey,cx+sx:cx+ex];mm=mask[sy:ey,sx:ex];dst[mm,:3]=q[sy:ey,sx:ex][mm];dst[mm,3]=255
# Source clean floating island during Sia's leap (197.5).
patch(197.5,(632,-715),[(42,108),(43,105),(57,104),(80,104),(92,106),(95,111),(89,119),(80,123),(65,124),(52,120),(44,114)],674,728)
# Replace checkpoint platform with actual clear source pixels from three
# registered views. In 203.0 Sia has not reached it and the full tree is
# exposed; 203.5 shows the underside clear; 207.5 right edge is empty
# except the already-activated statue left of this crop.
patch(203.0,(960,-735),[(88,128),(89,125),(96,123),(102,111),(110,108),(119,105),(127,99),(128,95),(109,104),(103,100),(102,95),(107,92),(103,88),(104,83),(106,80),(103,76),(106,73),(102,68),(105,64),(102,59),(103,54),(102,47),(102,40),(106,41),(109,48),(113,51),(112,58),(117,62),(117,68),(122,73),(120,80),(130,82),(132,77),(137,79),(139,87),(146,91),(145,96),(152,101),(160,110),(164,120),(190,125),(190,159),(100,159),(96,145),(90,137)],1048,1150)
# Source floor and underside body, exact lower contour on clean 203.5 frame.
patch(203.5,(1020,-710),[(28,105),(38,103),(232,103),(218,108),(217,124),(208,129),(197,139),(190,137),(183,138),(182,141),(174,140),(171,145),(161,143),(155,146),(147,149),(137,149),(131,151),(117,154),(110,159),(40,159),(39,144),(38,126),(32,118)],1048,1237)
# Left foreground rock top, clear of the bird and source character.
patch(203.0,(960,-735),[(88,126),(98,123),(102,115),(111,110),(125,105),(139,104),(152,110),(160,120),(190,124),(190,136),(88,136)],1048,1150)
# At 206.0 first bird is already airborne; restore the actual floor beneath.
patch(206.0,(1074,-710),[(94,98),(107,98),(110,102),(115,102),(115,108),(94,108)],1168,1189)
# From source 207.5 clean right edge of plateau; stone texture, no statue.
patch(207.5,(1168,-737),[(23,127),(44,127),(52,129),(61,131),(62,144),(57,151),(50,154),(33,155),(23,159)],1191,1232)
# Reuse same-source unoccupied ground colors at tiny joins only. No
# sprite/white sparkle from source can be painted into the ground.
for x in range(1150,1231):
 yy=-610-Y
 if not np.any(out[yy:yy+8,x,3]):
  donor=next((k for k in range(1148,1168) if np.any(out[yy:yy+10,k,3])),None)
  if donor is not None:out[yy:yy+10,x]=out[yy:yy+10,donor]
# Remove remaining prior guard-foot residue at lower ladder lip using
# actual neighbouring source rock, never a white rectangular fill.
for xx in range(766,784):
 yy=-416-Y
 out[yy:yy+8,xx]=out[yy:yy+8,791]
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'bridge-parallax.png').convert('RGBA').crop((0,0,240,160))
preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(610,-540),(560,-655),(755,-727),(1040,-710)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'checkpoint-route-preview.png')
