from pathlib import Path
from PIL import Image
from restore_overlay import fill_overlay
import numpy as np
P=Path(__file__).parent;A=P/'assets'
def pack(im,transparent=False):
 a=np.array(im.convert('RGBA'),dtype=np.uint16)
 v=(a[:,:,0]>>3)|((a[:,:,1]>>3)<<5)|((a[:,:,2]>>3)<<10)
 if transparent:v|=np.where(a[:,:,3]==0,32768,0).astype(np.uint16)
 return v
def masked(im):
 a=np.array(im.convert('RGB').resize((240,160),Image.Resampling.NEAREST),dtype=np.uint8).copy()
 return Image.fromarray(fill_overlay(a))
title=masked(Image.open(P.parent/'analysis/title-5.0.png'))
menu=masked(Image.open(P.parent/'analysis/menu-8.4.png'))
title.save(A/'title-evidence.png');menu.save(A/'menu-evidence.png')
imgs={'title':title,'menu':menu,'level':Image.open(A/'opening-background.png')}
sprites=[('idle','sia-idle',18,47),('jump','sia-jump',21,48),('attack','sia-attack',28,49),('climb','sia-climb',17,62),('walk','sia-walk',16,46),('gem','gem',9,8),('hudgem','hud-gem',0,0),('hudone','hud-one',0,0)]
header=['#pragma once','typedef unsigned short u16;','typedef struct {const u16 *p; int w,h,ax,ay;} Sprite;']
data=['#include "assets.h"']
def arr(name,im,trans):
 v=pack(im,trans).flatten()
 data.append(f'const u16 {name}_pixels[{len(v)}]={{\n'+''.join(','.join(str(int(x)) for x in v[i:i+32])+',\n' for i in range(0,len(v),32))+'};')
 header.append(f'extern const u16 {name}_pixels[{len(v)}];')
for k,i in imgs.items():arr(k,i,False)
for k,n,x,y in sprites:
 im=Image.open(A/f'{n}.png');arr(k,im,True)
 data.append(f'const Sprite {k}_sprite={{ {k}_pixels,{im.width},{im.height},{x},{y} }};')
 header.append(f'extern const Sprite {k}_sprite;')
(P/'src/assets.c').write_text('\n'.join(data)+'\n');(P/'src/assets.h').write_text('\n'.join(header)+'\n')
