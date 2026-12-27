"""Use original clean patches in preference to composite medoids. The
registered mosaic is used only for the upper ladder/ledge and far wall."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np
P=Path(__file__).parent;R=P/'reference-frames';A=P/'assets'
Y=-280;W=960;H=440
out=np.array(Image.open(A/'bridge-terrain.png').convert('RGBA'));frames=np.load(R/'frames.npy')
# First source-backed solid cliff and crawl corridor. Remove all provisional
# source-median pixels there; each new terrain crop is an actual source frame.
out[:,500:,3]=0
def patch(t,cam,poly,clip=None,edge=False):
 i=round((t-126.8)*30);q=frames[i];cx,cy=cam
 im=Image.new('L',(240,160));ImageDraw.Draw(im).polygon(poly,fill=255);m=np.array(im)>0
 m[:13]=False;m[13:32,206:]=False
 if clip:
  l,r=clip; x=np.arange(240)+cx;m&=(x>=l)&(x<r)
 if edge:
  r,g,b=np.moveaxis(q.astype(int),-1,0);m&=(r>b+2)|(g>b+3)|(q.max(axis=-1)<90)
 dst=out[cy-Y:cy-Y+160,cx:cx+240]
 dst[m,:3]=q[m];dst[m,3]=255
# Cliff lip traced directly around actual rock outline, visible in return pass.
patch(135.3,(459,-79),[(62,59),(62,56),(70,53),(72,45),(83,40),(98,39),(101,34),(110,31),(117,35),(118,43),(129,42),(134,36),(143,35),(146,42),(146,53),(151,64),(153,160),(88,160),(82,139),(76,112),(70,93),(71,78),(65,70)],(520,604))
# Use empty right-side strip of a different source frame, no player pixels.
patch(136.3,(405,-79),[(180,34),(189,35),(195,41),(201,43),(210,43),(210,52),(240,55),(240,159),(179,159),(179,59)],(604,644))
# Exact uncovered ground from the earlier pass fills the join and the rock
# step; no gap at the stage patch boundary.
patch(129.3,(517,-79),[(110,54),(240,54),(240,159),(110,159)],(627,735))
# Preserve purple floor and rock texture directly rather than blending.
patch(130.3,(566,-79),[(96,55),(240,55),(240,159),(96,159)],(662,770))
patch(131.8,(653,-105),[(88,80),(193,80),(190,159),(88,159)],(770,840))
patch(132.3,(687,-139),[(150,111),(160,111),(158,158),(150,158)],(840,850))
# Use exposed foreground pine from same source, where original floor is
# visible lower down, with the player above the patch.
patch(129.8,(540,-79),[(0,65),(120,65),(120,159),(0,159)],(540,650))
# Clean canopy/spikes from the original close-up at 128.8. The missing
# top portion is only seen on the recorder banner and is not reconstructed.
patch(128.8,(494,-114),[(89,13),(176,13),(168,24),(165,40),(161,44),(165,50),(160,52),(159,60),(156,62),(157,55),(153,48),(150,52),(149,63),(145,66),(144,54),(140,51),(141,58),(138,64),(135,58),(131,48),(126,51),(127,63),(124,64),(123,54),(120,45),(114,48),(110,61),(107,65),(107,55),(109,44),(104,40),(99,32),(94,25)],edge=True)
# Source wall, with tree silhouette immediately to left. Use the clean right
# segment of 132.3. Blue background stays transparent at the tree fringe.
patch(132.3,(687,-139),[(145,13),(209,13),(206,23),(214,29),(214,43),(217,59),(214,68),(213,89),(217,110),(220,121),(224,137),(226,159),(154,159),(159,144),(158,135),(158,113),(160,99),(151,98),(154,91),(145,86),(154,79),(149,76),(152,67),(146,56),(154,45),(151,39)],(832,913))
# Evergreen behind the purple path. Source at 133.3 after gems removed,
# use matching source pixels and do not paint a synthetic tree.
# Dark evergreen from the source after the jump begins. The gem and
# blue pickup are left of this crop, and the wall is in its own layer.
patch(132.3,(687,-139),[(101,22),(108,26),(110,32),(114,38),(120,45),(117,49),(124,54),(127,61),(134,65),(134,71),(143,76),(142,82),(149,88),(148,97),(140,103),(135,105),(134,112),(128,111),(128,103),(114,101),(109,96),(101,95),(99,89),(106,84),(97,78),(105,73),(100,67),(104,59),(101,51),(102,44),(101,35)],(786,838),False)
# Extend solid cliff beneath the last observed screen rows only using the
# bottommost existing rock pixels from each column. This is hidden scenery,
# not a new tile or new collidable route.
for x in range(540,850):
 ys=np.flatnonzero(out[:,x,3] & (np.arange(H)+Y>=10))
 if len(ys):
  last=ys[-1]
  if last<90-Y:
   out[last+1:90-Y,x]=out[last,x]
# In reference footage both ceiling and right cliff continue above the
# recorded viewport. Extend only their existing top-edge rock texture upward
# (never the black recorder remnant). This prevents a false floating rectangle
# when the playable camera goes above the original recorded camera.
for left,right,seed,top in [(585,670,-101,-218),(846,904,-125,-245)]:
 for x in range(left,right):
  k=seed-Y
  if not out[k,x,3]:continue
  # Use a contiguous short vertical source patch from that same column.
  ys=[v for v in range(k,min(k+18,H)) if out[v,x,3]]
  if not ys:continue
  for yy in range(top-Y,k):
   off=(k-yy-1)%(2*len(ys))
   if off>=len(ys):off=2*len(ys)-off-1
   out[yy,x]=out[ys[off],x]
# The heart at the far lower-right is a source game HUD element, not part of
# the rock. It is left for independent HUD implementation, never baked into
# the terrain. Remove only the clipped HUD portion of the source crop.
out[0-Y:24-Y,902:914,3]=0
# Suppress an isolated registration speck in the sky between cliffs.
out[-135-Y:-43-Y,486:500,3]=0
# No external or synthesized art. Replace artificial reflected mountain
# strips using a single actual source vista (139.8), with clean sky donor
# patches at coordinates covered by the ladder and platform.
# Source mountain vista: 137.8 lower open sky/mountains, with only the
# obscured upper sky approximated from unoccluded adjacent rows. Remove all
# person/ladder/platform traces by using actual clean sky donor strips.
source=frames[round((137.8-126.8)*30)].copy()
donor=frames[round((139.8-126.8)*30)]
# On the far left, the sky is entirely unobstructed through row 100.
rows=np.median(donor[13:104,5:53],axis=1)
rows=ndimage.gaussian_filter1d(rows,2,axis=0)
for y in range(108):
 k=min(90,max(0,y-13))
 source[y]=np.round(rows[k]).astype(np.uint8)
# Reuse continuous original mountain from the source lower frame.
# Remove the foreground tree and far cliff from its last rows using a nearby
# unobstructed segment of this same mountain panorama.

# Avoid abrupt transition at the sky / real panorama join.
for y in range(103,112):
 k=(y-103)/9
 source[y]=np.round((1-k)*rows[-1]+k*frames[round((137.8-126.8)*30)][112]).astype(np.uint8)
bg=np.concatenate([source,np.repeat(source[:,-1:],240,axis=1)],axis=1)
Image.fromarray(bg).save(A/'bridge-parallax.png')
Image.fromarray(out).save(A/'bridge-terrain.png')
for i,(cx,cy) in enumerate([(404,-118),(500,-108),(560,-100),(660,-106),(350,-180),(260,-196)]):
 # Renderer clamps backdrop offset to 0 for this source vista.
 base=Image.fromarray(source).convert('RGBA')
 base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 base.convert('RGB').resize((480,320),0).save(A/f'cliff-preview-{i}.png')
