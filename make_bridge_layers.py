"""Source-evidence scrolling environment.
Terrain is extracted from registered original footage at the native grid.
Background is reconstructed from visible clouds/mountain samples, no new
abstract art. Missing source pixels are approximated only for scenery;
collision is separate and limited to observed geometry.
"""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage
from restore_overlay import fill_overlay,MASK
P=Path(__file__).parent;R=P.parent/'native-gba-v03-prep';A=P/'assets'
world=np.asarray(Image.open(A/'bridge-world.png').convert('RGB')).copy()
H,W=world.shape[:2];WY=-118
fg=np.zeros((H,W),bool)
def poly(points):
 im=Image.new('L',(W,H),0);ImageDraw.Draw(im).polygon([(x,y-WY) for x,y in points],fill=255)
 return np.asarray(im)>0
def warmmask():
 ar=world.astype(np.int16);r,g,b=np.moveaxis(ar,-1,0)
 return ((r>b+3)|(g>b+3)|(np.max(ar,axis=2)<74))
warm=warmmask()
# Preserve exact captured source pixels, using traced contours. Alpha selection
# removes blue backdrop only near foliage/rope boundaries; never draws new art.
main=poly([(0,141),(23,132),(42,128),(65,131),(73,142),(89,150),(103,150),(130,145),(146,148),(159,140),(171,144),(182,154),(179,160),(0,160)])
fg|=main
fg|=poly([(80,86),(151,86),(151,95),(145,104),(133,111),(128,151),(140,158),(88,158),(82,150),(91,119),(88,107),(81,99)])
fg|=poly([(161,108),(184,108),(187,117),(176,129),(176,146),(165,146),(166,129),(161,124)])
# Trees and the source hillside edge: alpha by color against the captured sky.
fg|=poly([(0,62),(26,65),(49,110),(56,141),(38,160),(0,160)])&warm
fg|=poly([(184,116),(218,129),(231,159),(163,159)])&warm
# Floating shelf and wooden bridge; rope silhouette kept from observed pixels.
fg|=poly([(185,39),(240,38),(243,43),(233,53),(217,60),(198,58),(187,51)])
fg|=poly([(229,37),(360,37),(360,47),(354,54),(230,56)])&warm
# Source next ledge and its tree.
fg|=poly([(349,40),(370,37),(392,34),(411,32),(433,26),(448,21),(461,24),(467,31),(466,44),(458,52),(451,66),(442,81),(429,109),(425,131),(351,131),(348,48)])
fg|=poly([(354,-32),(383,-30),(407,33),(397,41),(353,41)])&warm
# Distant observed next cliff (not collidable in this milestone).
fg|=poly([(520,-24),(540,-28),(565,-30),(590,-20),(610,-22),(640,-16),(640,100),(562,100),(552,68),(533,29),(518,-10)])
# Only expose the upper floating ledge as distant scenery (later route not active).
fg|=poly([(382,-78),(469,-75),(466,-66),(447,-57),(408,-58),(389,-68)])
# Restrict tracing edge to observed warm/green/dark terrain pixels.
# Fill closed interior holes to retain gray stone highlights without dragging
# large rectangles of sky/parallax into the terrain plane.
near=ndimage.binary_dilation(warm,iterations=1)
fg=ndimage.binary_fill_holes(ndimage.binary_closing(fg&near,iterations=1))
# Limit source terrain to actually observed pixels; no unseen data used as collision.
seen=np.array(Image.open(A/'bridge-world-coverage.png'))>0
fg &= seen
terrain=np.zeros((H,W,4),np.uint8);terrain[:,:,:3]=world;terrain[:,:,3]=fg*255
Image.fromarray(terrain).save(A/'bridge-terrain.png')
# Derive contiguous backdrop from observed source frame 123.5. Remove moving
# Sia, the gem and foreground objects by alpha/evidence masks, not drawing.
b=np.array(Image.open(P.parent/'analysis/start/123.5.png').convert('RGB').resize((240,160),Image.Resampling.NEAREST))
b=fill_overlay(b)
# Use another actual source frame for areas where the first is covered by
# foreground. Source 124.2 lower sky/mountain is exposed through the bridge.
d=np.array(Image.open(R/'ledge-frames/124.2.png').convert('RGB'))
d=fill_overlay(d)
# World sky image behind the bridge: pick observed source colors by row.
# Right/left crops are chosen away from the character, gem, and foreground.
clean=b.copy()
# The broad source sky above characters is directly exposed in the clip.
# Complete its blue lower field with reflected *visible sky strips*, then
# composite the actual observed mountain/cloud strip from the same frame.
# Reflection and the vertical join are scenery approximations, not recovered
# pixels. All visible terrain remains the source-derived foreground layer.
def mirror_repeat(a,width):
 return np.concatenate([a,a[:,::-1]]*10,axis=1)[:,:width]
# Top sky is a genuine clean recording region after overlay restoration.
top=b[:57]
# Use a clean 40-pixel strip on the left of the jump pose, excluding sword.
strip=b[57:97,0:38]
mid=mirror_repeat(strip,240)
clean[:57]=top
clean[57:97]=mid
# Source cloud/mountain region, under the bridge and clear of the terrain.
mount=b[117:160,67:211]
bottom=mirror_repeat(mount,240)
# Blend only the join in inferred parallax placement, no terrain art edited.
for yy in range(97,117):
 k=(yy-97)/20
 clean[yy]=np.round((1-k)*np.median(mid[-4:],axis=(0,1))+k*ndimage.gaussian_filter(bottom[0].astype(np.float32),sigma=(2.0,0))).astype(np.uint8)
clean[117:160]=bottom
backdrop=np.concatenate([clean,clean[:,::-1]],axis=1)
Image.fromarray(backdrop).save(A/'bridge-parallax.png')
# QA composite at camera positions based on actual game reference.
for k,(cx,cy) in enumerate([(0,0),(92,-52),(176,-62),(272,-62)]):
 # Original source scaling retained for terrain. Backdrop placement is
 # approximate and deliberately does not follow foreground collision.
 bx=cx//4;by=0
 bg=Image.fromarray(backdrop[:,bx:bx+240].copy()).convert('RGBA')
 layer=Image.fromarray(terrain).crop((cx,cy-WY,cx+240,cy-WY+160))
 bg.alpha_composite(layer);bg.convert('RGB').save(A/f'bridge-preview-{k}.png')
print('foreground visible source pixels',fg.sum())
