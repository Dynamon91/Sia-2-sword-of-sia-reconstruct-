"""Upper shelf, original wooden bridge and rocky rise using registered source
medoid pixels. Contour mask excludes source HUD, moving actors and scenery.
The later source range is intentionally limited to the plateau before the
energy-ball tutorial, rather than inventing the next area."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
P=Path(__file__).parent;R=P/'next-frames';A=P/'assets'
Y=-360;H=520;W=960
out=np.zeros((H,W,4),np.uint8)
old=np.array(Image.open(P.parent/'native-gba-v04/assets/bridge-terrain.png').convert('RGBA'))
out[-280-Y:-280-Y+old.shape[0]]=old
# Later exposed sky rules out the earlier inferred roof extension in these
# upper regions. Preserve v0.4 lower route, including the actual root tips.
out[:(-155-Y),500:,3]=0
m=np.array(Image.open(R/'mosaic.png').convert('RGBA'));origin=json.load(open(R/'origin.json'));X0=origin['x'];Y0=origin['y']
def poly(points):
 im=Image.new('L',(m.shape[1],m.shape[0]));ImageDraw.Draw(im).polygon([(x-X0,y-Y0) for x,y in points],fill=255);return np.asarray(im)>0
r,g,b=np.moveaxis(m[:,:,:3].astype(int),-1,0);warm=(r>b+2)|(g>b+3)|(m[:,:,:3].max(axis=-1)<90)
# Original shelf and bridge, including rope/slats and source stone silhouette.
shelf=poly([(338,-181),(370,-182),(411,-182),(462,-182),(496,-177),(496,-164),(487,-156),(460,-153),(438,-154),(417,-151),(393,-161),(369,-150),(349,-158),(341,-173)])&warm
bridge=poly([(494,-176),(513,-175),(532,-173),(551,-171),(553,-164),(545,-160),(537,-155),(529,-164),(514,-164),(512,-153),(508,-163),(494,-163)])&warm
# Massive rock slope from bridge to sign plateau, all visible source stone.
rise=poly([(550,-163),(553,-169),(569,-174),(583,-183),(595,-187),(609,-194),(624,-202),(639,-211),(652,-215),(659,-223),(678,-225),(701,-224),(719,-223),(737,-220),(747,-235),(762,-236),(778,-229),(792,-222),(802,-218),(846,-218),(859,-216),(860,-208),(858,-192),(860,-180),(859,-154),(842,-145),(824,-147),(811,-150),(802,-151),(789,-150),(778,-148),(762,-153),(749,-145),(733,-143),(716,-146),(701,-144),(686,-137),(668,-136),(654,-132),(642,-129),(633,-125),(629,-116),(611,-112),(602,-116),(587,-104),(565,-110),(557,-130),(553,-149)])
# Edge alpha follows original warm vegetation/terrain; interior holes filled
# only where surrounded by source terrain, never by the black recording area.
rise=ndimage.binary_fill_holes(ndimage.binary_closing(rise&warm,iterations=1))
green_tree=poly([(637,-265),(646,-265),(650,-255),(659,-248),(665,-239),(668,-233),(660,-225),(660,-220),(656,-219),(655,-228),(647,-229),(638,-235),(643,-241),(636,-248),(638,-255)])&warm
dead_tree=poly([(738,-270),(760,-270),(769,-244),(766,-233),(757,-218),(740,-218),(734,-241),(735,-260)])&((m[:,:,:3].max(axis=-1)<135)|warm)
sign=poly([(822,-239),(841,-239),(846,-233),(845,-227),(839,-225),(838,-219),(834,-219),(831,-226),(823,-228)])&warm
fg=(shelf|bridge|rise|green_tree|dead_tree|sign)&(m[:,:,3]>0)
# Remove tiny independent medoid edge specks.
lab,n=ndimage.label(fg);ct=np.bincount(lab.flatten());ct[0]=0;fg&=(ct[lab]>=4)|dead_tree|sign
# Upper shelf donor replaces v0.4 surface but not its lower ladder.
out[-195-Y:-149-Y,336:501,3]=0
# Clip mosaic to the atlas. All actual visible colors are directly observed.
sx=max(0,-X0);ex=min(m.shape[1],W-X0);sy=max(0,Y-Y0);ey=min(m.shape[0],Y+H-Y0)
q=m[sy:ey,sx:ex];mm=fg[sy:ey,sx:ex]
dst=out[Y0-Y+sy:Y0-Y+ey,X0+sx:X0+ex];dst[mm,:3]=q[mm,:3];dst[mm,3]=255
# Source ladder top extends to the new shelf, preserve the existing rung
# pixels from the earlier registration where the new medoid did not cover it.
orig=old[-181+280:-149+280,376:405];dst=out[-181-Y:-149-Y,376:405]
miss=(dst[:,:,3]==0)&(orig[:,:,3]>0);dst[miss]=orig[miss]
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'bridge-parallax.png').convert('RGBA').crop((0,0,240,160))
preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(320,-250),(440,-260),(550,-290),(640,-310)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'upper-route-preview.png')
