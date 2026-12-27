"""Held-out exact source frame checks; metrics are observed-mask estimates."""
import sys,json
from pathlib import Path
import numpy as np
from PIL import Image
P=Path(__file__).parent.parent
sys.path.insert(0,str(P))
from refine_terrain_v16 import frame,ceiling_mask
old=np.array(Image.open(P/'assets/bridge-terrain-v15.png').convert('RGBA'));new=np.array(Image.open(P/'assets/bridge-terrain.png').convert('RGBA'))
report=[]
# These frames were not used as donors.
for t in [340.1,342.5,344.6,347.5,349.5,352.5,354.1,354.7]:
 q,cx,cy=frame(t);h=80 if t<351 else 48
 keep=ceiling_mask(q,cx,cy,h);X=np.arange(240)+cx;YY=np.arange(h)+cy
 if t<351:keep&=(X[None,:]>=1052)&(X[None,:]<1396)&(YY[:,None]<-1326)
 else:keep&=(X[None,:]>=1510)&(X[None,:]<1680)&(YY[:,None]<-1350)
 rows={'seconds':t,'source_rock_pixels':int(keep.sum())}
 for label,data in [('v15',old),('v16',new)]:
  view=data[cy+1460:cy+1460+h,cx:cx+240]
  present=keep&(view[:,:,3]>0);rows[label+'_coverage']=float(present.sum()/keep.sum());rows[label+'_mae_rgb_on_present']=float(np.abs(view[:,:,:3].astype(int)-q[:h].astype(int))[present].mean()) if present.any() else None
 report.append(rows)
print(json.dumps(report,indent=2))
assert all(x['v16_coverage']>=.90 for x in report)
assert all(x['v16_coverage']>=.9*x['v15_coverage'] for x in report)
assert all(x['v16_coverage']>=.9 and x['v15_coverage']==0 for x in report[-3:])
(P/'qa/terrain-heldout-v16.json').write_text(json.dumps(report,indent=2))
