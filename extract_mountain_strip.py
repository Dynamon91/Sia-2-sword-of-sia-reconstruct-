"""Actual exposed distant ridge/cloud strip from user footage at 270.5s."""
from pathlib import Path
from PIL import Image
import numpy as np
P=Path(__file__).parent;a=np.load(P/'skyway-frames/frames.npy')
q=a[round((270.5-264)*30),136:160].copy()
for y in range(3):
 for x in range(60,112):
  r,g,b=map(int,q[y,x])
  if r>b+8 or min(r,g,b)<90:q[y,x]=q[y,120+(x%12)]
v=q.astype(float)
for x in range(8):
 t=(x+1)/9;a0=v[:,x].copy();b0=v[:,-1-x].copy();mid=(a0+b0)/2;v[:,x]=mid*(1-t)+a0*t;v[:,-1-x]=mid*(1-t)+b0*t
Image.fromarray(np.clip(v,0,255).astype(np.uint8)).save(P/'assets/distant-mountain-strip.png')
