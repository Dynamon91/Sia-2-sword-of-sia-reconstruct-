"""Audit pixels where source dialogue is opaque against its packed GBA palette.
Real emulator images, not rendered mockups. Quantization tolerance 12/255."""
from pathlib import Path
from PIL import Image
import numpy as np
P=Path(__file__).resolve().parent.parent
a=np.fromfile(P/'bridge_data/ui_data.bin',np.uint8).reshape(31,160,240)
palette=np.fromfile(P/'bridge_data/palette.bin',dtype='<u2').astype(np.int32)
rgb=np.stack([(palette&31)*255//31,((palette>>5)&31)*255//31,((palette>>10)&31)*255//31],-1)
pages=[(f'energy-tutorial-{i+1}',i) for i in range(5)]+[(f'climb-lever-tutorial-{i+1}',12+i) for i in range(2)]+[(f'checkpoint-tutorial-{i+1}',14+i) for i in range(2)]+[(f'summit-tutorial-{i+1}',17+i) for i in range(3)]+[(f'ridge-magic-tutorial-{i}',20+i) for i in range(5)]+[(f'skyway-owl-tutorial-{i}',26+i) for i in range(3)]
total=[0,0];pixels=0
for name,i in pages:
 m=a[i]!=0;e=rgb[a[i]];pixels+=int(m.sum())
 counts=[]
 for version in [17,18]:
  im=np.asarray(Image.open(P.parent/f'native-gba-v{version}-chain/qa/{name}.png').convert('RGB')).astype(int)
  err=np.max(abs(im-e),-1);counts.append(int((m&(err>12)).sum()))
 print(name,int(m.sum()),'prior occluded/different',counts[0],'now',counts[1])
 total[0]+=counts[0];total[1]+=counts[1]
print('20 pages; total opaque UI pixels',pixels,'prior deviations',total[0],'new deviations',total[1])
assert total[1]==0,total
