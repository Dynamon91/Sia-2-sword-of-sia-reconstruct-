"""Source boar, elemental summoning, gem counter and five tutorial pages."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'ridge-frames';A=P/'assets';a=np.load(R/'frames.npy')
def f(t):return a[round((t-232)*30)]
def pose(n,t,box,poly,sky=True):
 q=Image.fromarray(f(t)).convert('RGBA');m=Image.new('L',q.size);ImageDraw.Draw(m).polygon(poly,fill=255);q.putalpha(m);q=np.array(q.crop(box));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);mask=q[:,:,3]>0
 if sky:mask &= ~((r>=48)&(g-r>=10)&(b-g>=3)&(b-g<=47)&(b-r>=20)&(g-r<=65)&(b>98))
 lab,k=ndimage.label(mask);cnt=np.bincount(lab.flatten());cnt[0]=0;mask &= cnt[lab]>=2;q[:,:,3]=mask*255
 Image.fromarray(q).save(A/f'{n}.png')
# Source boar facing left and right: actual distinct leg/gait frames. 
pose('boar-left',235,(180,111,237,146),[(186,117),(186,115),(193,115),(195,112),(200,114),(204,112),(209,115),(213,113),(216,117),(221,118),(226,123),(230,126),(235,125),(235,123),(237,123),(236,128),(231,131),(230,136),(229,142),(232,143),(231,145),(225,145),(222,141),(221,137),(216,138),(211,140),(205,140),(200,144),(197,143),(197,139),(190,138),(185,137),(182,138),(181,136),(186,131),(186,125),(188,121)])
pose('boar-right',253,(115,109,173,143),[(117,117),(122,116),(122,114),(127,117),(132,113),(138,112),(143,110),(147,113),(151,109),(154,112),(159,111),(160,117),(162,123),(165,127),(171,130),(172,133),(170,135),(163,135),(160,139),(156,138),(153,141),(150,141),(150,136),(143,136),(138,135),(131,133),(128,139),(125,139),(124,136),(117,134),(116,131),(121,128),(122,123)])
pose('boar-fallen',261,(140,78,193,104),[(145,83),(148,79),(152,80),(155,83),(160,81),(166,82),(172,84),(174,82),(177,86),(183,90),(187,93),(190,99),(192,101),(184,102),(175,101),(167,102),(155,102),(147,104),(142,102),(142,99),(147,94),(147,90)])
# Original casting pose visible 258.4; source frame is already tinted by game.
pose('sia-cast-water',258.4,(65,59,101,110),[(68,62),(70,60),(73,62),(75,65),(75,68),(79,68),(82,66),(87,67),(91,70),(93,76),(92,80),(92,85),(96,91),(96,96),(99,103),(99,107),(96,108),(94,103),(92,98),(90,96),(88,101),(89,108),(85,109),(81,107),(80,101),(78,98),(76,100),(75,108),(71,109),(71,105),(73,99),(73,94),(74,89),(72,85),(73,78),(72,73),(68,70),(66,66)])
# Source elemental spirit visible above Sia, only source pixels with bright
# cyan/blue hue. Caster remains a separate hardware sprite.
for n,t,box in [('water-swirls',257.2,(54,49,114,94)),('water-spirit-a',257.6,(57,26,111,87)),('water-spirit-b',257.8,(57,22,113,73)),('water-column',258.0,(61,12,113,66))]:
 x,y,X,Y=box;q=f(t)[y:Y,x:X];r,g,b=np.moveaxis(q.astype(int),-1,0)
 # exclude dark blue background but retain real vivid source blues and whites.
 mask=((b>108)&(b-r>30)&(g-r>5))|((q.min(axis=-1)>164)&(b>190))
 # exclude caster in lower portions of the swirl by limiting known silhouette
 if n=='water-swirls':mask[16:47,15:42]=False
 if n=='water-spirit-a':mask[38:,15:40]=False
 if n=='water-spirit-b':mask[44:,14:44]=False
 lab,k=ndimage.label(mask);cnt=np.bincount(lab.flatten());cnt[0]=0;mask&=cnt[lab]>=2
 Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/f'{n}.png')
# Source 15 glyph from frame 235 (original HUD).
q=f(235)[27:46,121:142]
im=Image.new('L',(21,19));d=ImageDraw.Draw(im);d.polygon([(1,5),(4,3),(8,2),(9,3),(8,7),(7,12),(7,17),(2,17),(2,13),(3,9),(3,8),(1,8)],fill=255);d.polygon([(11,3),(18,2),(20,4),(18,8),(14,8),(16,10),(19,12),(19,15),(16,18),(11,17),(9,14),(10,12),(13,14),(15,14),(15,12),(10,10)],fill=255)
mask=np.asarray(im)>0
Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/'hud-15.png')
# Source dialogue with original text/portrait. Same fixed source camera 253.0
# gives clean ground; boar movements may differ, so restrict line boxes.
ref=f(253).astype(int)
for i,t in enumerate([236.0,238.4,240.5,246.0,251.0]):
 q=f(t);delta=np.max(abs(q.astype(int)-ref),axis=-1);mask=np.zeros((160,240),bool);mask[101:160,:64]=True
 white=(q.min(axis=-1)>155)&(delta>20);white[:101]=False;white[:,:70]=False;white[150:]=False
 dark=(q.max(axis=-1)<125)&ndimage.binary_dilation(white)
 txt=ndimage.binary_closing(white|dark);txt=ndimage.binary_fill_holes(txt);txt|=white|dark;txt[:101]=False;txt[:,:70]=False;txt[150:]=False
 if i>=2:txt[137:]=False
 mask|=txt;Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/f'magic-tutorial-{i}.png')
# Actual source small animal on pedestal, captured rest and flight.
pose('ridge-bird-rest',234.0,(152,65,171,79),[(154,69),(158,67),(163,67),(167,69),(169,73),(168,76),(163,77),(158,75),(155,74)])
pose('ridge-bird-flight',234.5,(82,95,101,110),[(84,99),(87,96),(91,96),(94,100),(99,104),(100,106),(95,108),(92,106),(88,106),(84,108),(83,105)])
# Source floor yellow never belongs to the boar feet/corpse. Restrict
# cleanup to lower four rows and preserve cream tusks.
for n in ('boar-left','boar-right','boar-fallen'):
 q=np.array(Image.open(A/f'{n}.png'));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);m=(r>b+25)&(g>b+18)&(r>125);m[:-5]=False;q[:,:,3][m]=0;Image.fromarray(q).save(A/f'{n}.png')
q=np.array(Image.open(A/'water-column.png'));q[:2,:,3]=0;Image.fromarray(q).save(A/'water-column.png')
# Source skull counter 2 (265.2; original displayed numeric glyph).
base=Image.open(A/'ui-skull-one.png').convert('RGBA');base.paste((0,0,0,0),(221,28,239,49))
q=np.asarray(Image.open(R/'tree-source-265.2.png').convert('RGB'))[29:46,222:239];white=q.min(axis=-1)>145;dark=(q.max(axis=-1)<112)&ndimage.binary_dilation(white)
m=ndimage.binary_fill_holes(white|dark);z=Image.fromarray(np.dstack([q,m.astype(np.uint8)*255]));base.paste(z,(222,29),z);base.save(A/'ui-skull-two.png')
out=Image.new('RGB',(960,440),'#52778e');d=ImageDraw.Draw(out)
for i,n in enumerate(['boar-left','boar-right','boar-fallen','sia-cast-water','water-swirls','water-spirit-a','water-spirit-b','water-column']):
 q=Image.open(A/f'{n}.png');x=i%4*240;y=i//4*220;d.text((x+4,y+2),n,fill='white');q=q.resize((q.width*3,q.height*3),0);out.paste(q,(x+4,y+20),q)
out.save(A/'ridge-actor-preview.png')
