"""Audit source wall and sack track, with the local static-anchor correction."""
from pathlib import Path
import json,numpy as np
from PIL import Image
P=Path(__file__).resolve().parent.parent
a=json.loads((P/'finalcliff-frames/camera.json').read_text())
# Local +30,-40 alignment from source lower left lip and stable right
# ledge position. Original global camera accumulated sparse-sky drift.
samples=[(336.0,73,128,41,-1170),(337.5,160,110,42,-1232),(340.0,69,149,43,-1270),(349.0,68,106,44,-1270),(351.0,72,104,45,None)]
out=[]
for t,x,y,s,model in samples:
 r=a[round((t-335)*30)];wx=r['x']+30+x;wy=r['y']-40+y
 if model is None:model=-1270-(wx-1367)*39//84
 out.append(dict(seconds=t,source_native_foot=[x,y],raw_camera=[r['x'],r['y']],static_anchor_adjust=[30,-40],registered_foot=[wx,wy],surface=s,model_y=model,estimated_difference_px=abs(model-wy)))
# Compare actual source silhouettes at stationary camera 340–342.83; same
# x169 suspension anchor but body bottom varies 23 native pixels.
poses=[]
for k,t in enumerate([342.67,342.5,340.67,340.0,341.67,341.17]):
 r=a[round((t-335)*30)];im=Image.open(P/'assets'/f'sack-{k}.png');box=im.getbbox();anchor=[r['x']+30+169,r['y']-40+73]
 poses.append(dict(seconds=t,source_anchor=anchor,source_bottom=anchor[1]+box[3],source_opaque_bounds=box,model_anchor=[1195,-1344],model_bottom=-1344+box[3]))
assert len({tuple(p['source_anchor']) for p in poses})==1
assert max(p['source_bottom'] for p in poses)-min(p['source_bottom'] for p in poses)>=20
(P/'qa/source-contact-v13.json').write_text(json.dumps(dict(contact_estimates=out,source_sack_poses=poses),indent=2))
print('Manual foot estimates:',out,'\nStationary source anchor and varying exact silhouette bottoms:',poses)
