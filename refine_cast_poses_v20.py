"""Two source casting preparation/release cels, native pivots. Source
visible pixels, manually constrained to the exact character silhouette."""
from pathlib import Path
import subprocess
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
P=Path(__file__).parent;R=P/'qa/water-v20';A=P/'assets'
def frame(t):
 data=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(P.parent/'reference/videoplayback.mp4'),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'])
 return np.frombuffer(data,np.uint8).reshape(160,240,3)
spec=[('sia-cast-prepare',256.8,[(14,15),(15,12),(18,11),(22,10),(27,11),(30,14),(30,21),(32,24),(33,29),(35,33),(35,35),(37,36),(38,38),(35,39),(36,44),(38,47),(38,52),(35,53),(33,48),(33,44),(31,40),(29,40),(28,44),(29,47),(31,50),(32,52),(26,53),(23,50),(23,45),(21,42),(20,39),(18,40),(17,44),(18,47),(16,50),(14,52),(11,53),(10,51),(13,48),(13,44),(14,40),(14,36),(15,32),(13,28),(11,29),(8,27),(8,24),(10,23),(14,23),(15,21)]),
 ('sia-cast-gesture',257.0,[(16,13),(19,11),(22,10),(27,11),(30,13),(32,16),(32,23),(34,27),(34,30),(36,34),(37,36),(38,38),(35,39),(37,44),(38,49),(38,52),(35,53),(34,49),(33,44),(31,40),(29,40),(29,44),(29,47),(31,50),(32,52),(26,53),(23,50),(23,45),(21,42),(20,39),(18,40),(17,44),(18,47),(16,50),(14,52),(11,53),(10,51),(13,48),(13,44),(14,40),(14,36),(15,31),(15,27),(12,26),(10,25),(8,25),(6,23),(5,21),(5,19),(7,17),(10,17),(12,19),(13,22),(15,23),(16,21)])]
o=Image.new('RGB',(480,260),'#587886');d=ImageDraw.Draw(o)
for k,(n,t,poly) in enumerate(spec):
 src=frame(t);rgb=src[56:112,61:103];mask=Image.new('L',(42,56));ImageDraw.Draw(mask).polygon(poly,fill=255)
 m=np.array(mask)>0;r,g,b=np.moveaxis(rgb.astype(int),-1,0);yy,xx=np.indices(m.shape)
 # Source dim sky blue grey, only physically outside the actor opaque
 # shape, remove its low-contrast edge; preserve black outlines.
 sky=(g-r>4)&(b-g>3)&(b<108)&(r>25)
 for _ in range(2):m &= ~(m&~ndi.binary_erosion(m,np.ones((3,3)))&sky&(yy<43))
 terrain=(r>55)&(g>55)&(g-b>15)&(r-g<35)
 m &= ~(terrain&(yy>=43)&(xx<32))
 # Ground visible precisely between boots is not part of body.
 m[43:53,19:22]=False
 q=Image.fromarray(np.dstack([rgb,m.astype(np.uint8)*255]));q.save(A/f'{n}.png');z=q.resize((168,224),0);x=k*240;d.text((x+1,3),n,fill='white');o.paste(z,(x+4,25),z)
o.save(R/'cast-poses.png')
