"""Trace opaque source sprite silhouettes; retain recorded RGB pixels."""
from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np
P=Path(__file__).parent;R=P/'reference-frames';A=P/'assets'
frames=np.load(R/'frames.npy')
def pose(name,t,box,polygon):
 f=Image.fromarray(frames[round((t-126.8)*30)])
 mask=Image.new('L',f.size);ImageDraw.Draw(mask).polygon(polygon,fill=255)
 q=f.convert('RGBA');q.putalpha(mask);q.crop(box).save(A/f'{name}.png')
# Source silhouette coordinates at native resolution. No generated colors.
pose('sia-crawl-a',130.3,(48,38,97,63),[(50,58),(51,55),(55,53),(61,53),(66,48),(68,43),(72,40),(77,39),(81,39),(83,42),(88,42),(90,45),(89,49),(86,53),(87,55),(94,57),(95,59),(90,60),(81,60),(75,61),(68,61),(64,59),(59,62),(52,61)])
pose('sia-crawl-b',128.8,(45,69,97,94),[(47,88),(49,84),(55,84),(59,81),(64,78),(67,72),(72,70),(78,70),(83,74),(88,75),(90,79),(88,83),(86,86),(93,88),(95,90),(83,91),(76,91),(70,90),(63,91),(57,92),(48,91)])
pose('guard-idle',137.8,(92,51,121,96),[(104,52),(113,51),(115,55),(114,60),(118,62),(119,66),(120,70),(115,72),(110,73),(109,76),(110,80),(109,85),(111,89),(110,92),(104,94),(95,94),(95,91),(99,89),(98,84),(96,78),(96,74),(94,70),(94,65),(97,61),(102,59)])
pose('guard-raised',138.3,(98,51,133,104),[(105,58),(110,58),(111,54),(114,54),(114,58),(120,59),(122,63),(121,67),(125,69),(129,70),(130,74),(128,76),(122,75),(119,73),(118,78),(119,82),(118,86),(124,95),(124,98),(120,99),(116,96),(115,92),(113,91),(113,98),(115,101),(109,102),(105,99),(107,95),(107,89),(105,84),(104,80),(103,73),(100,70),(101,66),(103,62)])
pose('guard-fallen',139.3,(95,88,149,106),[(96,92),(99,89),(103,89),(106,92),(108,93),(114,93),(117,91),(120,92),(122,94),(126,95),(134,96),(137,94),(140,96),(143,94),(145,96),(144,99),(148,100),(148,103),(144,104),(137,103),(133,102),(129,102),(123,101),(117,101),(109,100),(104,99),(98,98),(96,96)])
# Digits from the actual source HUD, using the light fill and dark outline.
for n,t,x,y in [(4,132.8,128,26),(5,138.3,129,28)]:
 f=frames[round((t-126.8)*30)]
 # crop around HUD digits; foreground detection by RGB relative to sky.
 q=f[y:y+18,x:x+12]; m=(q[:,:,0].astype(int)-q[:,:,2].astype(int)>0)|(q.max(axis=-1)<65)|(q.min(axis=-1)>175)
 Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).save(A/f'hud-{n}.png')
# preview sprites at pixel scale
out=Image.new('RGB',(800,192),'#426c86');d=ImageDraw.Draw(out)
for i,n in enumerate(['sia-crawl-a','sia-crawl-b','guard-idle','guard-raised','guard-fallen','hud-4','hud-5']):
 q=Image.open(A/f'{n}.png');q=q.resize((q.width*3,q.height*3),0);x=i*112;d.text((x,0),n,fill='white');out.paste(q,(x,24),q)
out.save(A/'cliff-actors-preview.png')
