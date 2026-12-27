"""Remove specific background fragments verified against the source crops;
restore the original separately visible hit star. Alpha only, same pivots."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json
P=Path(__file__).parent;A=P/'assets';R=P/'qa/water-v20';report={}
def edit(n,fn):
 old=np.array(Image.open(R/f'{n}-before.png' if (R/f'{n}-before.png').exists() else A/f'{n}.png'));q=old.copy();m=q[:,:,3]>0
 fn(m,q[:,:,:3].astype(int));q[:,:,3]=m*255
 assert np.array_equal(old[:,:,:3],q[:,:,:3])
 Image.fromarray(old).save(R/f'{n}-before.png');Image.fromarray(q).save(A/f'{n}.png')
 report[n]=dict(removed=int(((old[:,:,3]>0)&~m).sum()),restored=int(((old[:,:,3]==0)&m).sum()))
def idle(m,rgb):
 # Detached tree fronds above/left of the actual ponytail.
 m[:2]=False;m[2,:10]=False;m[7:9,:8]=False;m[12:14,:8]=False
 # Same camera source reveals yellow rock through bent arm and
 # grey/olive terrain between legs, not clothing or skin.
 for y,l,r in [(20,14,14),(21,13,16),(22,13,17),(23,13,18),(24,13,17),(25,13,16),(26,14,15),(33,21,21),(34,20,21),(35,20,21),(36,19,21),(37,19,21),(38,19,20),(39,19,19),(43,18,19),(44,18,19),(45,18,18)]:
  m[y,l:r+1]=False
 # Pale background islands immediately outside sword and skirt.
 m[44,:8]=False;m[39,8:10]=False;m[40,8:10]=False
 m[29:32,29:31]=False
 for y,x0,x1 in [(41,10,11),(42,10,11),(41,29,30),(42,29,30),(43,29,30)]:
  m[y,x0:x1+1]=False
def wall(m,rgb):
 # Motion arc and bright sky above the helmet; the black helmet contour
 # starts around rows 7-10. Genuine grey shoulders and hand stay intact.
 m[:7]=False
 for y,l,r in [(7,10,11),(7,14,20),(8,9,9),(8,15,20),(9,17,20),(10,19,20),(11,19,20),(12,19,20),(13,19,20),(14,19,20)]:
  m[y,l:r+1]=False
 # Bright source sky to the left of the hip and between legs, preserve
 # neutral white boot/armour and the original black outline.
 for y,l,r in [(30,10,11),(31,12,12),(32,12,13),(33,12,13),(34,12,13),(38,17,18),(39,16,18),(40,16,18),(41,16,17),(42,17,17),(43,17,18),(44,17,18),(45,16,18)]:
  m[y,l:r+1]=False
 r,g,b=np.moveaxis(rgb,-1,0);yy,xx=np.indices(m.shape)
 terrain=(r>105)&(g>95)&(g-b>17)&(r-g<42)
 m &= ~(terrain&(yy>=46)&((xx<13)|(xx>23)|(xx>=16)&(xx<=18)))
def flash(m,rgb):
 # Source white silhouette and genuine black-rimmed stars retained.
 # The second little star at the top right was omitted by v0.19.
 for y,l,r in [(2,35,35),(3,34,36),(4,32,36),(5,31,38),(6,32,38),(7,32,37),(8,32,36),(9,32,36),(10,35,36)]:
  m[y,l:r+1]=True
 r,g,b=np.moveaxis(rgb,-1,0);yy,xx=np.indices(m.shape)
 # Source olive terrain visible between the flashed legs and below.
 terrain=(r>=95)&(g>=90)&(g-b>18)&(r-g<42)&(b<170)
 m &= ~(terrain&(yy>=35));m[45]=False
 # Source sky showing through thin interior gaps, not white flash.
 for y,l,r in [(32,18,19),(33,18,19),(34,18,19),(35,18,19),(36,18,19),(37,18,19),(38,18,19),(39,18,19)]:
  m[y,l:r+1]&=~((rgb[y,l:r+1].max(-1)<160)&(rgb[y,l:r+1].min(-1)>40))
for n,fn in [('sia-idle',idle),('wallguard-idle',wall),('guard-flash',flash)]:edit(n,fn)
o=Image.new('RGB',(720,3*245),'#587886');d=ImageDraw.Draw(o)
for k,n in enumerate(report):
 y=k*245;d.text((8,y+5),n,fill='white')
 for j,f in enumerate([R/f'{n}-before.png',A/f'{n}.png']):
  q=Image.open(f);q=q.resize((q.width*4,q.height*4),0);o.paste(q,(j*360+15,y+25),q)
o.save(R/'actor-comparison.png');(R/'actor-report.json').write_text(json.dumps(report,indent=2));print(report)
