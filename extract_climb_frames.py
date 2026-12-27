from pathlib import Path
import numpy as np,subprocess
P=Path(__file__).parent
for name,start,end in [('climb-frames',4884,5550),('crawl-frames',5550,5625)]:
 R=P/name;R.mkdir(exist_ok=True)
 a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(P.parent/'reference/videoplayback.mp4'),'-vf',f'select=between(n\\,{start}\\,{end}),scale=240:160:flags=neighbor','-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(-1,160,240,3)
 np.save(R/'frames.npy',a)
