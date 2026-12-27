"""Measured source contact samples, in registered native 240x160 coordinates."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,numpy as np
P=Path(__file__).resolve().parent.parent
a=np.load(P/'summit-frames/frames.npy')
rows=json.load(open(P/'summit-frames/camera.json'))
samples=[(210.0,82,105,22,'summit standing/running'),(224.0,121,115,22,'upper ladder landing'),(225.0,76,149,22,'tiptoe bridge entry'),(219.2,69,104,24,'lower chamber feet'),(230.0,75,105,25,'far platform feet')]
def truncdiv(x,y):return int(x/y)
def floor(x,s):
 if s==22:
  if x<=1324:return -686
  if x<=1350:return -686+truncdiv((x-1324)*10,26)
  if x<=1418:return -676
  return -676-truncdiv((x-1418)*10,14)
 if s==24:return -596
 if s==25:return -684
out=[]
for t,x,y,s,label in samples:
 r=rows[round((t-208)*30)];wx=r['x']+x;wy=r['y']+y
 model=floor(wx,s)
 out.append(dict(source_seconds=t,source_native_foot=[x,y],registered_camera=[r['x'],r['y']],world_foot=[wx,wy],surface=s,model_contact_y=model,estimated_difference_px=abs(model-wy),label=label))
assert max(d['estimated_difference_px'] for d in out)<=3,out
(P/'qa/source-contact-samples.json').write_text(json.dumps(out,indent=2))
# Asset anchors independently checked for standing/moving feet.
for n,anchor in [('sia-idle',47),('sia-walk',46),('sia-walk-b',46),('sia-walk-c',44),('sia-walk-d',43),('sia-tiptoe-a',47),('sia-tiptoe-b',47)]:
 b=Image.open(P/'assets'/f'{n}.png').convert('RGBA').getchannel('A').getbbox()
 assert abs(b[3]-anchor)<=2,(n,b,anchor)
print('Contact samples:',out)
print('PASS: source measured contacts within 3 native pixels; source pose anchors within 2 pixels of alpha foot extent.')
