"""Decode the supplied footage only. Output is recording-scale 240x160."""
from pathlib import Path
import subprocess,numpy as np
P=Path(__file__).parent;R=P/'reference-frames';R.mkdir(exist_ok=True)
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss','126.8','-i',str(P.parent/'reference/videoplayback.mp4'),'-t','14.0','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(-1,160,240,3)
np.save(R/'frames.npy',a)
