"""Independent manual native-pixel samples with sparse-sky camera drift noted."""
from pathlib import Path
import json
P=Path(__file__).resolve().parent.parent
a=json.loads((P/'cliffhigh-frames/camera.json').read_text())
# Contact points manually estimated from held-out t314.2,316.1,325.7,327.5.
# Sparse sky registration drifts when only tiny islands remain. Match the
# static island cap at 314 and wall edge at 326.83 before comparing feet.
samples=[
 (314.2,69,60,38,0,0,-859,"direct lower shelf"),
 (316.1,74,105,39,-5,10,-824,"island cap alignment"),
 (325.7,168,104,37,0,0,-1082,"stable broad plateau"),
 (327.5,169,105,40,-25,0,-1130,"wall edge alignment; estimated")]
out=[]
for t,x,y,s,dx,dy,model,method in samples:
 r=a[round((t-310)*30)];wx=r['x']+x;wy=r['y']+y
 out.append(dict(seconds=t,source_native_foot=[x,y],camera=[r['x'],r['y']],raw_world=[wx,wy],local_registration_adjust=[dx,dy],aligned_world=[wx+dx,wy+dy],surface=s,model_y=model,estimated_difference_px=abs(model-wy-dy),method=method))
(P/'qa/source-contact-v12.json').write_text(json.dumps(out,indent=2))
assert max(x['estimated_difference_px'] for x in out)<=5,out
print("Four held-out estimates (raw and corrected registration retained):",out)
