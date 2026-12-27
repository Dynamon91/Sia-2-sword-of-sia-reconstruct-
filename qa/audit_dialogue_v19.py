"""Measure actual native output against the revised source alpha/palette."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json
P=Path(__file__).resolve().parent.parent
a=np.fromfile(P/'bridge_data/ui_data.bin',np.uint8).reshape(31,160,240)
palette=np.fromfile(P/'bridge_data/palette.bin',dtype='<u2').astype(np.int32)
rgb=np.stack([(palette&31)*255//31,((palette>>5)&31)*255//31,((palette>>10)&31)*255//31],-1)
pages=[(f'energy-tutorial-{i+1}',i) for i in range(5)]+[(f'climb-lever-tutorial-{i+1}',12+i) for i in range(2)]+[(f'checkpoint-tutorial-{i+1}',14+i) for i in range(2)]+[(f'summit-tutorial-{i+1}',17+i) for i in range(3)]+[(f'ridge-magic-tutorial-{i}',20+i) for i in range(5)]+[(f'skyway-owl-tutorial-{i}',26+i) for i in range(3)]
total=pixels=0
for name,i in pages:
 im=np.array(Image.open(P.parent/'native-gba-v19-chain/qa'/f'{name}.png').convert('RGB')).astype(int)
 m=a[i]!=0;e=rgb[a[i]];err=np.max(abs(im-e),-1)
 count=int((m&(err>12)).sum());total+=count;pixels+=int(m.sum())
 print(name,int(m.sum()),'deviations',count)
assert total==0,total
print('20 pages; total opaque native UI pixels',pixels,'deviations above 12/255',total)
# Actual before/after gameplay screenshot, not a mockup. Use normal controller
# captures from both verified ROMs. Show native image at exact integer 2x.
names=['energy-tutorial-1','energy-tutorial-2','energy-tutorial-3','summit-tutorial-2','skyway-owl-tutorial-0','climb-lever-tutorial-1']
out=Image.new('RGB',(960,50+len(names)*340),'#1c2934');d=ImageDraw.Draw(out)
d.text((12,10),'v0.18 (before)',fill='white');d.text((492,10),'v0.19 (refined source lettering)',fill='white')
for j,n in enumerate(names):
 y=50+j*340
 d.text((12,y-17),n.replace('-',' '),fill='white')
 for k,v in enumerate(['native-gba-v18-review','native-gba-v19-chain']):
  im=Image.open(P.parent/v/'qa'/f'{n}.png').convert('RGB').resize((480,320),0);out.paste(im,(k*480,y))
out.save(P/'Lady-Sia-2-v0.19-native-comparison.png')
