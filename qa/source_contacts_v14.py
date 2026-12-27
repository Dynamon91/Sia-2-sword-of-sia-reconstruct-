"""Held-out source final-contact and tree-anchor audit.
Manual contact positions are approximate native pixels, not original code."""
from pathlib import Path
import json,numpy as np
from PIL import Image
P=Path(__file__).resolve().parent.parent
a=json.loads((P/'finish-frames/camera.json').read_text())
samples=[(355.5,72,104,47,-1309),(357.5,70,95,48,-1267),(359.5,69,104,49,-1230),(363.0,66,103,49,-1230),(365.5,149,106,50,-1272)]
out=[]
for t,x,y,s,model in samples:
 r=a[round((t-355)*30)];wx=r['x']+x;wy=r['y']+y
 out.append(dict(seconds=t,source_native_foot=[x,y],camera=[r['x'],r['y']],world_foot=[wx,wy],surface=s,model_y=model,estimated_difference_px=abs(model-wy)))
trees=[]
for i,(t,l) in enumerate([(355,158),(355.17,140),(355.33,116)]):
 r=a[round((t-355)*30)];im=Image.open(P/'assets'/f'final-tree-{i}.png');box=im.getbbox()
 trees.append(dict(seconds=t,registered_anchor=[r['x']+l+27,r['y']+43+54],source_alpha_bbox=box,model_anchor=[1778,-1313]))
(P/'qa/source-contact-v14.json').write_text(json.dumps(dict(foot=out,trees=trees),indent=2))
assert max(p['estimated_difference_px'] for p in out)<=7
print('Five manual contact estimates:',out,'\nThree independently captured source tree poses:',trees)
