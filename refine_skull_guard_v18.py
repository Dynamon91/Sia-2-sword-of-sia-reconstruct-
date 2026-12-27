"""Refine skull edge and reuse actual source number glyphs; extract the clean
ordinary guard anticipation stance from 160.967s of supplied footage."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,subprocess
P=Path(__file__).parent;A=P/'assets';BASE=P.parent/'native-gba-v17/assets'
# Original skull right side is occluded by recorder avatar. Retain prior
# same-source symmetric restoration, trimming pale backdrop outside outline.
spans={2:(7,8),3:(5,10),4:(4,11),5:(3,12),6:(2,13),7:(2,13),8:(1,14),9:(1,14),10:(1,14),11:(1,14),12:(2,13),13:(3,12),14:(3,12),15:(3,12),16:(3,12),17:(5,11)}
for k,n in enumerate(['one','two','three','four'],1):
 q=np.array(Image.open(BASE/f'ui-skull-{n}.png').convert('RGBA'));old=q[:,:,3].copy();q[14:34,197:216,3]=0
 for yy,(l,r) in spans.items():q[14+yy,197+l:198+r,3]=old[14+yy,197+l:198+r]
 # Same image source font as cleaned gem digits; preserve right-side
 # placement and lower baseline; no invented pixels or backgrounds.
 im=Image.fromarray(q);im.paste((0,0,0,0),(218,25,240,49))
 glyph=Image.open(A/('hud-one.png' if k==1 else 'hud-two.png' if k==2 else f'hud-{k}.png')).convert('RGBA')
 glyph=glyph.crop(glyph.getchannel('A').getbbox());im.paste(glyph,(223,29),glyph);im.save(A/f'ui-skull-{n}.png')
# Source guard ready stance (left-facing original, normalized facing right).
raw=subprocess.check_output(['ffmpeg','-v','error','-ss','160.966667','-i',str(P.parent/'reference/videoplayback.mp4'),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'])
q=np.frombuffer(raw,np.uint8).reshape(160,240,3)[58:107,93:118].copy();r,g,b=np.moveaxis(q.astype(int),-1,0)
m=~((b>r+25)&(g>r+15)&(b>90))
# Timber bridge beneath feet: restrict the six rows to the two boots.
m[42:]=False
boot=[[(9,13),(16,19)],[(8,14),(16,20)],[(6,14),(16,21)],[(6,14),(16,21)],[(7,14),(16,21)]]
for y,rr in enumerate(boot,42):
 for l,h in rr:m[y,l:h+1]=True
# Background compression specks disconnected from source actor omitted.
from scipy import ndimage
lab,n=ndimage.label(m,np.ones((3,3)));cnt=np.bincount(lab.ravel());cnt[0]=0;m &= cnt[lab]>=2
im=Image.fromarray(np.dstack([q,m.astype(np.uint8)*255])).transpose(Image.Transpose.FLIP_LEFT_RIGHT);im.save(A/'guard-ready.png')
