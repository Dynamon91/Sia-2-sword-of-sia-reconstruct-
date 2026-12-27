from pathlib import Path
import numpy as np,subprocess
P=Path(__file__).parent
for name,start,end in [('ridge-frames',6960,7920)]:
 R=P/name;R.mkdir(exist_ok=True)
 a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(P.parent/'reference/videoplayback.mp4'),'-vf',f'select=between(n\\,{start}\\,{end}),scale=240:160:flags=neighbor','-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(-1,160,240,3)
 np.save(R/'frames.npy',a)

# Additional source tree poses, same original footage, beyond registered
# camera range; source trunk alignment measured in extract_tree_v10.py.
from PIL import Image
for t in [264.3,264.5,264.8,265.0,265.2,265.4,265.6]:
 raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(P.parent/'reference/videoplayback.mp4'),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'])
 Image.frombytes('RGB',(240,160),raw).save(P/'ridge-frames'/f'tree-source-{t}.png')
