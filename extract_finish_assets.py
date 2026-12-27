from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'finish-frames';A=P/'assets'
a=np.load(R/'allframes.npy',mmap_mode='r')
def frame(t):return a[round((t-355)*30)]
def crop_pose(name,t,box,pts=None,mode='actor'):
 q=Image.fromarray(frame(t)).convert('RGBA')
 if pts:
  m=Image.new('L',q.size);ImageDraw.Draw(m).polygon(pts,fill=255);q.putalpha(m)
 q=np.array(q.crop(box));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);mask=q[:,:,3]>0
 if mode=='tree':
  mask &= ((g>b+5)|(r>b+8)|(q[:,:,:3].max(-1)<75))
  mask[54:]=False
  mask[49:] &= ~((r[49:]>130)&(g[49:]>120)&(b[49:]<155))

 else:
  mask &= ~((b-r>=18)&(g-r>=8)&(b-g>=3)&(b>105))
  yy=np.arange(q.shape[0])[:,None]
  if name.startswith('darkboar') or name=='sia-victory':
   mask &= ~((yy>=q.shape[0]-8)&(r>145)&(g>120)&(b<140)&(r-g<65))
 # Remove sky residue while retaining outline and source dark/light shapes.
 lab,n=ndimage.label(mask,np.ones((3,3)));cnt=np.bincount(lab.ravel());cnt[0]=0;mask &= cnt[lab]>=2
 q[:,:,3]=mask*255;Image.fromarray(q).save(A/f'{name}.png')
# Actual source conifer canopy and trunk anchored independently of camera.
for i,(t,l,r) in enumerate([(355,158,200),(355.17,140,183),(355.33,116,159)]):
 crop_pose(f'final-tree-{i}',t,(l,43,r,100),mode='tree')
# Distinct source dark boar character (not merely recolouring tan boar).
crop_pose('darkboar-a',359.5,(99,65,155,102),[(109,69),(111,66),(116,68),(119,66),(126,68),(132,69),(139,69),(146,72),(152,72),(154,75),(150,77),(145,76),(146,81),(143,88),(143,97),(140,101),(136,97),(135,92),(128,92),(126,100),(121,100),(120,94),(118,92),(115,89),(111,90),(107,92),(102,93),(100,90),(104,85),(105,81),(108,77)])
crop_pose('darkboar-b',360.5,(17,65,67,103),[(20,72),(23,68),(26,70),(30,67),(34,69),(39,68),(45,70),(49,72),(54,74),(57,77),(63,76),(64,74),(66,77),(66,81),(62,83),(58,82),(55,87),(52,93),(48,98),(45,102),(40,100),(39,92),(35,92),(33,99),(29,102),(25,99),(25,92),(22,91),(19,90),(18,84)])
# Source white impact flash, isolated actual silhouette at t360.0.
q=frame(360)[64:104,80:132];mask=q.min(-1)>205
lab,n=ndimage.label(mask,np.ones((3,3)));ct=np.bincount(lab.ravel());ct[0]=0;mask&=ct[lab]>=4
Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/'darkboar-flash.png')
# Source victory pose, original hero lifts fist before results.
crop_pose('sia-victory',365.5,(133,57,164,108),[(153,58),(157,58),(159,62),(158,67),(160,70),(159,77),(157,79),(158,83),(157,89),(159,97),(163,104),(162,106),(155,106),(150,103),(149,99),(147,102),(144,106),(138,107),(135,103),(137,96),(138,91),(135,94),(133,101),(132,97),(134,89),(136,84),(136,80),(139,75),(139,70),(142,66),(148,64),(153,65)],mode='actor')
# HUD gem 22 actual source numeric glyph; clean transparent alpha.
q=frame(358.5)[27:46,121:143];v=q.astype(int);white=(q.min(-1)>140)&(v[:,:,0]>=v[:,:,2]-8);dark=q.max(-1)<132
mask=ndimage.binary_fill_holes(white|(dark&ndimage.binary_dilation(white,iterations=2)));lab,n=ndimage.label(mask);cnt=np.bincount(lab.ravel());cnt[0]=0;mask&=cnt[lab]>=8;mask[:,18:]=False
Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/'hud-22.png')
# Results screen from the user's final frames, black backdrop. Remove only
# recorder banner, avatar and the observed numeric value bounding boxes.
# Hero and labels/icons are original source art. Preserve authentic pixels
# beneath the values; no capture-software element retained.
im=frame(367.0).copy();im[:14]=0;im[14:34,205:]=0
# Digits source sample positions (x,y,w,h) 8x15; input crop by actual source.
# Use original source 0,2,3,5. Missing digits from the actual in-game HUD
# numerals are reduced to comparable cream strokes, not arbitrary font.
boxes={0:(128,21,137,37),2:(64,53,72,69),3:(137,21,145,37),5:(161,21,169,37)}
glyph=[]
for d in range(10):
 if d in boxes:
  x,y,X,Y=boxes[d];g=frame(367.0)[y:Y,x:X];mask=g.max(-1)>75
  # force pure source-white/cream with black background, retain raster
  rgb=np.where(mask[:,:,None],g,0)
 else:
  # Source results only reveal digits 0, 2, 3, 5. The other
  # numeric values need legible hand-traced companion forms matching
  # the observed narrow white strokes rather than a damaged HUD mask.
  strokes={
   1:[[(1,3),(4,1),(3,13)],[(1,13),(5,13)]],
   4:[[(4,1),(1,8),(6,8)],[(5,1),(4,13)]],
   6:[[(6,2),(4,1),(2,3),(1,6),(1,11),(3,13),(5,13),(6,11),(6,8),(4,7),(1,8)]],
   7:[[(1,1),(6,1),(4,5),(3,9),(2,13)]],
   8:[[(3,1),(5,1),(6,3),(5,5),(2,7),(1,9),(1,11),(3,13),(5,13),(6,11),(6,9),(5,7),(2,5),(1,3),(3,1)]],
   9:[[(5,7),(2,7),(1,5),(2,2),(4,1),(6,2),(6,7),(5,10),(3,13)]]
  }
  g=Image.new('RGB',(8,16),'black');gd=ImageDraw.Draw(g)
  for line in strokes[d]:gd.line(line,fill=(245,239,222),width=1)
  rgb=np.asarray(g)
 # compact 10x16 source glyph canvas, left aligned.
 z=np.zeros((16,10,3),np.uint8);h,w=rgb.shape[:2];z[:min(16,h),:min(10,w)]=rgb[:16,:10];glyph.append(z)
# Source dynamic values occupy the following areas, avoid adjacent
# Sia portrait pixels by narrow actual rectangles.
for x,y,X,Y in [(128,20,145,37),(151,20,169,37),(64,53,82,69),(64,93,82,109),(151,53,169,69),(151,93,169,109),(168,125,185,143)]:
 im[y:Y,x:X]=0
Image.fromarray(im).save(A/'results-clean.png')
# Raw native RGB555 values, implemented as real Mode3 screen + draw digits.
def rgb555(rgb):
 q=np.asarray(rgb).astype(np.uint16);return ((q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)).astype('<u2')
(P/'menu_data'/'results_base.bin').write_bytes(rgb555(im).tobytes())
(P/'menu_data'/'results_digits.bin').write_bytes(b''.join(rgb555(z).tobytes() for z in glyph))
preview=Image.new('RGB',(960,440),'#547a92');d=ImageDraw.Draw(preview)
for i,n in enumerate(['final-tree-0','final-tree-1','final-tree-2','darkboar-a','darkboar-b','darkboar-flash','sia-victory','hud-22']):
 q=Image.open(A/f'{n}.png');box=q.getbbox()
 if box:q=q.crop(box)
 q=q.resize((q.width*3,q.height*3),0);x=i%4*240;y=i//4*220;d.text((x+4,y+2),n,fill='white');preview.paste(q,(x+4,y+20),q)
preview.save(R/'asset-preview.png')
