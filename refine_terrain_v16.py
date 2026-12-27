"""Re-register source stone pixels, remove only visible cut/mosaic seams.
No painting of hidden detail, no collision changes. Source frames are user supplied.
"""
from pathlib import Path
import numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage
P=Path(__file__).parent;A=P/'assets';Y=-1460
old=np.array(Image.open(A/'bridge-terrain-v15.png').convert('RGBA'));out=old.copy()
f=np.load(P/'finalcliff-frames/frames.npy',mmap_mode='r')
finish=np.load(P/'finish-frames/allframes.npy',mmap_mode='r')
ca=json.load(open(P/'finalcliff-frames/camera.json'));cb=json.load(open(P/'finish-frames/camera.json'))
def frame(t):
 if t<355:
  i=round((t-335)*30);return f[i],ca[i]['x']+30,ca[i]['y']-40
 i=round((t-355)*30);return finish[i],cb[i]['x'],cb[i]['y']
def rock(q):
 q=q.astype(np.int16);r,g,b=np.moveaxis(q,-1,0);mx=q.max(-1)
 return (mx<140)|((r>b+8)&(g>b-8)&(mx<208))|((mx<175)&(abs(b-r)<27)&(abs(r-g)<45))
def ceiling_mask(q,x,y,h):
 q=q[:h];p=q.astype(np.int16);r,g,b=np.moveaxis(p,-1,0);mx=p.max(-1)
 m=rock(q);m[:13]=False;m[:,206:]=False
 # Wide connected stone only. Rope is separately animated as a sprite.
 opened=ndimage.binary_opening(m,np.ones((3,5)))
 lab,n=ndimage.label(opened,np.ones((3,3)));labels=set(lab[14]);labels.discard(0)
 k=ndimage.binary_fill_holes(np.isin(lab,list(labels)))
 # Recover thin edge pixels from actual source, not a smoothed silhouette.
 k=ndimage.binary_dilation(k,np.ones((3,3)))&((mx<155)|((r>b+5)&(mx<218))|((mx<180)&(abs(b-r)<30)))
 k[:13]=False;k[:,206:]=False
 for ax,ay in [(1130,-1343),(1195,-1344),(1263,-1349),(1330,-1345)]:
  if 0<=ax-x<206:
   j=ax-x;k[max(13,ay-y):,max(0,j-2):min(206,j+3)]=False
 return k
def ceiling(region,ts,ref):
 x0,x1,y0,y1=region;d=out[y0-Y:y1-Y,x0:x1];d[:]=0
 obs=np.zeros(d.shape[:2],bool);picked=np.zeros_like(obs)
 # Reliable top rock source colour, not a tiled square swatch.
 q,_,_=frame(ref);samples=q[18:29,75:195].reshape(-1,3)
 vals,n=np.unique(samples,axis=0,return_counts=True);dark=vals[np.argmax(n)]
 if ref>=351:
  q,_,_=frame(ref);samples=q[15:23,106:150].reshape(-1,3);vals,n=np.unique(samples,axis=0,return_counts=True);dark=vals[np.argmax(n)]
 for t in ts:
  q,cx,cy=frame(t);h=80 if t<351 else 48;k=ceiling_mask(q,cx,cy,h)
  L=max(cx,x0);R=min(cx+206,x1);T=max(cy+13,y0);B=min(cy+h,y1)
  if L>=R or T>=B:continue
  sl=(slice(T-y0,B-y0),slice(L-x0,R-x0));ss=(slice(T-cy,B-cy),slice(L-cx,R-cx))
  # Prioritize the clean earliest camera. Later views fill actual gaps;
  # no blend or recolor across sprite line art.
  missing=~obs[sl];p=k[ss]&missing;d[sl][p,:3]=q[ss][p];d[sl][p,3]=255
  picked[sl]|=p;obs[sl]|=True
 # The recorder hides the top band; extend only columns connected to the
 # observed ceiling boundary. Use one actual dark stone value, not rolls
 # of repeated source patches. Never create collision or additional ledges.
 inferred=0
 for j in range(d.shape[1]):
  vv=np.flatnonzero(obs[:,j])
  if len(vv) and d[vv[0],j,3]:
   d[:vv[0],j,:3]=dark;d[:vv[0],j,3]=255;inferred+=vv[0]
 print('ceiling',region,'source opaque',int(picked.sum()),'unseen solid',inferred,'dark',dark.tolist())
 return obs,picked
ceiling((1052,1396,Y,-1326),[342.1667,343.3,343.4,345,347,349],342.1667)
# Source overhead rock above final tan boars was missing completely.
# 353.5/354/354.5 show its full outline without actor or avatar overlay.
ceiling((1510,1680,Y,-1350),[353.5,354,354.5],353.5)
# Re-register the underside of the slope and entire nearby terrace,
# including thin original hanging roots omitted by a clipped polygon.
# Never touch the walkable cap or any actor above it.
x0,x1,y0,y1=1367,1800,-1320,-1208
sub=out[y0-Y:y1-Y,x0:x1];seen=np.zeros(sub.shape[:2],bool);opaque=np.zeros_like(seen)
for t in [349,350.4,350.6,350.8,351,351.2,351.5,352,353.5,354.5,355,355.5,356]:
 q,cx,cy=frame(t);q=q.astype(np.uint8);X=np.arange(240)+cx;YY=np.arange(160)+cy
 floor=np.where(X<1452,-1270-(X-1367)*39/84,-1309)
 # actual source dark/warm foreground segmentation; preserve thin roots
 # by connectivity (not a morphological opening), reject distant hills.
 p=q.astype(np.int16);r,g,b=np.moveaxis(p,-1,0);mx=p.max(-1)
 m=(((mx<140)&(b-r<25))|((r>b+8)&(g>b-8))|((mx<175)&(abs(b-r)<27)&(abs(r-g)<45)))
 valid=(YY[:,None]>=floor[None,:]+8)&(X[None,:]>=x0)&(X[None,:]<x1)&(YY[:,None]>=y0)&(YY[:,None]<y1)
 m&=valid;lab,n=ndimage.label(m,np.ones((3,3)));connected=set(lab[(YY[:,None]>=floor[None,:]+8)&(YY[:,None]<floor[None,:]+20)&valid]);connected.discard(0)
 m=np.isin(lab,list(connected));m=ndimage.binary_fill_holes(m)&valid
 L=max(cx,x0);R=min(cx+240,x1);T=max(cy,y0);B=min(cy+160,y1)
 if L>=R or T>=B:continue
 sl=(slice(T-y0,B-y0),slice(L-x0,R-x0));ss=(slice(T-cy,B-cy),slice(L-cx,R-cx))
 v=valid[ss]&~seen[sl];k=m[ss]&v
 sub[sl][v]=0;sub[sl][k,:3]=q[ss][k];sub[sl][k,3]=255
 seen[sl]|=v;opaque[sl]|=k
print('under-terrace source observed',int(seen.sum()),'source opaque',int(opaque.sum()))
# Remove the pale horizontal strips at the joins of the earlier
# t355/355.5/356 rectangular crops. In each clean source strip the actual
# cap has warm yellow or purple colour, not the blue sky. Preserve the
# true irregular first opaque row, and copy original solid pixels below.
for t,l,rr in [(355,1592,1652),(355.5,1652,1712),(356,1712,1762)]:
 q,cx,cy=frame(t)
 for wx in range(l,rr):
  x=wx-cx;assert 0<=x<62
  z=q[-1324-cy:-1302-cy,x].astype(np.int16);r,g,b=z.T;mx=z.max(-1)
  warm=(r>b+8)|(r>g+9)|((mx<110)&(b-r<25))
  # First 3-row run from the source plateau, not sky noise.
  top=np.flatnonzero(warm[:-2]&warm[1:-1]&warm[2:])
  if not len(top):continue
  i=int(top[0]);out[-1324-Y:-1302-Y,wx]=0
  out[-1324-Y+i:-1302-Y,wx,:3]=z[i:];out[-1324-Y+i:-1302-Y,wx,3]=255
# Assert earlier art untouched outside precise edited rectangles.
allowed=np.zeros(old.shape[:2],bool)
for l,r,t,b in [(1052,1396,Y,-1326),(1510,1680,Y,-1350),(x0,x1,y0,y1),(1592,1762,-1324,-1302)]:allowed[t-Y:b-Y,l:r]=True
assert np.array_equal(old[~allowed],out[~allowed])
changed=np.any(out!=old,axis=-1);assert not np.any(changed&~allowed)
print('changed pixels',int(changed.sum()),'opaque added',int(((old[:,:,3]==0)&(out[:,:,3]>0)).sum()),'opaque removed',int(((old[:,:,3]>0)&(out[:,:,3]==0)).sum()))
Image.fromarray(out).save(A/'bridge-terrain.png')
# Internal side-by-side source/proposed alignment, not a release build.
outim=Image.fromarray(out);oldim=Image.fromarray(old)
test=[340,342.5,344.6,347.5,349.5,351,352,353.5,354.5]
sheet=Image.new('RGB',(960,len(test)*180),'#243343');draw=ImageDraw.Draw(sheet)
for i,t in enumerate(test):
 q,cx,cy=frame(t);sheet.paste(Image.fromarray(q),(0,i*180))
 for j,im in enumerate([oldim,outim]):
  pic=Image.new('RGBA',(240,160),'#547a92');pic.alpha_composite(im.crop((cx,cy-Y,cx+240,cy+160-Y)))
  sheet.paste(pic.convert('RGB'),((j+1)*240,i*180))
 draw.text((725,i*180+30),f'{t:.2f} {cx},{cy}',fill='white')
sheet.save(P/'qa/terrain-source-comparison-v16.png')
