"""Source HUD 3, 4 and 5, traced alpha, no redrawing."""
from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np
P=Path(__file__).parent;a=np.load(P/'reference-frames/frames.npy')
points={3:[(5,7),(7,6),(10,6),(12,7),(12,10),(10,11),(12,12),(12,18),(11,20),(6,20),(5,18),(5,16),(7,15),(8,17),(9,17),(9,14),(7,14),(7,12),(9,11),(8,10),(5,10)],4:[(9,6),(12,6),(13,8),(12,15),(11,16),(11,20),(8,20),(7,18),(7,16),(5,16),(5,12),(7,9)],5:[(7,6),(12,6),(12,11),(9,11),(9,10),(8,12),(12,13),(12,18),(10,20),(6,20),(5,18),(5,16),(8,16),(9,15),(6,15),(6,11)]}
for n,i in [(3,3972),(4,3999),(5,4149)]:
 im=Image.fromarray(a[i-3804]).crop((125,23,145,48)).convert('RGBA');m=Image.new('L',im.size);ImageDraw.Draw(m).polygon(points[n],fill=255);im.putalpha(m);im.crop((5,5,14,21)).save(P/f'assets/hud-{n}.png')
