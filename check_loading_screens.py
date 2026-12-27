"""Find the actual 'Please wait' screen across the full supplied footage.
Ignore the recorder's top/right overlay; use black scene and white low-left
text candidates, then compare the known source loading glyph region."""
from pathlib import Path
import numpy as np,subprocess
from PIL import Image,ImageDraw
P=Path(__file__).parent;R=P/'menu-reference';src=P.parent/'reference/videoplayback.mp4'
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(src),'-vf','scale=120:80:flags=neighbor','-f','rawvideo','-pix_fmt','gray','-']),np.uint8).reshape(-1,80,120)
# Source at 108s: true intentionally black screen with "Please wait" in
# lower-left. Match actual text mask, exclude top recorder rows.
ref=a[3240,65:80,:58].astype(float);mask=ref>90
black=(a[:,16:65,5:98].mean(axis=(1,2))<24)
q=a[:,65:80,:58].astype(np.int16)
# source text fades in/out and position is constant.
err=np.mean(np.abs(q[:,mask]-ref[mask]),axis=1)
ink=np.mean(q[:,mask]>70,axis=1)
hits=np.flatnonzero(black&(err<60)&(ink>.55))
runs=[]
for i in hits:
 if not runs or i>runs[-1][-1]+1:runs.append([int(i)])
 else:runs[-1].append(int(i))
print('matched loading glyph runs:',[(r[0],r[-1],round(r[0]/30,3),round((r[-1]+1)/30,3)) for r in runs])
# All black cuts over >= 3 recording frames, including fades so visual review
# can disambiguate any unusual location.
b=np.flatnonzero(black)
groups=[]
for i in b:
 if not groups or i>groups[-1][-1]+1:groups.append([int(i)])
 else:groups[-1].append(int(i))
groups=[r for r in groups if len(r)>=3]
print('all dark runs:',[(r[0],r[-1]) for r in groups])
ts=sorted(set([r[len(r)//2] for r in groups]+[r[0] for r in runs]+[r[-1] for r in runs]))
out=Image.new('RGB',(960,180*((len(ts)+3)//4)));d=ImageDraw.Draw(out)
for j,f in enumerate(ts):
 a2=subprocess.check_output(['ffmpeg','-v','error','-ss',str(f/30),'-i',str(src),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'])
 if len(a2)!=240*160*3:continue
 x=j%4*240;y=j//4*180;out.paste(Image.frombytes('RGB',(240,160),a2),(x,y));d.text((x+3,y+161),f'{f/30:.2f} [{f}]',fill='white')
out.save(R/'loading-screen-evidence.jpg')
import json
(R/'loading-screen-ranges.json').write_text(json.dumps({'glyph_matches':[{'first_frame':r[0],'last_frame':r[-1],'start_s':r[0]/30,'end_exclusive_s':(r[-1]+1)/30}for r in runs],'dark_ranges':[{'first':r[0],'last':r[-1]}for r in groups]},indent=2))
