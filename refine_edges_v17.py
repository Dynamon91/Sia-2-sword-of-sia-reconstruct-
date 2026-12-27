"""Conservative source-cel alpha cleanup, preserving RGB on retained source pixels.
No image synthesis, resampling, repositioning or collision modifications.
Coordinates are in each original native-resolution cel, before OBJ trimming."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,subprocess,json
P=Path(__file__).parent; A=P/'assets'; BASE=P.parent/'native-gba-v16/assets'
changes={}
def load(n):return np.array(Image.open(BASE/f'{n}.png').convert('RGBA'))
def store(n,q):
 old=load(n); assert q.shape==old.shape
 before=old[:,:,3]>0;after=q[:,:,3]>0
 changes[n]={'removed':int((before&~after).sum()),'added':int((~before&after).sum()),'retained_rgb_changed':int(np.any(q[:,:,:3]!=old[:,:,:3],axis=-1)[before&after].sum())}
 Image.fromarray(q).save(A/f'{n}.png')
def poly(shape,pts):
 m=Image.new('L',(shape[1],shape[0]));ImageDraw.Draw(m).polygon(pts,fill=255);return np.asarray(m)>0
def clean(n,regions=(),ground=None,sky=None,tiny=0):
 q=load(n);m=q[:,:,3]>0;r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);yy,xx=np.indices(m.shape)
 for pts in regions:m &= ~poly(m.shape,pts)
 if ground is not None:
  # Pale olive / yellow terrain, limited to each inspected lower strip.
  m &= ~((yy>=ground)&(r>117)&(g>106)&(g-b>10)&(r-g<42)&(b<170))
 if sky is not None:
  m &= ~((b>r+9)&(g>r+5)&(b>100)&poly(m.shape,sky))
 if tiny:
  lab,k=ndimage.label(m,np.ones((3,3)));cnt=np.bincount(lab.ravel());cnt[0]=0;m &= cnt[lab]>=tiny
 q[:,:,3]=m*255;store(n,q)
def rect(l,t,r,b):return [(l,t),(r,t),(r,b),(l,b)]
# Source ground slivers, stray compression pixels, and baked background between
# legs. Restrict removal to inspected masks, not every light colored pixel.
clean('guard-idle',[rect(0,40,4,43),rect(11,42,21,45)],ground=38,tiny=3)
clean('guard-raised',[],ground=47,tiny=2)
clean('guard-walk',[[(5,27),(10,22),(15,17),(14,24),(9,32),(7,32)],rect(25,39,35,43)],ground=31,tiny=3)
clean('guard-fallen',[rect(44,13,56,17)],ground=12,tiny=3)
clean('mace-idle',[rect(5,30,7,33),[(16,26),(21,26),(21,32),(19,36),(16,36)]],ground=28,tiny=3)
clean('mace-raise',[rect(34,39,40,48),[(32,27),(41,27),(41,34),(36,37),(34,34)]],ground=36,tiny=3)
clean('mace-down',[rect(33,4,40,5)],ground=15,tiny=3)
clean('drummer-idle',[[(14,26),(20,26),(23,29),(25,31),(18,31)]],tiny=3)
clean('drummer-turn',[rect(5,37,8,41),rect(23,39,26,46)],ground=43,tiny=2)
clean('drummer-front',[rect(3,38,5,45),rect(6,39,7,43),rect(24,43,26,47)],ground=43,tiny=2)
clean('drummer-fallen',[rect(18,13,31,16)],ground=12,tiny=3)
clean('reach-idle',[],ground=33,tiny=3)
clean('reach-windup',[rect(14,32,18,37),rect(26,42,33,50)],ground=39,tiny=3)
clean('reach-extend',[rect(0,29,5,34)],ground=31,tiny=2)
clean('reach-fallen',[rect(48,15,62,17)],ground=13,tiny=2)
# Real white hit stars left untouched. The blue/cream floor at their feet is
# unrelated to the impact; only this lower strip is cleaned.
clean('reach-stagger',[],ground=35,tiny=2)
clean('wallguard-idle',[[(0,0),(24,0),(24,8),(20,8),(17,5),(10,5),(6,9),(0,9)],rect(7,41,12,43)],ground=49,tiny=2)
clean('wallguard-wind',[rect(7,43,9,47)],ground=40,tiny=3)
clean('wallguard-extend',[rect(14,35,19,38)],ground=34,tiny=3)
clean('wallguard-fallen',[rect(0,24,7,31),rect(22,20,28,25)],ground=20,tiny=2)
clean('finalguard-idle',[rect(3,38,6,42)],ground=35,tiny=3)
clean('finalguard-down',[rect(0,13,3,14),rect(12,12,17,13)],ground=16,tiny=2)
clean('boar-left',[rect(0,26,3,28),rect(31,26,40,29),rect(12,27,19,29),rect(24,26,28,29)],ground=26,tiny=3)
clean('boar-right',[rect(8,26,15,29),rect(39,26,45,29)],ground=23,tiny=3)
clean('boar-fallen',[rect(0,22,51,25)],ground=20,tiny=3)
clean('darkboar-a',[rect(32,32,43,36),rect(24,30,27,34)],ground=28,tiny=3)
clean('darkboar-b',[rect(11,31,20,37),rect(29,31,34,37)],ground=29,tiny=3)
clean('tanboar-a',[],ground=28,tiny=2)
clean('tanboar-b',[],ground=24,tiny=2)
clean('tanboar-down',[rect(32,17,35,22)],tiny=3)
# Source silhouettes of Sia's original cels. Clear the background wedge
# between legs and stray source rocks around her sword and boots.
def trim_rows(n,start,rows):
 q=load(n);m=q[:,:,3]>0
 for y,ranges in enumerate(rows,start):
  allowed=np.zeros(m.shape[1],bool)
  for l,r in ranges:allowed[l:r+1]=1
  m[y]&=allowed
 q[:,:,3]=m*255;store(n,q)
trim_rows('sia-cast-water',40,[
 [(8,12),(18,24),(26,34)],[(8,11),(20,24),(27,34)],[(8,12),(20,24),(27,34)],[(8,12),(20,24),(28,34)],[(8,12),(20,24),(28,34)],[(7,11),(20,24),(28,34)],[(7,11),(20,24),(28,34)],[(7,11),(20,24),(29,34)],[(7,11),(20,24),(29,34)],[(7,11),(21,24),(30,31)],[]])
q=np.array(Image.open(A/'sia-cast-water.png'));m=q[:,:,3]>0
# dark backdrop strip behind body: keep its black outline and source blue sleeve;
# remove only dull green/brown or grey-blue outside the body.
r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);yy,xx=np.indices(m.shape)
m &= ~((yy>=20)&(yy<=39)&(xx<11)&(q[:,:,:3].max(-1)>72)&(b-r<25)&(g-r<25))
q[:,:,3]=m*255;store('sia-cast-water',q)
trim_rows('sia-victory',40,[
 [(4,7),(10,16),(22,27)],[(3,7),(10,16),(21,28)],[(3,7),(10,16),(21,29)],[(3,7),(10,16),(21,29)],[(3,7),(10,16),(21,29)],[(3,7),(9,15),(21,29)],[(3,7),(9,15),(21,29)],[(3,6),(8,14),(21,29)],[(4,5),(8,14),(21,29)],[(4,4),(10,12),(22,27)],[]])
clean('sia-idle-alt',[rect(0,41,4,45),rect(25,39,29,44)],ground=41,tiny=2)
clean('sia-climb-top-a',[],sky=rect(0,0,6,37),tiny=2)
clean('sia-climb-top-b',[],sky=rect(17,17,25,30),tiny=2)
clean('sia-climb-top-c',[],sky=rect(0,0,4,42),tiny=2)
# Native gem rim is dark green/black, not the captured rectangular streak.
q=load('hud-gem'); q[0,:,3]=0; q[1,:9,3]=0;q[1,19:,3]=0
q[2,:9,3]=0;q[2,19:,3]=0;q[21,:14,3]=0;q[21,15:,3]=0
for y,l,r in [(8,4,25),(10,3,25),(11,4,24),(12,5,23),(13,7,23),(15,8,21),(17,10,19),(19,12,17),(20,13,16)]:
 q[y,:l,3]=0;q[y,r+1:,3]=0
store('hud-gem',q)
# A single original font: trace surviving glyphs. Double digits are built
# from the same real source glyphs, rather than duplicated backdrop patches.
def source(t,box):
 a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(P.parent/'reference/videoplayback.mp4'),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(160,240,3)
 x,y,X,Y=box;return a[y:Y,x:X].copy()
def span(q,rows,start=0,holes=()):
 m=np.zeros(q.shape[:2],bool)
 for i,(l,r) in enumerate(rows,start):m[i,l:r+1]=1
 for y,x in holes:m[y,x]=0
 return m
def glyph_source(t,rows,holes=()):
 q=source(t,(121,27,143,46));m=span(q,rows,2,holes);return np.dstack([q,m.astype(np.uint8)*255])
# Each span follows the black outline in a clear source frame. Source glyph
# counter values from the provided footage; their native pixel size is retained.
G={}
G[1]=glyph_source(235,[(5,7),(4,8),(3,8),(2,7),(1,7),(1,7),(2,7),(3,6),(3,6),(3,6),(2,6),(2,6),(2,6),(2,6),(3,5)])
G[5]=glyph_source(235,[(12,15),(11,16),(11,16),(11,16),(11,16),(10,15),(10,16),(10,16),(10,16),(11,16),(9,16),(9,16),(9,15),(10,15),(11,12)])
G[6]=glyph_source(283,[(15,15),(14,16),(13,16),(12,16),(11,14),(10,14),(10,16),(9,17),(9,17),(9,17),(9,17),(9,17),(9,17),(10,16),(12,14)])
G[7]=glyph_source(297,[(14,15),(11,16),(10,16),(9,17),(9,16),(9,15),(10,14),(12,15),(12,17),(12,17),(12,16),(11,14),(10,15),(11,14),(12,13)])
G[8]=glyph_source(309,[(12,14),(11,15),(10,16),(10,17),(10,17),(11,16),(10,15),(9,17),(10,17),(10,17),(10,17),(10,17),(10,17),(11,16),(12,15)])
G[9]=glyph_source(315.7,[(12,14),(11,15),(10,16),(10,16),(10,17),(10,17),(10,17),(10,17),(11,17),(12,16),(13,15),(13,15),(11,14),(10,13),(11,12)])
G[0]=glyph_source(327,[(13,14),(12,15),(11,15),(10,16),(10,16),(10,16),(10,16),(10,16),(10,16),(10,16),(10,16),(10,16),(11,16),(11,15),(12,15)],[(8,13),(9,13),(10,13),(11,13)])
# The existing early 2/3/4 glyphs retain correct source interior and outline.
for n,name in [(2,'hud-two'),(3,'hud-3'),(4,'hud-4')]:
 q=load(name);m=q[:,:,3]>0;r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0)
 # Explicit cyan fringe only: this lettering has no cyan foreground.
 m &= ~((b>r+12)&(g>r+5));q[:,:,3]=m*255;G[n]=q
# Normalize glyphs to same actual 15px cap height by clipping transparent
# border, not resizing. Preserve width, pixel colors and interiors.
for n,q in list(G.items()):
 im=Image.fromarray(q);bbox=im.getchannel('A').getbbox();G[n]=im.crop(bbox)
for n in range(1,23):
 name='hud-one' if n==1 else 'hud-two' if n==2 else f'hud-{n}'
 old=load(name);h,w=old.shape[:2];im=Image.new('RGBA',(w,h))
 digits=[int(d) for d in str(n)];x=1
 if n<10:
  a=G[n];x=max(0,(w-a.width)//2);im.paste(a,(x,max(0,2 if h>=18 else 1)),a)
 else:
  for i,d in enumerate(digits):
   a=G[d];x=1 if i==0 else 9
   im.paste(a,(x,2),a)
 store(name,np.array(im))
# Meter silhouette, traced against both source full and depleted frames.
# Unlike the old broad polygon, no background stone or opaque rectangle.
meter=[(23,24),(20,28),(18,29),(17,30),(10,35),(9,36),(8,37),(8,38),(7,39),(4,40),(3,41),(2,41),(2,42),(1,42),(1,42),(1,42),(2,41),(3,40),(4,39),(5,38),(6,37),(7,36),(8,34),(10,32),(13,30)]
for n in ['energy-full','energy-part']:
 q=load(n);m=span(q,meter,1);q[:,:,3]=np.where(m,q[:,:,3],0);store(n,q)
# Use the actual unobscured source heart at 133.0, including the dark rim;
# the earlier crop clipped its left contour and retained cloud-colored edge.
q=source(133,(211,137,240,160))
# Dark rim traced individually above the lobes, then the continuous heart.
heart=[(5,18),(5,18),(4,19),(4,19),(3,20),(3,20),(3,20),(3,20),(3,20),(3,20),(4,19),(4,19),(5,18),(5,18),(6,17),(8,16),(9,15),(10,14),(11,13),(12,13)]
m=span(q,heart,2)
m[2]=False;m[2,6:10]=True;m[2,14:18]=True
m[3]=False;m[3,5:11]=True;m[3,13:19]=True
store('heart-hud',np.dstack([q,m.astype(np.uint8)*255]))
(P/'qa'/'edge-cleanup-v17.json').write_text(json.dumps(changes,indent=2))
print('changed assets',sum(bool(v['removed'] or v['added'] or v['retained_rgb_changed']) for v in changes.values()),'removed',sum(v['removed'] for v in changes.values()),'added',sum(v['added'] for v in changes.values()))
# Dialogue overlays: remove color contamination only in the letter zone,
# and explicitly blank verified empty portions of the original pages.
# The portrait panel and button glyphs remain untouched. Preserve real
# white letters, original dark outlines, and punctuation.
for n in sorted(p.stem for p in BASE.glob('*tutorial-*.png')):
 q=load(n);m=q[:,:,3]>0;r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);yy,xx=np.indices(m.shape)
 if n=='companion-tutorial-1':
  continue # actual three dots and separate owl portrait
 letter=(xx>=65)&(yy>=101)
 # Isolate visibly colored scene remnants, not neutral glyph pixels.
 # No general deletion of white, as all lettering is real white.
 color=((b-r>24)&(g-r>12))|((r-b>40)&(g-b>24))|((r-g>35)&(r-b>32))
 m &= ~(letter&color)
 # Explicitly observed empty areas, not inferred word boxes.
 if n in ('magic-tutorial-2','magic-tutorial-3','magic-tutorial-4'):
  m[119:,112:]=False
 if n=='magic-tutorial-1':m[136:,128:]=False
 if n=='tiptoe-tutorial-2':m[119:,65:]=False
 if n=='tutorial-4':m[119:,65:]=False
 # Tiny isolated speckles outside letters confirmed as source backdrop.
 noise={'checkpoint-tutorial-0':[(159,138)],'checkpoint-tutorial-1':[(159,134)],
        'companion-tutorial-0':[(184,101),(185,101),(186,101)],
        'tiptoe-tutorial-0':[(197,141),(193,142),(194,142)],
        'tiptoe-tutorial-1':[(162,147),(163,147),(164,147),(166,147)]}
 for x,y in noise.get(n,[]):m[y,x]=False
 q[:,:,3]=m*255;store(n,q)
(P/'qa'/'edge-cleanup-v17.json').write_text(json.dumps(changes,indent=2))
