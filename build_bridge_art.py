"""Assemble the first bridge atlas from recorded source observations.
Static world medoid + aligned clean patches; no generated character art.
Unobserved background is filled using nearby exposed source colors only,
never used as collision. Camera/parallax remain an approximation.
"""
from pathlib import Path
import numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage
from restore_overlay import fill_overlay,MASK
P=Path(__file__).parent;R=P.parent/'native-gba-v03-prep';A=P/'assets'
origin=json.loads((R/'first-bridge-mosaic-origin.json').read_text())
m=np.array(Image.open(R/'first-bridge-mosaic-observed.png').convert('RGBA'))
WY=-118; W=640; H=278
canvas=np.zeros((H,W,3),np.uint8);seen=np.zeros((H,W),bool)
rows=min(m.shape[0],H);cols=min(m.shape[1],W)
canvas[:rows,:cols]=m[:rows,:cols,:3];seen[:rows,:cols]=m[:rows,:cols,3]>0
# Original opening view: actual clean terrain and visible background from v0.2.
opening=np.array(Image.open(P.parent/'native-gba-v02/assets/opening-background.png').convert('RGB'))
opening=fill_overlay(opening)
canvas[-WY:-WY+160,:240]=opening;seen[-WY:-WY+160,:240]=True
# The opening picture contains the recorded stone shelf at x186..240,
# but if later source evidence reveals more bridge pixels at x230+, use them.
canvas[0:-WY+80,230:240]=m[0:-WY+80,230:240,:3]
seen[0:-WY+80,230:240]=m[0:-WY+80,230:240,3]>0
track=json.loads((R/'first-bridge-refined-camera.json').read_text())
def patch(t,rect):
 f=round(t*30);r=track[f-3672];x0,y0,x1,y1=rect
 im=np.array(Image.open(R/'ledge-frames'/f'{t:.1f}.png').convert('RGB'))
 sx=x0-r['x'];sy=y0-r['y'];ex=x1-r['x'];ey=y1-r['y']
 assert 0<=sx<ex<=240 and 0<=sy<ey<=160,(t,rect,sx,sy,ex,ey)
 valid=~MASK[sy:ey,sx:ex]
 q=canvas[y0-WY:y1-WY,x0:x1];q[valid]=im[sy:ey,sx:ex][valid]
 seen[y0-WY:y1-WY,x0:x1]|=valid
# Source reveals the exact gem area when the bridge gem has been collected.
patch(125.0,(284,11,308,32))
# Source reveals the birds' resting terrain once they flew away. No bird
# or player painted into the playable world; birds are separate sprites.
patch(126.7,(406,17,466,49))
# Upper floating shelf is a genuinely observed, distant foreground prop.
# Its actor is not in this tested route. Clear earlier dialogue/HUD ghost
# pixels only in sky, using other source background samples from same row.
# Known scene foreground polygon ranges, retained pixel-for-pixel.
fg=np.zeros((H,W),bool)
def poly(points):
 im=Image.new('L',(W,H),0);ImageDraw.Draw(im).polygon([(x,y-WY) for x,y in points],fill=255)
 return np.asarray(im)>0
fg |= poly([(0,62),(52,110),(70,140),(82,149),(160,143),(185,160),(0,160)])
fg |= poly([(79,85),(151,85),(153,105),(139,154),(99,160),(80,109)])
fg |= poly([(141,107),(185,106),(188,150),(146,160)])
fg |= poly([(185,37),(239,37),(246,48),(223,61),(195,58),(184,50)])
fg |= poly([(228,36),(362,36),(362,48),(350,54),(230,52)])
fg |= poly([(348,31),(405,31),(432,22),(466,20),(470,46),(459,64),(438,97),(424,133),(350,143)])
fg |= poly([(350,-33),(382,-33),(404,33),(367,56),(349,36)])
fg |= poly([(382,-86),(471,-86),(472,-57),(413,-55),(381,-67)])
# Eliminate uncovered areas and possible actor/HUD ghosts from sky only.
# Opening reference is source-derived and already clean of Sia/HUD.
ghost=np.zeros((H,W),bool)
# In the early montage the dialogue region overlapped the old opening view;
# replacement above covers its known lower-area pixels. Remaining source
# medoid ghost near first jump / HUD is excluded in the background layer.
ghost[(0-WY):(83-WY),78:150]=True
# Preserve the opening sky that is directly visible in the source.
ghost[(0-WY):(83-WY),:230]=False
# Recorded count HUD may appear in source medoid sky, exclude only small
# known floating elements; direct clean patch for the bridge gem above.
ghost[(-20-WY):(8-WY),275:309]=True
ghost[(-112-WY):(-91-WY),360:405]=True
# Missing pixels get background color sampled from actual observed sky/
# mountain pixels, never used for collision. Warm rock/vegetation are
# excluded from this donor set so unknown regions do not become cliffs.
s=canvas.astype(np.int16);rr,gg,bb=np.moveaxis(s,-1,0)
donor=seen&~fg&~ghost&(bb>=rr-14)&(bb>=gg-10)&((rr+gg+bb)>120)
missing=~seen|(ghost&~fg)
_,idx=ndimage.distance_transform_edt(~donor,return_indices=True)
recovered=canvas[idx[0],idx[1]]
canvas[missing]=recovered[missing]
# Smooth only inferred sky fill to avoid nearest-pixel bands. Known source
# geometry remains unaltered and separately defined by collision samples.
smooth=ndimage.gaussian_filter(canvas.astype(np.float32),sigma=(2.0,2.0,0))
canvas[missing]=np.clip(np.round(smooth[missing]),0,255).astype(np.uint8)
Image.fromarray(canvas).save(A/'bridge-world.png')
Image.fromarray((seen*255).astype(np.uint8)).save(A/'bridge-world-coverage.png')
print('atlas',canvas.shape,'observed',int(seen.sum()),'inferred background',int(missing.sum()))
