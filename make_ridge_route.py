"""Registered source ridge, pedestal, boar terrace and ladder.
Foreground shapes trace actual source geometry; no arbitrary textures."""
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import json,numpy as np
P=Path(__file__).parent;R=P/'ridge-frames';A=P/'assets'
Y=-960;H=1120;W=2300
old=np.asarray(Image.open(P.parent/'native-gba-v09/assets/bridge-terrain.png').convert('RGBA'));out=np.zeros((H,W,4),np.uint8);out[-860-Y:-860-Y+old.shape[0],:old.shape[1]]=old
# Source checkpoint pine is the same visibly swaying conifer design. Remove
# its baked crown; the source tree sprites render at the original trunk.
out[-704-Y:-634-Y,1060:1111,3]=0
m=np.asarray(Image.open(R/'mosaic.png').convert('RGBA'));o=json.load(open(R/'origin.json'));X0=o['x'];Y0=o['y']
def poly(points):
 im=Image.new('L',(m.shape[1],m.shape[0]));ImageDraw.Draw(im).polygon([(x-X0,y-Y0) for x,y in points],fill=255);return np.asarray(im)>0
r,g,b=np.moveaxis(m[:,:,:3].astype(int),-1,0);warm=(r>b+2)|(g>b+3)|(m[:,:,:3].max(axis=-1)<95)
# Source terrace carries a rock statue and a thin elevated pedestal.
terrace=poly([(1705,-689),(1730,-691),(1785,-690),(1797,-690),(1806,-691),(1827,-689),(1838,-686),(1850,-682),(1863,-680),(1890,-680),(1930,-680),(1970,-680),(2010,-682),(2060,-680),(2100,-680),(2140,-679),(2174,-678),(2185,-672),(2181,-650),(2180,-619),(1705,-619)])
pedestal=poly([(1798,-718),(1804,-721),(1820,-723),(1838,-722),(1848,-718),(1851,-713),(1845,-708),(1834,-704),(1830,-696),(1833,-684),(1836,-673),(1837,-653),(1833,-638),(1816,-635),(1808,-651),(1805,-671),(1807,-685),(1810,-698),(1805,-704),(1800,-709)])
statue=poly([(1727,-690),(1731,-700),(1739,-707),(1738,-714),(1744,-719),(1743,-724),(1748,-725),(1754,-716),(1755,-707),(1761,-699),(1770,-694),(1773,-690)])
# Bare source sky islands; source trees and rock silhouettes.
island1=poly([(1738,-858),(1768,-858),(1766,-853),(1758,-840),(1747,-837),(1738,-840)])
island2=poly([(1796,-858),(1839,-858),(1835,-850),(1824,-843),(1813,-847),(1806,-850),(1797,-854)])
island3=poly([(1879,-859),(1948,-859),(1948,-845),(1953,-835),(1948,-822),(1939,-813),(1930,-802),(1920,-797),(1910,-804),(1900,-817),(1894,-829),(1885,-841)])
stones=poly([(1988,-682),(1991,-690),(2000,-695),(2006,-693),(2011,-688),(2017,-694),(2026,-694),(2036,-690),(2040,-682),(2034,-678),(1988,-678)])
upper=poly([(1968,-830),(1974,-834),(1998,-835),(2008,-830),(2019,-830),(2019,-822),(2006,-814),(1991,-814),(1974,-819),(1968,-824)])|poly([(2117,-833),(2140,-835),(2160,-836),(2180,-834),(2200,-832),(2204,-823),(2193,-814),(2179,-811),(2166,-813),(2155,-808),(2143,-814),(2127,-818),(2118,-824)])
bridge=poly([(2000,-831),(2119,-831),(2120,-825),(2110,-822),(2102,-825),(2090,-821),(2081,-826),(2067,-821),(2057,-825),(2043,-821),(2031,-825),(2020,-819),(2010,-825),(2000,-824)])
ladder=poly([(2119,-820),(2142,-820),(2142,-679),(2119,-679)])
tree=poly([(2119,-903),(2126,-897),(2132,-891),(2134,-884),(2139,-884),(2141,-877),(2147,-877),(2152,-868),(2159,-863),(2165,-855),(2168,-845),(2158,-840),(2155,-836),(2154,-833),(2148,-839),(2137,-840),(2130,-844),(2127,-853),(2124,-860),(2123,-869),(2118,-880),(2122,-886),(2119,-892)])
cliff=poly([(2200,-918),(2232,-918),(2242,-896),(2243,-868),(2239,-850),(2239,-825),(2245,-800),(2239,-781),(2242,-758),(2234,-739),(2237,-718),(2230,-698),(2222,-674),(2225,-655),(2220,-619),(2170,-619),(2176,-656),(2180,-675),(2173,-687),(2176,-703),(2183,-719),(2185,-738),(2188,-755),(2195,-774),(2196,-792),(2192,-805),(2198,-820),(2190,-840),(2198,-860),(2195,-876),(2200,-897)])
fg=(terrace|pedestal|statue|island1|island2|island3|stones|upper|bridge|ladder|cliff)&warm
fg|=(terrace|cliff)&(m[:,:,3]>0)&(m[:,:,:3].max(axis=-1)<120)
fg=ndimage.binary_closing(fg,iterations=1)
# Replace only the newly revealed part of the old far shelf, preserving
# previous environment and old save checkpoints.
out[:(-620-Y),1725:1840,3]=0
dst=out[Y0-Y:Y0-Y+m.shape[0],X0:X0+m.shape[1]]
mask=fg&(m[:,:,3]>0);dst[mask,:3]=m[mask,:3];dst[mask,3]=255
# Use actual unobstructed pedestal from frame 234.0. Trace its cap, avoiding
# the perched bird at right, and use nearby observed rock for occluded pixels.
frames=np.load(R/'frames.npy');cam=json.load(open(R/'camera.json'))
def patch(t,points):
 i=round((t-232)*30);q=frames[i];cx=cam[i]['x'];cy=cam[i]['y'];im=Image.new('L',(240,160));ImageDraw.Draw(im).polygon(points,fill=255);mm=np.asarray(im)>0
 rr=out[cy-Y:cy-Y+160,cx:cx+240]
 if rr.shape[:2]!=(160,240):return
 rr[mm,:3]=q[mm,:3];rr[mm,3]=255
patch(234.0,[(126,74),(136,72),(151,70),(154,74),(162,76),(177,73),(178,78),(175,82),(165,85),(151,87),(141,85),(132,82)])
# Clean the small occluded bird footprint by same source cap texture,
# and remove stray dark dialogue line pixels outside the platform.
for x in range(1827,1843):
 for y in range(-724,-715):
  if y>=-721 and out[y-Y,x,3]:out[y-Y,x]=out[y-Y,1821]
# Fill observed continuous dark stone below the loamy terrace into the
# last unobstructed viewport rows. Donor is from same rock, not new artwork.
for x in range(1725,2183):
 for y in range(-645,-609):
  if out[y-Y,x,3]==0:
   d=out[-648-Y,x]
   if d[3]:out[y-Y,x]=d
# Clear blue source HUD medoid ghost at bottom of continuous solid ground.
# Original lower rock interiors are a nearly uniform observed dark brown.
# Use the most frequent actual warm-dark RGB sample rather than stretching
# a texture row vertically (which would create visible stripes).
don=m[-648-Y0:-625-Y0,1840-X0:2050-X0,:3].reshape(-1,3)
zz=don[(don.max(1)<100)&(don.min(1)>25)&(don[:,0]>=don[:,2])]
vals,counts=np.unique(zz,axis=0,return_counts=True);stone=vals[counts.argmax()]
out[-646-Y:-609-Y,1840:2181,:3]=stone
out[-646-Y:-609-Y,1840:2181,3]=255
for wx in range(1803,1849):
 for wy in range(-723,-716):
  q=out[wy-Y,wx]
  if q[3] and q[:3].max()<95 and out[-716-Y,wx,3]:out[wy-Y,wx]=out[-716-Y,wx]
# Remove the source skeleton and heart HUD ghosts from static terrain;
# real actors are rendered separately, independently.
out[-864-Y:-831-Y,2045:2087,3]=0
for wx in range(2045,2087):
 for wy in range(-832,-826):
  if out[wy-Y,wx,3]==0:out[wy-Y,wx]=out[wy-Y,2030+(wx%13)]
# Record actual visible rope/bridge top at this spot using source clear wood.
# No source avatar or recorder banner is drawn.
Image.fromarray(out).save(A/'bridge-terrain.png')
bg=Image.open(A/'bridge-parallax.png').convert('RGBA').crop((0,0,240,160))
preview=Image.new('RGB',(960,640))
for i,(cx,cy) in enumerate([(1680,-790),(1740,-820),(1930,-790),(2014,-919)]):
 base=bg.copy();base.alpha_composite(Image.fromarray(out).crop((cx,cy-Y,cx+240,cy-Y+160)))
 preview.paste(base.convert('RGB').resize((480,320),0),(i%2*480,i//2*320))
preview.save(A/'ridge-route-preview.png')
