"""Recover actual source outline and core pixels from dialogue-free neighboring
frames. No replacement font, synthesized artwork or changes to portrait/button
geometry. Preserve original RGB at every retained/restored pixel."""
from pathlib import Path
import numpy as np,subprocess,json
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
P=Path(__file__).parent;A=P/'assets';R=P/'qa/letters';R.mkdir(exist_ok=True)
pages=[(f'tutorial-{i}',t,154.5,0) for i,t in enumerate([151.7,152.0,153.1,153.5,154.0])]+[(f'lever-tutorial-{i}',t,177.3,0) for i,t in enumerate([176.3,176.8])]+[(f'checkpoint-tutorial-{i}',t,205.5,0) for i,t in enumerate([204.0,205.0])]+[(f'tiptoe-tutorial-{i}',t,209.9,6) for i,t in enumerate([208.5,209.4,209.7])]+[(f'magic-tutorial-{i}',t,253.,0) for i,t in enumerate([236.,238.4,240.5,246.,251.])]+[(f'companion-tutorial-{i}',t,290.,0) for i,t in enumerate([286.,287.,288.])]
def frame(t):
 data=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(P.parent/'reference/videoplayback.mp4'),'-frames:v','1','-vf','scale=240:160:flags=neighbor','-f','rawvideo','-pix_fmt','rgb24','-'])
 return np.frombuffer(data,np.uint8).reshape(160,240,3).astype(int)
# Last line ends recorded on visible original pages; only these text bands.
ends=[[199,207,199],[199,209,231],[210,239,231],[199,218,237],[198,0,0],[237,237,226],[239,232,0],[239,231,239],[224,231,204],[223,186,239],[222,239,239],[191,0,0],[217,234,217],[239,220,117],[218,120,0],[218,105,0],[218,115,0],[218,203,127],[173,0,0],[193,135,180]]
yy,xx=np.indices((160,240))
refcache={};report={}
for k,(n,t,rt,shift) in enumerate(pages):
 q=np.array(Image.open(A/f'{n}.png').convert('RGBA'));old=q[:,:,3]>0
 if not (R/f'{n}-before.png').exists():Image.fromarray(q).save(R/f'{n}-before.png')
 else:q=np.array(Image.open(R/f'{n}-before.png'));old=q[:,:,3]>0
 src=frame(t);assert np.array_equal(q[:,:,:3],src),n
 if rt not in refcache:refcache[rt]=frame(rt)
 ref=refcache[rt]
 if shift:ref=np.roll(ref,(-1,1),axis=(1,0))
 ref=ref.copy()
 # Last short page shows exactly the same camera without lower lines.
 # These are genuine unobscured pixels, even behind text on white clouds.
 if k<5:ref[118:]=frame(154.0)[118:]
 if 5<=k<7:ref[135:]=frame(176.8)[135:]
 if 9<=k<12:
  ref[101:118]=np.roll(frame(209.733333),-2,axis=1)[101:118]
  ref[118:]=frame(209.7)[118:]
 if 12<=k<17:ref[135:]=frame(246.0)[135:]
 if k in [17,19]:ref[101:150,65:142]=frame(287.0)[101:150,65:142]
 d=np.max(abs(src-ref),-1)
 mx=src.max(-1);mn=src.min(-1);neutral=(mx-mn)<46
 light=(mn>=142)&neutral;dark=(mx<=113)&((mx-mn)<50)
 zone=np.zeros_like(old)
 for row,ex in enumerate(ends[k]):
  if ex:zone|=(yy>=101+16*row)&(yy<119+16*row)&(xx>=70)&(xx<ex)
 # The owl ellipsis has already been isolated; no change.
 if n=='companion-tutorial-1':continue
 # Select high-contrast black source ink near a verified foreground core.
 # In bright sky the missing black edges are more distinct than white fill.
 reach=ndi.binary_dilation(old&zone,iterations=4)&zone
 clean=np.zeros_like(old)
 if k<5:clean[118:150]=True
 if 9<=k<12:clean[118:150]=True
 if 5<=k<7 or 12<=k<17:clean[135:150]=True
 if k in [17,19]:clean[101:150,65:142]=True
 clean &= zone
 # Fully re-segment only where unobscured same-camera source exists.
 # A bright glyph on bright background may be identified by its enclosing
 # changed black outline even where the interior delta is zero.
 exact=((d>22)&(light|dark))&clean
 exact|=ndi.binary_fill_holes(exact)&light&clean
 exact|=(d>35)&neutral&ndi.binary_dilation(exact)&clean
 # small isolated components are compression residue, not letter strokes
 lab,num=ndi.label(exact);cnt=np.bincount(lab.ravel());cnt[0]=0
 exact &= cnt[lab]>=2
 # Verify text core and edge stay supported by foreground change or
 # an enclosed actual light source pixel.
 old=(old&~clean)|exact
 reach=ndi.binary_dilation(old&zone,iterations=2)&zone
 ink=dark&(d>29)&reach
 core=light&(d>24)&reach
 # Recover light core even when chroma/luminance coincides with sky, but
 # require two or more neighboring verified stroke pixels.
 neighbors=ndi.convolve(ink.astype(np.uint8),np.ones((3,3),np.uint8),mode='constant')
 core|=light&(neighbors>=3)&reach
 # Reject dark scene fragments not adjacent to a captured or restored core.
 ink &= ndi.binary_dilation((light&old)|core,iterations=1)
 # Both stroke and core are source pixels, not inferred colors.
 added=(ink|core)&~old&zone&~clean
 m=old|added
 if n=='magic-tutorial-2':
  # Original period after Water: exact four native rows, no other art.
  m[127,115:117]=True;m[128:130,114:118]=True;m[130,115:117]=True
 if n=='tiptoe-tutorial-0':m[133:149,232:]=False

 q[:,:,3]=m*255
 Image.fromarray(q).save(A/f'{n}.png')
 prior=np.array(Image.open(R/f'{n}-before.png'))[:,:,3]>0;report[n]={'added':int((m&~prior).sum()),'removed':int((prior&~m).sum()),'prior':int(prior.sum()),'after':int(m.sum())}
(R/'report.json').write_text(json.dumps(report,indent=2))
for j in range(0,20,5):
 out=Image.new('RGB',(960,5*135),'#4a697b');draw=ImageDraw.Draw(out)
 for k,(n,*_) in enumerate(pages[j:j+5]):
  raw=Image.open(R/f'{n}-before.png').crop((62,99,240,153)).resize((356,108),0) if (R/f'{n}-before.png').exists() else Image.open(A/f'{n}.png').crop((62,99,240,153)).resize((356,108),0)
  new=Image.open(A/f'{n}.png').crop((62,99,240,153)).resize((356,108),0)
  draw.text((0,k*135),n,fill='white');out.paste(raw,(0,k*135+20),raw);out.paste(new,(480,k*135+20),new)
 out.save(R/f'result-{j}.png')
print(report)
