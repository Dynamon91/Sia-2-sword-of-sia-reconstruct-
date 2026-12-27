"""Re-register source exit-cliff roots and independent final-tree animation.
The uploaded footage is the only donor. Exact visible pixels are retained,
the unseen geometry below the video crop is left unclaimed."""
from pathlib import Path
import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
P=Path(__file__).parent; A=P/'assets'; Q=P/'qa/scenery-v21';Y=-1460
F=np.load(P/'finish-frames/frames.npy',mmap_mode='r')
C=json.load(open(P/'finish-frames/camera.json'))
def crop(t,box):
 i=round((t-355)*30);x,y=C[i]['x'],C[i]['y'];l,u,r,b=box
 assert 0<=l-x<r-x<=240 and 13<=u-y<b-y<=160,(t,box,x,y)
 return F[i,u-y:b-y,l-x:r-x].copy()
def opaque(q):
 p=q.astype(np.int16);r,g,b=np.moveaxis(p,-1,0);mx=p.max(-1)
 return ((r>=b-20)&(g>=b-34)&(mx<158))|((r>b+8)&(g>b-8)&(mx<210))
# Exit cliff underside: polygon in prior version omitted multiple exposed
# roots entirely. Source at 362.5 has no HUD/actors below its cap.
box=(2220,-1222,2325,-1168)
q=crop(362.5,box)
mask=opaque(q)
# The warm, light cap spans the top of the source crop. Keep its actual
# pixels so an opacity threshold cannot cut a false horizontal seam.
rr,gg,bb=np.moveaxis(q.astype(np.int16),-1,0)
mask[:14]|=((rr>bb+7)&(gg>bb+3))[:14]
# Strong colour boundary, but include enclosed dark source rock pixels.
lab,n=ndimage.label(mask,np.ones((3,3)));touch=set(lab[0]);touch.discard(0)
m=np.isin(lab,list(touch));m=ndimage.binary_fill_holes(m)
# Preserve fine edge pixels of original roots that connect to their core.
r,g,b=np.moveaxis(q.astype(np.int16),-1,0)
edge=((r>b-34)&(g>b-50)&(q.max(-1)<156))
m|=ndimage.binary_dilation(m,iterations=1)&edge
# Actual bottom two roots run beyond recording frame; stop at last visible
# sample. Exterior silhouette and sky gaps replace old diagonal polygon.
im=np.array(Image.open(A/'bridge-terrain.png').convert('RGBA'));old=im.copy()
l,u,r,b=box;region=im[u-Y:b-Y,l:r];region[:]=0;region[m,:3]=q[m];region[m,3]=255
# Additional actual ceiling detail at 361.5 was replaced by a jagged broad
# polygon. Restore its lower contour using the unobstructed view at 362.
# Left portion is outside that frame; preserve prior art outside this box.
ce=(2134,-1315,2198,-1279)
q2=crop(362,ce);m2=opaque(q2);lab,n=ndimage.label(m2,np.ones((3,3)));top=set(lab[0]);top.discard(0);m2=ndimage.binary_fill_holes(np.isin(lab,list(top)))
l,u,r,b=ce;reg=im[u-Y:b-Y,l:r];reg[:]=0;reg[m2,:3]=q2[m2];reg[m2,3]=255
Image.fromarray(im).save(A/'bridge-terrain.png')
# Fixed trunk contact; source camera translation removed; exclude separate
# pale rock and floor. Tree sway frames have original silhouettes and are
# rendered at the same world anchor rather than carrying a rock with them.
treebox=(1742,-1372,1796,-1315)
reports=[]
sheet=Image.new('RGB',(960,440),'#547a92');d=ImageDraw.Draw(sheet)
for i,t in enumerate([355,355+5/30,355+10/30]):
 q=crop(t,treebox);p=q.astype(np.int16);r,g,b=np.moveaxis(p,-1,0);mx=p.max(-1)
 m=((g>b+3)|(r>b+8)|(mx<75))&(mx<205)
 # The bright moss-rock is static terrain, not attached to the crown.
 yy,xx=np.indices(m.shape)
 m&=~((yy>=49)&(xx>=39))
 m&=~((yy>=51)&(r>105)&(g>108)&(b<155)&(abs(r-g)<45))
 # Only canopy and trunk connected to the main tree.
 lab,n=ndimage.label(m,np.ones((3,3)));cnt=np.bincount(lab.ravel());cnt[0]=0
 main=cnt.argmax();mask=(lab==main)
 # Preserve genuine small twig fragments if close to source's main shape.
 mask|=(m&(cnt[lab]>=2)&ndimage.binary_dilation(mask,iterations=2))
 rgba=np.dstack([q,mask.astype(np.uint8)*255]);before=Image.open(A/f'final-tree-{i}.png').convert('RGBA')
 Image.fromarray(rgba).save(A/f'final-tree-{i}.png')
 for row,pic in enumerate([before,Image.fromarray(rgba)]):
  pic=pic.resize((pic.width*3,pic.height*3),0);sheet.paste(pic,(i*240,20+row*205),pic)
 d.text((i*240,0),f'Before pose {i}',fill='white');d.text((i*240,205),f'After pose {i}',fill='white')
 reports.append(dict(pose=i,t=t,opaque=int(mask.sum()),source_box=treebox,anchor=[1780,-1315],exact_rgb=True))
sheet.save(Q/'tree-comparison.png')
# Verify the terrain modifications were local and quantify held-out overlap
# where the same source asset is unobscured in independently timed frames.
chg=np.any(im!=old,axis=-1);allowed=np.zeros(chg.shape,bool)
for l,u,r,b in [box,ce]: allowed[u-Y:b-Y,l:r]=True
assert not np.any(chg&~allowed)
l,u,r,b=box;new=im[u-Y:b-Y,l:r]
# Source 362 and 363 overlap but 363 doesn't contain leftmost 16 pixels.
aud=[]
for t,sub in [(362,box),(363,(2236,-1222,2325,-1168))]:
 ref=crop(t,sub);l,u,r,b=sub;now=im[u-Y:b-Y,l:r];prev=old[u-Y:b-Y,l:r]
 # Compare source-confirmed opaque colors, excluding sky pixels.
 target=opaque(ref);lab,n=ndimage.label(target,np.ones((3,3)));top=set(lab[0]);top.discard(0);target=ndimage.binary_fill_holes(np.isin(lab,list(top)))
 def score(a):
  diff=np.max(abs(a[:,:,:3].astype(int)-ref.astype(int)),-1)
  return int(((diff<=24)&(a[:,:,3]>0)&target).sum())
 aud.append(dict(t=t,visible_source_pixels=int(target.sum()),before_close=score(prev),after_close=score(now)))
# Compare before/after source registration with identical solid sky backdrop.
panel=Image.new('RGB',(720,160*3+60),'#283746');d=ImageDraw.Draw(panel)
for i,t in enumerate([362,362.5,363]):
 ix=round((t-355)*30);x,y=C[ix]['x'],C[ix]['y'];panel.paste(Image.fromarray(F[ix]),(0,180*i))
 for j,a in enumerate([old,im]):
  bg=Image.new('RGBA',(240,160),'#547a92');bg.alpha_composite(Image.fromarray(a).crop((x,y-Y,x+240,y-Y+160)))
  panel.paste(bg.convert('RGB'),((j+1)*240,180*i))
 d.text((0,160+180*i),f'{t}: source | before | after',fill='white')
panel.save(Q/'root-comparison.png')
report=dict(changed=int(chg.sum()),added=int(((im[:,:,3]>0)&(old[:,:,3]==0)).sum()),removed=int(((im[:,:,3]==0)&(old[:,:,3]>0)).sum()),tree=reports,heldout=aud,scope='visible source only; collision unchanged')
(Q/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
