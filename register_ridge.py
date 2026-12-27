"""Register adjacent source frames by terrain texture, preserving provenance."""
import numpy as np,json
from scipy.signal import correlate2d, fftconvolve
from PIL import Image,ImageDraw
from pathlib import Path
P=Path(__file__).parent;R=P/'ridge-frames'
frames=np.load(R/'frames.npy');valid=np.ones((160,240),bool);valid[:13]=False;valid[13:32,206:]=False
def masks(a):
 a=a.astype(np.int16);r,g,b=np.moveaxis(a,-1,0)
 m=((r-b>12)|(g-b>8))&(r+g+b>100)&(r+g+b<680)&valid
 grad=np.zeros((160,240),np.int16)
 grad[1:,:]+=np.abs(a[1:,:,:]-a[:-1,:,:]).max(axis=2)
 grad[:,1:]+=np.abs(a[:,1:,:]-a[:,:-1,:]).max(axis=2)
 return m,1+np.minimum(grad,32)/16
def score(a,b,am,bm,w,dx,dy):
 x0=max(0,-dx);x1=min(240,240-dx);y0=max(0,-dy);y1=min(160,160-dy)
 p=a[y0+dy:y1+dy:2,x0+dx:x1+dx:2];q=b[y0:y1:2,x0:x1:2]
 z=am[y0+dy:y1+dy:2,x0+dx:x1+dx:2]&bm[y0:y1:2,x0:x1:2]
 ww=w[y0+dy:y1+dy:2,x0+dx:x1+dx:2]*z
 return float((ww*np.maximum(0,1-np.max(np.abs(p-q),axis=2)/30)).sum())
rows=[dict(frame=6960,x=1571,y=-788,dx=0,dy=0)]
for i in range(1,len(frames)):
 a,b=frames[i-1:i+1];am,w=masks(a);bm,_=masks(b)
 # Exclude dialogue box while active; image registration from visible land above.
 if 7080<=6960+i<=7580:am[102:,:]=False;bm[102:,:]=False
 # Select high-texture land patches, use template correlation for candidate displacements.
 ranks=[]
 for y in range(16,137,16):
  for x in range(8,201,24):
   m=am[y:y+24,x:x+32];g=w[y:y+24,x:x+32]
   if m.sum()>100:ranks.append(((m*g).sum(),x,y))
 ranks.sort(reverse=True);cands={(0,0)}
 for _,x,y in ranks[:12]:
  x0=max(0,x-30);y0=max(0,y-30);x1=min(240,x+62);y1=min(160,y+54)
  t=a[y:y+24,x:x+32];s=b[y0:y1,x0:x1]
  s=s.astype(np.float32);t=t.astype(np.float32)
  cross=sum(fftconvolve(s[:,:,k],t[::-1,::-1,k],mode='valid') for k in range(3))
  ss=fftconvolve((s*s).sum(axis=2),np.ones(t.shape[:2],np.float32),mode='valid')
  mat=(ss+(t*t).sum()-2*cross)/np.sqrt(np.maximum(ss*(t*t).sum(),1))
  for n in range(2):
   yy,xx=np.unravel_index(np.argmin(mat),mat.shape);dx=x-x0-xx;dy=y-y0-yy
   for u in range(-1,2):
    for v in range(-1,2):cands.add((dx+u,dy+v))
   mat[max(0,yy-2):yy+3,max(0,xx-2):xx+3]=10
 aa=a.astype(np.int16);bb=b.astype(np.int16)
 s,dx,dy=max((score(aa,bb,am,bm,w,dx,dy),dx,dy) for dx,dy in cands)
 prev=rows[-1];rows.append(dict(frame=6960+i,x=prev['x']+dx,y=prev['y']+dy,dx=dx,dy=dy,score=round(s,1)))
 if i%15==0:print(rows[-1],flush=True)
(R/'camera.json').write_text(json.dumps(rows,indent=2,default=int))
# Median image then medoid, restricted to unmasked portions.
minx=min(r['x'] for r in rows);miny=min(r['y'] for r in rows);maxx=max(r['x'] for r in rows)+240;maxy=max(r['y'] for r in rows)+160
W=maxx-minx;H=maxy-miny
# use sparse frame sampling, then build each row separately to reduce memory.
out=np.zeros((H,W,4),np.uint8);prov=np.full((H,W),-1,np.int32)
for y in range(H):
 arr=[];ids=[]
 for i,r in enumerate(rows):
  sy=y+miny-r['y'];sx=r['x']-minx
  if sy<13 or sy>=160 or 7700<=r['frame']<=7810 or (7080<=r['frame']<=7580 and sy>=102):continue
  q=np.full((W,3),np.nan,np.float32);mask=valid[sy].copy()
  q[sx:sx+240][mask]=frames[i,sy][mask];arr.append(q);ids.append(r['frame'])
 if not arr:continue
 a=np.asarray(arr);med=np.nanmedian(a,axis=0);dist=np.nansum(abs(a-med),axis=-1);dist[~np.isfinite(a[:,:,0])]=np.inf
 k=np.argmin(dist,axis=0);ok=np.isfinite(med[:,0]);xx=np.arange(W)
 out[y,ok,:3]=a[k,xx][ok].astype(np.uint8);out[y,ok,3]=255;prov[y,ok]=np.array(ids)[k[ok]]
Image.fromarray(out).save(R/'mosaic.png');np.save(R/'provenance.npy',prov)
(R/'origin.json').write_text(json.dumps(dict(x=minx,y=miny,width=W,height=H),default=int))
