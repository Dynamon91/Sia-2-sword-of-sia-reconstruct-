"""Pack source sprite alpha into GBA hardware 8bpp OBJ tiles, shared palette.
The background is independent 15-bit Mode 3; no full-scene palette loss.
"""
from pathlib import Path
import numpy as np
from PIL import Image
P=Path(__file__).parent;A=P/'assets'
names=[('idle','sia-idle',18,47,64),('jump','sia-jump',21,48,64),('attack','sia-attack',28,49,64),('climb','sia-climb',17,62,64),('walk','sia-walk',16,46,64),('gem','gem',9,8,32),('hudgem','hud-gem',0,0,32),('hudone','hud-one',0,0,32),('hudtwo','hud-two',0,0,32),('birdrest','bird-rest',10,14,32),('birdflya','bird-fly-a',12,8,32),('birdflyb','bird-fly-b',10,8,32),('crawla','sia-crawl-a',25,24,64),('crawlb','sia-crawl-b',26,24,64),('guard','guard-idle',12,43,64),('guardraise','guard-raised',14,51,64),('guarddown','guard-fallen',29,17,64),('hudthree','hud-3',0,0,32),('hudfour','hud-4',0,0,32),('hudfive','hud-5',0,0,32),('maceidle','mace-idle',15,45,64),('maceraise','mace-raise',28,49,64),('macedown','mace-down',33,16,64),('hudsix','hud-6',0,0,32),('hudseven','hud-7',0,0,32),('walka','sia-walk-b',20,46,64),('walkb','sia-walk-c',15,44,64),('swingb','sia-swing-b',19,50,64),('charge','sia-charge',17,45,64),('hudeight','hud-8',0,0,32),('orbsmall','orb-small',5,5,32),('orblarge','orb-large',10,10,32),('orbhit','orb-hit',10,15,32),('blueitem','blue-pickup',8,9,32),('heartitem','heart-pickup',9,9,32),('walkc','sia-walk-d',21,43,64),('jumpb','sia-jump-b',29,44,64),('hang','sia-hang',16,40,64),('pulla','sia-pull-a',17,37,64),('pullb','sia-pull-b',13,41,64),('hudnine','hud-9',0,0,32),('hudten','hud-10',0,0,32),('guardwalk','guard-walk',22,41,64),('ladderattack','sia-ladder-attack',28,63,64),('skulla','skull-collect-a',14,28,32),('skullb','skull-collect-b',16,20,32),('guardflash','guard-flash',19,43,64),('statue','checkpoint-statue',16,46,64),('spark1','checkpoint-spark-a',15,16,32),('spark2','checkpoint-spark-b',15,14,32),('hudeleven','hud-11',0,0,32),('hudtwelve','hud-12',0,0,32),('hudthirteen','hud-13',0,0,32),('hudfourteen','hud-14',0,0,32),('drumidle','drummer-idle',12,32,32),('drumturn','drummer-turn',15,46,64),('drumfront','drummer-front',14,47,64),('drumdown','drummer-fallen',32,18,64),('tipa','sia-tiptoe-a',29,47,64),('tipb','sia-tiptoe-b',32,47,64),('climba','sia-climb-a',13,46,64),('climbb','sia-climb-b',12,53,64),('climbc','sia-climb-c',12,53,64),('climbtopa','sia-climb-top-a',13,39,64),('climbtopb','sia-climb-top-b',15,30,64),('climbtopc','sia-climb-top-c',13,40,64),('idlealt','sia-idle-alt',17,45,64),('boarleft','boar-left',29,32,64),('boarright','boar-right',29,32,64),('boardown','boar-fallen',26,24,64),('castwater','sia-cast-water',20,49,64),('waterswirl','water-swirls',33,32,64),('watera','water-spirit-a',37,54,64),('waterb','water-spirit-b',29,58,64),('watercol','water-column',28,67,64),('hudfifteen','hud-15',0,0,32),('ridgebird','ridge-bird-rest',10,12,32),('ridgebirdfly','ridge-bird-flight',10,10,32)]+[(f'treetop{i}',f'tree-top-{i}',48,77,64) for i in range(3)]+[(f'treetrunk{i}',f'tree-trunk-{i}',8,13,32) for i in range(3)]+[('reachidle','reach-idle',12,45,64),('reachwind','reach-windup',17,49,64),('reachextend','reach-extend',12,42,64),('reachstagger','reach-stagger',17,44,64),('reachfallen','reach-fallen',32,16,64),('bluewinga','blue-wing-a',8,7,32),('bluewingb','blue-wing-b',7,8,32),('airslash','sia-air-slash',30,43,64),('slashfollow','sia-slash-follow',20,40,64),('skulldissolvea','skull-dissolve-a',14,35,32),('skulldissolveb','skull-dissolve-b',14,34,32),('owlrest','companion-rest',17,26,64),('owlfold','companion-wing-fold',23,14,64),('owluptop','companion-top-0',23,18,64),('owlupbottom','companion-bottom-0',23,-14,64),('owldowntop','companion-top-1',22,20,64),('owldownbottom','companion-bottom-1',22,-12,64),('hud16','hud-16',0,0,32),('hud17','hud-17',0,0,32),('hud18','hud-18',0,0,32)]
names += [('hud22','hud-22',0,0,32),('victory','sia-victory',18,49,64),('darkboara','darkboar-a',26,36,64),('darkboarb','darkboar-b',25,37,64),('darkboarflash','darkboar-flash',26,37,64)]+[(f'finaltree{i}',f'final-tree-{i}',38,57,64) for i in range(3)]
names += [('hud19','hud-19',0,0,32),('hud20','hud-20',0,0,32),('hud21','hud-21',0,0,32),('wallidle','wallguard-idle',15,51,64),('wallwind','wallguard-wind',13,48,64),('wallextend','wallguard-extend',24,45,64),('wallfallen','wallguard-fallen',40,29,64),('wallshot','wallshot',5,5,32)]+[(f'sack{i}',f'sack-{i}',14,0,64) for i in range(6)]
# v0.15: actual tan boar gait, fallen pose, Sia damage reaction and
# final guard/victory preparation from the supplied video.
names += [('tanboara','tanboar-a',21,25,64),('tanboarb','tanboar-b',22,22,64),('tanboardown','tanboar-down',19,15,64),('hurta','sia-hurt-a',25,40,64),('hurtb','sia-hurt-b',30,43,64),('victorystart','sia-victory-start',17,42,64),('finalguardidle','finalguard-idle',15,43,64),('finalguardflash','finalguard-flash',15,43,64),('finalguarddown','finalguard-down',20,20,64)]
# v0.16 actual new source cels, independent contact effect.
names += [('airwind','sia-air-wind',22,52,64),('airarc','sia-air-arc',20,47,64),('landpose','sia-land',26,50,64),('tanstars','tanboar-hit-stars',12,32,64)]
names += [('guardready','guard-ready',10,47,64),('waterrisea','water-rise-a',33,47,64),('waterriseb','water-rise-b',33,53,64),('waterrisec','water-rise-c',29,55,64),('waterlift','water-lift',30,67,64),('watertrails','water-trails',23,67,64),('castprepare','sia-cast-prepare',24,52,64),('castgesture','sia-cast-gesture',24,52,64)]
names += [('waterearlya','water-swirls-early-a',33,30,64),('waterearlyb','water-swirls-early-b',33,30,64)]
names += [('swordwind','sia-sword-windup-v27',24,45,64)]
# Independently cull and allocate actual 32x32 quadrants of wide source
# effects, player cast and conifer crowns in busy viewports. No geometry
# or opaque pixel is removed; each quadrant's pivot compensates its crop.
split_tags=['castwater','waterswirl','watera','waterb','watercol','treetop0','treetop1','treetop2','reachextend','reachstagger','maceraise','maceidle','guardflash','wallwind','wallextend','wallfallen','wallidle','airslash','slashfollow','attack','jumpb','jump','victory','darkboara','darkboarb','darkboarflash','finaltree0','finaltree1','finaltree2','boarleft','boarright','boardown']+[f'sack{i}' for i in range(6)]
split_tags += ['tanboara','tanboarb','tanboardown','hurta','hurtb','victorystart','finalguardidle','finalguardflash','finalguarddown']
split_tags += ['airwind','airarc','landpose','waterrisea','waterriseb','waterrisec','waterlift','watertrails','castprepare','castgesture']
split_tags += ['waterearlya','waterearlyb']
split_tags += ['swordwind']
split_header=['#pragma once','#include "obj_assets.h"']
originals={tag:(n,ax,ay,size) for tag,n,ax,ay,size in names}
for tag in split_tags:
 n,ax,ay,size=originals[tag];im=Image.open(A/f'{n}.png').convert('RGBA');parts=[]
 for qi,(x,y) in enumerate([(0,0),(32,0),(0,32),(32,32)]):
  q=im.crop((x,y,min(x+32,im.width),min(y+32,im.height))) if x<im.width and y<im.height else None
  if q is None or not q.getchannel('A').getbbox():parts.append('0');continue
  name=f'{tag}-quad-{qi}';q.save(A/f'{name}.png');pt=f'{tag}_q{qi}';names.append((pt,name,ax-x,ay-y,32));parts.append(f'&{pt}_obj')
 split_header.append(f'static const ObjPose*const split_{tag}[4]={{'+','.join(parts)+'};')
(P/'src/split_assets.h').write_text('\n'.join(split_header)+'\n')
# Use source's opaque RGB555 values; retain most frequent if more than 255.
# nearest palette color for remaining colors; no geometry changed.
from collections import Counter
cnt=Counter();images={}
for tag,n,ax,ay,s in names:
 q=np.array(Image.open(A/f'{n}.png').convert('RGBA'),dtype=np.uint16)
 v=(q[:,:,0]>>3)|((q[:,:,1]>>3)<<5)|((q[:,:,2]>>3)<<10)
 if '_q' not in tag:cnt.update(map(int,v[q[:,:,3]>0]))
 images[tag]=(v,q[:,:,3]>0)
# Reserve actual red pickup shades so rarity doesn't tint the source
# heart orange. Keep 255 visible palette entries; each is observed source.
special=[]
v,m=images['heartitem']
from collections import Counter
for c,n in Counter(map(int,v[m])).most_common(18):
 if ((c&31)>((c>>5)&31)+4) and c not in special:special.append(c)
v,m=images['treetop0']
for c,n in Counter(map(int,v[m])).most_common(18):
 if c not in special:special.append(c)
import re
common=list(map(int,np.fromfile(A/'obj-palette-v11.bin',dtype='<u2')))[1:]
assert len(common)==255
pal=[0]+common+[0]*(255-len(common))
lookup={c:i+1 for i,c in enumerate(common)}
def vec(n):return np.array([n&31,n>>5&31,n>>10&31],dtype=np.int16)
tab=np.stack([vec(x) for x in common])
for c in cnt:
 if c not in lookup:lookup[c]=int(np.argmin(np.sum((tab-vec(c))**2,axis=1)))+1
header=['#pragma once','#include "assets.h"','typedef struct {const unsigned int *tiles;int width,height,shape,size,ax,ay,l,t,r,b;} ObjPose;','extern const u16 obj_palette[256];']
c=['#include "obj_assets.h"','const u16 obj_palette[256]={'+','.join(map(str,pal))+'};']
for tag,n,ax,ay,size in names:
 v,mask=images[tag]
 # Trim only fully transparent external rows/columns, preserving every
 # opaque source pixel and compensating the contact anchor exactly.
 yy,xx=np.nonzero(mask);x0,y0,x1,y1=int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)
 v=v[y0:y1,x0:x1];mask=mask[y0:y1,x0:x1];ax-=x0;ay-=y0
 # Use the smallest legal GBA rectangle that fits all actual source pixels.
 shapes=[(8,8,0,0),(16,16,0,1),(32,32,0,2),(64,64,0,3),(16,8,1,0),(32,8,1,1),(32,16,1,2),(64,32,1,3),(8,16,2,0),(8,32,2,1),(16,32,2,2),(32,64,2,3)]
 h0,w0=mask.shape;w,h,shape,sz=min((e for e in shapes if e[0]>=w0 and e[1]>=h0),key=lambda e:e[0]*e[1])
 a=np.zeros((h,w),dtype=np.uint8)
 for y,x in zip(*np.nonzero(mask)):a[y,x]=lookup[int(v[y,x])]
 assert np.array_equal(a[:mask.shape[0],:mask.shape[1]]>0,mask)
 ordered=b''.join(a[y:y+8,x:x+8].tobytes() for y in range(0,h,8) for x in range(0,w,8))
 words=np.frombuffer(ordered,dtype='<u4')
 c.append(f'const unsigned int {tag}_obj_tiles[{len(words)}]={{'+','.join(map(str,words.tolist()))+'};')
 yy,xx=np.nonzero(mask);l,t,r,b=xx.min(),yy.min(),xx.max()+1,yy.max()+1
 c.append(f'const ObjPose {tag}_obj={{{tag}_obj_tiles,{w},{h},{shape},{sz},{ax},{ay},{l},{t},{r},{b}}};')
 header.append(f'extern const ObjPose {tag}_obj;')
 print(tag, 'opaque',int(mask.sum()),'size',size)
(P/'src/obj_assets.c').write_text('\n'.join(c)+'\n');(P/'src/obj_assets.h').write_text('\n'.join(header)+'\n')
print('Source RGB555 colors',len(cnt),'OBJ palette visible colors',len(common))
