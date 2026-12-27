"""Capture source drummer, tiptoe motion, lever states, gate and three tutorial pages."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'summit-frames';A=P/'assets';a=np.load(R/'frames.npy')
def f(t):return a[round((t-208)*30)]
def pose(n,t,box,poly,sky=True):
 q=Image.fromarray(f(t)).convert('RGBA');m=Image.new('L',q.size);ImageDraw.Draw(m).polygon(poly,fill=255);q.putalpha(m);q=np.array(q.crop(box));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0);mask=q[:,:,3]>0
 if sky:mask &= ~((r>=48)&(g-r>=10)&(b-g>=3)&(b-g<=47)&(b-r>=20)&(g-r<=65)&(b>98))
 lab,k=ndimage.label(mask);cnt=np.bincount(lab.flatten());cnt[0]=0;mask &= cnt[lab]>=2;q[:,:,3]=mask*255
 Image.fromarray(q).save(A/f'{n}.png')
# Source facing-right drummer at 212, isolated outline from clear sky.
pose('drummer-turn',212,(116,79,148,126),[(131,81),(137,80),(142,82),(141,89),(138,91),(138,95),(140,99),(146,102),(146,107),(141,109),(137,106),(137,111),(140,119),(139,124),(132,125),(128,121),(123,124),(121,122),(121,115),(124,109),(120,107),(120,104),(117,101),(118,97),(122,93),(128,91),(130,87)])
# Source drummer at his drums (body visible; legs overlap drum, use source turn
# pose for actual standing and contact. Separate overhead body sprite omitted.)
pose('drummer-idle',211.5,(175,40,201,72),[(182,41),(193,40),(196,45),(196,54),(191,58),(190,62),(194,68),(196,70),(192,71),(187,66),(185,69),(182,70),(178,65),(180,58),(179,50)])
pose('drummer-front',214.2,(101,59,128,107),[(111,60),(120,60),(123,64),(122,70),(120,72),(124,75),(126,81),(126,88),(123,94),(125,99),(125,104),(120,106),(116,102),(115,94),(112,96),(111,104),(106,105),(104,102),(106,94),(105,89),(104,82),(102,78),(103,73),(108,69),(109,64)])
# Source fallen drummer after 215.5 sword sequence. Crop only corpse; exclude barrel.
pose('drummer-fallen',215.5,(0,88,64,108),[(1,100),(5,96),(17,97),(28,96),(33,99),(40,94),(49,94),(57,92),(63,94),(62,100),(55,103),(44,104),(34,103),(25,105),(12,104),(2,105)],False)
# Original tiptoe two distinct silhouettes from 225 and 225.5, exact pixels.
pose('sia-tiptoe-a',225,(45,103,103,151),[(88,104),(90,105),(89,109),(85,112),(83,116),(89,119),(91,125),(97,128),(101,131),(101,136),(97,137),(91,132),(87,129),(83,126),(82,135),(80,142),(78,149),(73,150),(70,147),(72,140),(70,137),(66,139),(62,144),(55,145),(48,145),(46,142),(52,139),(59,138),(65,135),(67,130),(65,127),(63,124),(62,120),(61,117),(62,112),(66,108),(72,108),(77,111),(81,108)])
pose('sia-tiptoe-b',225.5,(34,103,92,151),[(52,105),(56,106),(60,110),(59,113),(64,115),(68,119),(70,126),(75,125),(82,126),(89,129),(90,131),(87,136),(84,136),(80,132),(76,130),(72,135),(69,140),(68,149),(62,150),(60,147),(61,141),(58,138),(53,140),(48,144),(42,146),(35,146),(34,144),(39,141),(48,138),(53,134),(55,129),(54,125),(49,126),(45,124),(45,119),(48,117),(48,111)])
# Actual switch states from source 214 and 216.5. Both exact 36x42 bounds.
pose('summit-lever-down',214.2,(160,57,196,99),[(164,74),(166,71),(173,70),(178,72),(178,75),(184,79),(192,86),(193,89),(191,90),(182,83),(177,79),(177,88),(181,92),(182,97),(162,97),(161,94),(165,91),(165,82),(163,78)])
pose('summit-lever-up',216.5,(133,57,169,99),[(138,76),(142,71),(149,70),(154,72),(159,65),(165,59),(167,59),(167,62),(160,68),(153,75),(153,84),(155,90),(160,94),(157,97),(137,97),(135,94),(140,91),(140,82),(138,79)])
# Wooden vertical gate, original source, excludes adjacent overhang/sky.
pose('summit-gate',212.5,(134,18,158,83),[(138,22),(142,19),(153,20),(155,26),(156,44),(155,60),(152,70),(151,79),(147,81),(142,80),(141,76),(137,70),(136,60),(138,45),(137,33)],False)
# Direct source portrait and original text. Compare to clean exposure in 209.9
# shifted six pixels to align the unmoving terrain before Sia moves onward.
clean=f(209.9);ref=np.zeros_like(clean);ref[:,6:]=clean[:,:-6];ref[:,:6]=clean[:,:6]
# Segmentation restricted to actual line boxes, plus adjacent dark glyph edge.
for i,t in enumerate([208.5,209.4,209.7]):
 q=f(t);delta=np.max(abs(q.astype(int)-ref.astype(int)),axis=-1);mask=np.zeros((160,240),bool);mask[101:160,:64]=True
 # Real source glyph white and cream, not light footage sky. Black border retained.
 white=(q.min(axis=-1)>155)&(delta>20);white[:101]=False;white[:,:70]=False;white[150:]=False
 dark=(q.max(axis=-1)<125)&ndimage.binary_dilation(white,iterations=1)
 text=ndimage.binary_closing(white|dark);text=ndimage.binary_fill_holes(text);text|=white|dark
 text[:101]=False;text[:,:70]=False;text[150:]=False;mask|=text
 if i==2:mask[119:,65:]=False
 Image.fromarray(np.dstack([q,mask.astype(np.uint8)*255])).save(A/f'tiptoe-tutorial-{i}.png')
