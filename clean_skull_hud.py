"""Remove pale source background around actual skull counter glyphs.
The spans were manually traced at native resolution from each source glyph.
Keep white/cream digit interiors and the black outline, not the capture box."""
from pathlib import Path
from PIL import Image
import numpy as np
A=Path(__file__).parent/'assets'
spans={
 'one':(30,[(8,12),(7,12),(6,11),(5,11),(5,11),(6,11),(7,10),(7,10),(7,10),(6,10),(6,10),(6,10),(6,10),(7,9)]),
 'two':(30,[(7,12),(6,12),(6,12),(5,12),(5,12),(5,12),(7,12),(7,11),(6,10),(5,11),(5,12),(5,12),(6,12),(8,10)]),
 'three':(29,[(10,13),(10,13),(7,13),(6,13),(6,13),(8,12),(7,13),(6,13),(7,13),(6,12),(7,13),(6,13),(6,12),(6,12),(7,10)])
}
for suffix,(start,rows) in spans.items():
 p=A/f'ui-skull-{suffix}.png';a=np.array(Image.open(p).convert('RGBA'));alpha=a[:,:,3].copy();a[25:49,218:240,3]=0
 for yy,(l,r) in enumerate(rows,start):a[yy,218+l:219+r,3]=alpha[yy,218+l:219+r]
 Image.fromarray(a).save(p)
