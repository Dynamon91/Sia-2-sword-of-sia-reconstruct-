"""User-supplied source dialogue, gem digit, energy HUD, heart and energy
pickup, charge orb and impact. Keep source genuine white dialogue/spell
pixels; all transparent alpha regions exclude recorder and background."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,subprocess
P=Path(__file__).parent;R=P/'energy-frames';A=P/'assets';src=P.parent/'reference/videoplayback.mp4'
a=np.load(R/'frames.npy')
def f(t):return a[round(t*30)-4530]
def source(t):
 if t>=151:return f(t)
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(src),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(160,240,3)
def crop_mask(name,frame,box,polygon=None,kind=None):
 x,y,X,Y=box;q=frame[y:Y,x:X];m=np.ones(q.shape[:2],bool)
 if polygon is not None:
  im=Image.new('L',(X-x,Y-y));ImageDraw.Draw(im).polygon([(xx-x,yy-y)for xx,yy in polygon],fill=255);m=np.array(im)>0
 if kind:
  r,g,b=np.moveaxis(q.astype(int),-1,0)
  if kind=='whiteglow':m&=(r>130)&(r>g-18)&(r>b-22)
  elif kind=='blue':m&=((b>r+22)&(g>r+12)&(b>g+3))|(q.max(axis=-1)<80)|(q.min(axis=-1)>185)
  elif kind=='red':m&=((r>g+25)&(r>b+25))|(q.max(axis=-1)<80)|(q.min(axis=-1)>185)
 lab,n=ndimage.label(m);cnt=np.bincount(lab.flatten());cnt[0]=0;m&=cnt[lab]>=2
 Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/f'{name}.png')
# Source tutorial pages, unchanged portrait. White glyph core + source black
# outline differ from the stable same-camera 154.5 dialogue-free frame.
ref=f(154.5).astype(int);pages=[151.7,152.0,153.1,153.5,154.0]
for i,t in enumerate(pages):
 q=f(t);d=np.max(abs(q.astype(int)-ref),axis=-1)
 m=np.zeros((160,240),bool);m[101:160,0:64]=True
 # The three source text rows (opaque source pixels only). A stable
 # reference makes it possible to remove the original stage behind text.
 white=(q.min(axis=-1)>148)&(d>26)
 white[:102]=False;white[:,:70]=False;white[150:]=False
 if i==4:white[118:]=False
 ink=(q.max(axis=-1)<115)&ndimage.binary_dilation(white,iterations=1)&(d>18)
 text=ndimage.binary_dilation(white,iterations=1)&(d>30)
 text|=white|ink
 text=ndimage.binary_fill_holes(text)
 # Restore light source glyph pixels bounded by the changed dark outline.
 text|=(q.min(axis=-1)>155)&ndimage.binary_dilation(ink,iterations=1)
 text[:101]=False;text[:,:65]=False;text[150:]=False
 lab,n=ndimage.label(text);cnt=np.bincount(lab.flatten());cnt[0]=0;text&=cnt[lab]>=2
 m|=text
 Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/f'tutorial-{i}.png')
# Five-stone meter (actual HUD after energy pickup) and depleted center.
meterpoly=[(6,140),(8,136),(13,135),(14,137),(17,133),(21,132),(23,134),(27,132),(32,133),(34,136),(38,136),(42,140),(46,142),(46,150),(43,154),(36,156),(16,157),(8,153),(5,148)]
crop_mask('energy-full',f(156.6),(4,131,48,158),meterpoly)
crop_mask('energy-part',f(164.5),(4,131,48,158),meterpoly)
# Source heart HUD visible in earlier gameplay (actual red heart outline).
h=source(132.3)
crop_mask('heart-hud',h,(211,137,240,160),[(218,139),(223,139),(225,141),(228,139),(233,139),(237,142),(237,147),(233,153),(226,159),(219,153),(215,147),(215,142)],'red')
# Preserve only the source red heart and its one-pixel observed rim;
# reject the adjacent cloud fragment (unrelated bright white pixels).
q=np.array(Image.open(A/'heart-hud.png'));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);red=(r>g+25)&(r>b+25)&(q[:,:,3]>0)
rim=ndimage.binary_dilation(red,iterations=1);q[~rim,3]=0;Image.fromarray(q).save(A/'heart-hud.png')
h=source(131.8)
crop_mask('heart-pickup',h,(90,31,109,51),[(95,35),(98,35),(100,37),(103,35),(107,37),(107,41),(104,45),(100,48),(95,44),(93,40),(93,37)],'red')
h=source(132.3)
crop_mask('blue-pickup',h,(82,40,98,61),[(87,49),(89,46),(93,46),(96,49),(96,54),(93,57),(87,57),(84,54),(84,51)],'blue')
# Actual source small charge ball, full projectile and pink impact.
crop_mask('orb-small',f(155.5),(86,75,97,88),[(88,79),(92,77),(95,79),(96,82),(94,85),(91,86),(87,83)],'whiteglow')
crop_mask('orb-large',f(156.6),(117,72,137,91),[(122,75),(129,74),(133,77),(135,82),(132,87),(126,90),(121,87),(118,82)],'whiteglow')
crop_mask('orb-hit',f(157.4),(184,109,205,141),[(187,116),(193,113),(195,117),(199,112),(201,117),(198,124),(203,130),(201,137),(195,139),(190,135),(188,129),(185,124)],'whiteglow')
# Source eighth gem counter.
crop_mask('hud-8',f(157.4),(128,27,141,46),[(132,29),(136,29),(138,31),(137,35),(138,38),(137,43),(134,44),(130,42),(130,38),(131,35),(130,32)])
# Actual source UI preview on contrasting background, all glyphs still source.
out=Image.new('RGB',(960,344),'#52778e')
for i in range(5):
 q=Image.open(A/f'tutorial-{i}.png');out.paste(q,((i%3)*240,(i//3)*160),q)
for i,n in enumerate(['energy-full','energy-part','heart-hud','heart-pickup','blue-pickup','orb-small','orb-large','orb-hit','hud-8']):
 q=Image.open(A/f'{n}.png');q=q.resize((q.width*2,q.height*2),0);x=720+(i%2)*110;y=(i//2)*64
 out.paste(q,(x,y),q)
out.save(A/'energy-ui-preview.png')
