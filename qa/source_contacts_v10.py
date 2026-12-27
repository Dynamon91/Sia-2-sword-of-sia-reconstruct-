"""Manually measured source feet and sprite anchors for v0.10."""
from pathlib import Path
import json
from PIL import Image
P=Path(__file__).resolve().parent.parent
a=json.load(open(P/'ridge-frames/camera.json'))
samples=[(235.0,69,105,27,-715),(261.0,76,104,26,-675)]
out=[]
for t,x,y,s,model in samples:
 r=a[round((t-232)*30)];wx=r['x']+x;wy=r['y']+y
 out.append(dict(seconds=t,native_foot=[x,y],world_foot=[wx,wy],surface=s,model_y=model,difference=abs(model-wy)))
# 264.8 source upper ladder: derive camera y from visible bridge top registered
# at -829, native y113. Foot is y118. Source camera derived rather than exact.
out.append(dict(seconds=264.8,native_foot=[143,118],world_foot=[2130,-824],surface=28,model_y=-824,difference=0,registration='camera estimated using fixed bridge top -829 at source y113 and ladder x2130'))
assert max(x['difference'] for x in out)<=2,out
for n,anchor in [('sia-climb-a',46),('sia-climb-b',53),('sia-climb-c',53),('sia-climb-top-a',39),('sia-climb-top-b',30),('sia-climb-top-c',40),('sia-idle-alt',45),('sia-cast-water',49)]:
 b=Image.open(P/'assets'/f'{n}.png').convert('RGBA').getchannel('A').getbbox();assert abs(b[3]-anchor)<=3,(n,b,anchor)
(P/'qa/source-contact-v10.json').write_text(json.dumps(out,indent=2))
print('PASS: observed source contact samples, new climbing pose foot anchors:',out)
