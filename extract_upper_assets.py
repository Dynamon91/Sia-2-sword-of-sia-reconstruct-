"""Source-only actor and HUD extraction for upper bridge/rise."""
from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np
P=Path(__file__).parent;a=np.load(P/'next-frames/frames.npy');A=P/'assets'
def pose(name,t,box,polygon):
 f=Image.fromarray(a[round(t*30)-4209]).convert('RGBA');mask=Image.new('L',f.size);ImageDraw.Draw(mask).polygon(polygon,fill=255);f.putalpha(mask);f.crop(box).save(A/f'{name}.png')
# Mace-bearing purple guard, source facing right at 146 and left at 148.
pose('mace-idle',146,(173,63,211,111),[(181,67),(185,63),(195,64),(198,68),(196,74),(199,78),(204,78),(207,81),(210,84),(207,89),(201,88),(198,86),(194,89),(193,95),(190,98),(194,105),(192,108),(184,109),(180,105),(177,108),(174,106),(176,102),(178,96),(176,90),(177,84),(178,77)])
# source left-facing pose will be flipped in engine (or use native orientation).
pose('mace-raise',148,(160,63,205,114),[(176,66),(181,64),(187,66),(189,71),(190,76),(197,78),(203,84),(203,88),(200,92),(198,99),(197,106),(195,111),(185,112),(184,108),(186,104),(184,98),(182,94),(182,88),(175,87),(170,84),(165,82),(163,78),(161,75),(164,73),(171,74),(175,77),(177,80),(180,76),(175,73)])
pose('mace-down',151,(85,91,149,109),[(86,104),(87,101),(92,99),(98,100),(102,100),(104,97),(110,99),(115,99),(118,97),(124,95),(130,95),(132,93),(138,93),(142,91),(147,93),(148,97),(145,100),(139,103),(134,103),(128,104),(121,105),(111,104),(108,106),(100,105),(95,108),(89,108)])
# Remove pale grass pixels enclosed by the silhouettes at ground contact.
# Characters retain original opaque RGB; crop mask only is corrected.
for n in ['mace-idle','mace-raise','mace-down']:
 q=np.array(Image.open(A/f'{n}.png').convert('RGBA'));r,g,b=np.moveaxis(q[:,:,:3].astype(int),-1,0)
 pale=(r>145)&(g>120)&(r>g-6)&(g>b+14)&(r+b+g>330)
 if n!='mace-down':pale[:q.shape[0]-19]=False
 q[pale,3]=0;Image.fromarray(q).save(A/f'{n}.png')
# Digits from source green gem HUD after the sixth and seventh pickups.
for n,t,poly in [(6,145,[(136,29),(137,31),(135,34),(134,36),(137,37),(137,41),(135,44),(131,44),(129,42),(130,38),(132,34)]),(7,148,[(130,29),(137,29),(137,33),(135,36),(134,40),(134,44),(130,44),(130,41),(132,36),(130,35),(129,33)])]:
 pose(f'hud-{n}',t,(128,27,141,46),poly)
out=Image.new('RGB',(640,180),'#4a7187');d=ImageDraw.Draw(out)
for i,n in enumerate(['mace-idle','mace-raise','mace-down','hud-6','hud-7']):
 q=Image.open(A/f'{n}.png');q=q.resize((q.width*3,q.height*3),0);x=i*125;d.text((x,4),n,fill='white');out.paste(q,(x,24),q)
out.save(A/'upper-actors-preview.png')
