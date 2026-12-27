"""Held-out source contacts and source trunk/branch registration."""
from pathlib import Path
from PIL import Image
import json,numpy as np
P=Path(__file__).resolve().parent.parent
a=json.load(open(P/'skyway-frames/camera.json'))
# source frames not used in foreground fitting (270.0, 285.0, 291/292,
# 301/310 used for mapping). Foot samples are manual native-pixel estimates.
samples=[(270.5,167,106,29,-825),(286.5,169,106,33,-859),(298.0,145,136,34,-953)]
out=[]
for t,x,y,s,model in samples:
 r=a[round((t-264)*30)];wx=r['x']+x;wy=r['y']+y
 out.append(dict(seconds=t,source_native_foot=[x,y],registered_camera=[r['x'],r['y']],world_foot=[wx,wy],surface=s,model_y=model,estimated_difference_px=abs(model-wy)))
assert max(x['estimated_difference_px'] for x in out)<=3,out
trees=[]
for t,x,y,bx,by in [(264.8,171,111,137,44),(265.0,209,124,182,55),(265.2,223,136,189,70)]:
 r=a[round((t-264)*30)];wx=r['x']+x;wy=r['y']+y
 trees.append(dict(seconds=t,trunk_world=[wx,wy],branch_relative=[bx-x,by-y],native_model=[2159,-833],difference=[wx-2159,wy+833]))
assert max(abs(i['difference'][0]) for i in trees)<=2 and max(abs(i['difference'][1]) for i in trees)<=1
# Blue orb remains fixed in world while the source camera pans 78 pixels.
blue=[]
for t,x,y in [(265.5,78,97),(268.0,156,95)]:
 r=a[round((t-264)*30)]
 blue.append(dict(seconds=t,world=[r['x']+x,r['y']+y]))
assert blue[0]['world'][0]==blue[1]['world'][0]==1997
(P/'qa/source-contact-v11.json').write_text(json.dumps(dict(heldout_contacts=out,tree_trunk=trees,blue_object=blue),indent=2))
print('PASS: independent source contacts up to 3px; fixed trunk within 2px/1px, canopy relative motion; stationary animated source blue pickup.',out,trees,blue)
