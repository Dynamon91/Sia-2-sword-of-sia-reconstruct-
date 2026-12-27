from pathlib import Path
import numpy as np,subprocess
P=Path(__file__).parent
for name,start,end in [('skyway-frames',7920,9030),('high-frames',9030,9300)]:
 R=P/name;R.mkdir(exist_ok=True)
 a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(P.parent/'reference/videoplayback.mp4'),'-vf',f'select=between(n\\,{start}\\,{end}),scale=240:160:flags=neighbor','-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(-1,160,240,3)
 np.save(R/'frames.npy',a)

