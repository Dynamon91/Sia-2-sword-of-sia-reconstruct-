from pathlib import Path
import numpy as np,subprocess
P=Path(__file__).parent;R=P/'finish-frames';R.mkdir(exist_ok=True)
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(P.parent/'reference/videoplayback.mp4'),'-vf','select=between(n\\,10650\\,11049),scale=240:160:flags=neighbor','-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(-1,160,240,3)
np.save(R/'allframes.npy',a);np.save(R/'frames.npy',a[:338])
