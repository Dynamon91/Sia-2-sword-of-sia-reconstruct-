"""Extract and pack title/menu artwork and audio solely from the supplied video.
Source menu labels and arrow are retained. Secondary menus use a matching sky
backdrop assembled from source frames, not a purported original file screen."""
from pathlib import Path
import numpy as np,subprocess
from PIL import Image,ImageDraw
from scipy import ndimage
from restore_overlay import fill_overlay
P=Path(__file__).parent;R=P/'menu-reference';D=P/'menu_data';D.mkdir(exist_ok=True)
src=P.parent/'reference/videoplayback.mp4'
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(src),'-t','9.367','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(-1,160,240,3)
# Source animation at 6-frame steps, plus observed prompt brightness variant.
frames=[10,16,22,28,34,40,46,52,60,90,120,150]
def rgb555(a):
 a=a.astype(np.uint16);return ((a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)).astype('<u2')
def save(n,q):Image.fromarray(q).save(R/f'{n}.png');(D/f'{n}.bin').write_bytes(rgb555(q).tobytes())
(D/'title_anim.bin').write_bytes(b''.join(rgb555(fill_overlay(a[f])).tobytes() for f in frames))
base=fill_overlay(a[13]);menu=fill_overlay(a[252])
# Remove baked-in cursor from the main menu using the same actual sky region
# exposed before the title animation grows into it. Main menu lettering stays.
main=menu.copy();main[42:64,18:38]=base[42:64,18:38]
save('menu_no_cursor',main)
# The early title logo is small. Its location is empty in the actual menu.
# Remove small logo and previous Press Start using matching unoccupied regions.
blank=base.copy();blank[45:82,49:84]=menu[45:82,49:84]
blank[122:145,27:126]=menu[122:145,27:126]
save('submenu_bg',blank)
# Original green arrow, alpha from source RGB and connected dark/green stroke.
q=menu[43:63,20:37].copy().astype(int)
r,g,b=np.moveaxis(q,-1,0);m=((g>r+22)&(g>b+22))|(q.max(axis=-1)<100)
lab,n=ndimage.label(m);cnt=np.bincount(lab.flatten());cnt[0]=0;m=lab==cnt.argmax();m=ndimage.binary_fill_holes(m)
arrow=rgb555(q.astype(np.uint8));arrow[~m]=0x8000
(D/'arrow.bin').write_bytes(arrow.tobytes());Image.fromarray(np.dstack([q,m*255]).astype(np.uint8)).save(R/'arrow-alpha.png')
# Actual source mixed title/menu recording, not an isolated BGM or confirmed
# original loop. 0.333–9.1s, signed eight-bit direct-sound PCM.
pcm=subprocess.check_output(['ffmpeg','-v','error','-ss','0.333333','-i',str(src),'-t','8.766667','-vn','-ar','16384','-ac','1','-f','s8','-'])
n=len(pcm)&~3;pcm=pcm[:n];(D/'menu_audio.bin').write_bytes(pcm+bytes(4096))
(P/'src/menu_asset_info.h').write_text(f'#pragma once\n#define TITLE_FRAMES {len(frames)}\n#define MENU_AUDIO_SAMPLES {n}u\n')
print('title source frames',frames,'title/menu PCM samples',n)
