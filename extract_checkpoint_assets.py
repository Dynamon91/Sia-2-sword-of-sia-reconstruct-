"""Actual source checkpoint, skull, numbered HUD, two portrait pages,
ladder sword pose and original white hit/activation effects."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'checkpoint-frames';A=P/'assets';a=np.load(R/'frames.npy')
def f(t):return a[round(t*30)-5625]
def pose(n,t,box,poly,sky=True,small=2):
 q=Image.fromarray(f(t)).convert('RGBA');m=Image.new('L',q.size);ImageDraw.Draw(m).polygon(poly,fill=255);q.putalpha(m);q=np.array(q.crop(box))
 r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);mask=q[:,:,3]>0
 if sky:mask&=~((r>=48)&(g-r>=10)&(b-g>=3)&(b-g<=47)&(b-r>=20)&(g-r<=65)&(b>98))
 lab,k=ndimage.label(mask);cnt=np.bincount(lab.flatten());cnt[0]=0;mask&=cnt[lab]>=small;q[:,:,3]=mask*255
 Image.fromarray(q).save(A/f'{n}.png')
# Source ladder slash pose combines arm, real green arc, and body. Palette
# mask preserves original green/white slash; excludes ladder/rock pixels.
pose('sia-ladder-attack',191.5,(87,78,151,142),[(89,94),(90,88),(95,83),(102,79),(116,77),(128,77),(138,80),(146,86),(145,90),(139,87),(131,85),(120,84),(112,88),(103,93),(98,99),(101,105),(106,106),(110,105),(115,105),(118,109),(122,109),(127,105),(130,107),(129,114),(125,118),(124,122),(121,127),(123,134),(122,141),(115,141),(112,136),(112,130),(111,125),(108,122),(106,118),(103,115),(99,111),(96,106),(91,102)])
# Actual skull collectible with white outline and two visible poses,
# not a new token or a generated skull illustration.
pose('skull-collect-a',197.5,(182,49,212,80),[(186,51),(192,50),(196,51),(198,53),(200,50),(205,50),(206,53),(202,56),(201,59),(203,65),(205,68),(207,72),(210,75),(210,78),(203,78),(200,75),(199,70),(192,70),(191,74),(187,78),(183,78),(184,75),(186,72),(187,68),(188,64),(187,60),(187,56),(184,55),(184,52)],False)
pose('skull-collect-b',198.0,(116,98,152,120),[(118,101),(125,100),(128,102),(133,100),(138,102),(146,100),(150,102),(149,105),(144,107),(141,110),(145,115),(148,116),(148,118),(141,118),(138,115),(137,111),(130,111),(129,116),(125,118),(121,118),(122,114),(124,111),(124,108),(120,106),(117,104)],False)
# Actual source white enemy hit silhouette and green-white contact star,
# intentionally white because it is an original game effect, not a watermark.
pose('guard-flash',200.5,(88,58,128,104),[(93,62),(101,59),(107,61),(110,65),(112,69),(116,72),(120,68),(125,69),(127,72),(124,76),(121,80),(119,86),(117,91),(115,99),(116,102),(104,104),(100,101),(102,96),(100,90),(95,88),(91,84),(89,79),(91,74),(94,69)],True)
# Activated checkpoint is a genuine white silhouette of Sia. The exposed
# frame 206.7 has normal brightness, unlike the preceding full-screen flash.
pose('checkpoint-statue',206.7,(0,73,35,121),[(7,76),(13,74),(20,75),(25,78),(27,83),(27,89),(25,94),(30,99),(33,102),(31,105),(27,104),(25,103),(25,109),(28,115),(29,118),(24,120),(20,117),(19,112),(16,112),(12,116),(10,120),(5,119),(4,115),(7,110),(8,105),(5,103),(3,109),(2,115),(0,114),(1,106),(3,100),(6,94),(9,90),(7,86),(6,81)],False)
# Actual source sparkles (small white light dots) at two observed frames.
for n,t,box in [('checkpoint-spark-a',205.5,(107,67,140,96)),('checkpoint-spark-b',204.0,(106,67,140,94))]:
 x,y,X,Y=box;q=f(t)[y:Y,x:X];r,g,b=np.moveaxis(q.astype(int),-1,0);m=(q.min(axis=-1)>155)&(q.max(axis=-1)-q.min(axis=-1)<90)
 Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/f'{n}.png')
# Original counter digits. Trace individual glyphs so the bright source
# cloud behind 11 and 14 is never kept as a white rectangular sprite.
left=[(1,6),(3,4),(5,2),(8,2),(9,3),(8,7),(7,12),(7,16),(2,16),(2,13),(3,9),(3,8),(1,8)]
rights={'11':[(9,6),(11,4),(13,2),(16,2),(17,3),(16,8),(15,12),(15,16),(10,16),(10,13),(11,9),(11,8),(9,8)],
'12':[(10,5),(12,2),(15,2),(17,4),(17,8),(15,11),(17,13),(17,15),(15,17),(10,16),(9,13),(10,10),(12,8),(10,8)],
'13':[(9,4),(12,2),(16,2),(17,4),(16,7),(15,8),(17,10),(17,14),(15,17),(11,17),(9,15),(9,12),(12,11),(12,9),(10,7),(9,7)],
'14':[(13,2),(16,2),(17,4),(16,10),(17,11),(17,13),(15,14),(15,16),(11,16),(10,13),(9,11),(9,8),(11,5)]}
for n,t in [('11',196.5),('12',198.0),('13',204.0),('14',208.0)]:
 q=f(t)[27:46,121:141];r,g,b=np.moveaxis(q.astype(int),-1,0)
 im=Image.new('L',(20,19));d=ImageDraw.Draw(im);d.polygon(left,fill=255);d.polygon(rights[n],fill=255)
 mask=np.asarray(im)>0
 sky=(b>r+12)&(g>r+5)&(q.max(axis=-1)>100);mask&=~sky
 Image.fromarray(np.dstack([q,mask*255]).astype(np.uint8)).save(A/f'hud-{n}.png')
# Remove source yellow floor residue at the feet of the genuine white statue
# and hit silhouette, keeping authentic outlines/white pixels elsewhere.
for n in ['checkpoint-statue','guard-flash']:
 q=np.array(Image.open(A/f'{n}.png'));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0)
 pale=(r>150)&(g>128)&(g>b+18)&(b<190)&(np.indices(r.shape)[0]>=r.shape[0]-10)
 q[pale,3]=0;Image.fromarray(q).save(A/f'{n}.png')
# Source HUD skull is partially under the recording avatar. The visible left
# part is kept, and a symmetric same-source mask completes the hidden right
# side. This is an inferred restoration, not verified original hidden pixels.
q=f(198.5)[14:34,197:213].copy()
# copy visible left part only and mirrored pixels for avatar-covered area.
q[:,9:]=q[:,6::-1]
white=(q.min(axis=-1)>130)&(q.max(axis=-1)-q.min(axis=-1)<110)
dark=(q.max(axis=-1)<100)&ndimage.binary_dilation(white)
im=Image.new('L',(16,20));ImageDraw.Draw(im).polygon([(1,6),(3,3),(5,2),(10,2),(13,4),(15,7),(15,11),(13,13),(12,17),(9,18),(6,18),(3,16),(3,13),(1,11)],fill=255)
mask=ndimage.binary_fill_holes(white|dark)&(np.asarray(im)>0)
sk=Image.fromarray(np.dstack([q,mask*255]).astype(np.uint8))
# actual number 1 source visible below recorder overlay. Use visible glyph
# from same source, excluding avatar and background sky.
q=f(198.5)[30:46,222:231];white=q.min(axis=-1)>150;dark=(q.max(axis=-1)<100)&ndimage.binary_dilation(white)
dig=Image.fromarray(np.dstack([q,(ndimage.binary_fill_holes(white|dark)*255)]).astype(np.uint8))
im=Image.new('RGBA',(240,160));im.paste(sk,(197,14),sk);im.paste(dig,(222,30),dig);im.save(A/'ui-skull-one.png')
# Actual source checkpoint portrait pages. Use clean same-camera 205.5 for
# difference masking of the original white glyphs and dark outline.
ref=f(205.5).astype(int)
for i,t in enumerate([204.0,205.0]):
 q=f(t);delta=np.max(abs(q.astype(int)-ref),axis=-1);mask=np.zeros((160,240),bool);mask[101:160,:64]=True
 white=(q.min(axis=-1)>148)&(delta>20);white[:102]=False;white[:,:70]=False;white[150:]=False
 ink=(q.max(axis=-1)<115)&ndimage.binary_dilation(white)&(delta>15)
 txt=(ndimage.binary_dilation(white)&(delta>24))|white|ink
 txt=ndimage.binary_fill_holes(txt);txt|=(q.min(axis=-1)>155)&ndimage.binary_dilation(ink)
 txt[:101]=False;txt[:,:65]=False;txt[150:]=False;mask|=txt
 Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/f'checkpoint-tutorial-{i}.png')
out=Image.new('RGB',(960,440),'#52778e')
for i,n in enumerate(['sia-ladder-attack','skull-collect-a','skull-collect-b','guard-flash','checkpoint-statue','checkpoint-spark-a','checkpoint-spark-b','hud-11','hud-12','hud-13','hud-14']):
 q=Image.open(A/f'{n}.png');q=q.resize((q.width*3,q.height*3),0);x=(i%5)*192;y=(i//5)*150;out.paste(q,(x,y),q)
out.save(A/'checkpoint-actors-preview.png')
