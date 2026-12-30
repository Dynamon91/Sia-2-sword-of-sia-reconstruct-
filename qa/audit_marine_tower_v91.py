"""Verify actual linked native indexed tower layers and source puzzle cels.
Original prior palette colors and source assets remain unchanged."""
from pathlib import Path
import numpy as np,subprocess,re,os,json
P=Path(__file__).resolve().parents[1];D=P/'level4_data/tower-v91';E=P/'level4_data/tower-v92';N=Path(os.environ.get('ARM_TOOLCHAIN','/usr/bin'))/'arm-none-eabi-nm'
syms={}
for line in subprocess.check_output([N,str(P/'build/rom.elf')],text=True).splitlines():
 q=line.split()
 if len(q)==3:syms[q[-1]]=int(q[0],16)
rom=(P/'build/rom-unpadded.gba').read_bytes()
# Decode actual BIOS LZ77 type-0x10 byte stream, exact linked bytes.
def lz(q):
 assert q[0]==0x10;n=int.from_bytes(q[1:4],'little');i=4;out=bytearray()
 while len(out)<n:
  flag=q[i];i+=1
  for k in range(8):
   if len(out)==n:break
   if flag&(1<<(7-k)):
    a,b=q[i:i+2];i+=2;d=((a&15)<<8|b)+1;assert d<=len(out)
    for _ in range((a>>4)+3):out.append(out[-d])
   else:out.append(q[i]);i+=1
 assert len(out)==n
 return bytes(out)
lz_names={'marine_tower_far':'far','marine_tower_near_packed':'near-packed','marine_tower_mid_packed':'mid-packed'}
def linked(sym,p):
 b=p.read_bytes();off=syms[sym]-0x08000000
 if sym in lz_names:
  z=(E/(lz_names[sym]+'.lz')).read_bytes();assert rom[off:off+len(z)]==z and lz(z)==b,(sym,off);return b
 assert 0<=off<=len(rom)-len(b) and rom[off:off+len(b)]==b,(sym,off)
 return b
pal=np.frombuffer(linked('marine_tower_palette',D/'palette.bin'),'<u2')
old=np.frombuffer(linked('marine_palette_v82',P/'level4_data/visual-v82/palette.bin'),'<u2')
freq=np.zeros(256,'i8')
for name,fp in re.findall(r'^(marine_\w+):\s*\.incbin\s*"([^"]+)"',(P/'src/bayou_data.s').read_text(),re.M):
 if name not in syms or name.startswith('marine_background') or name.startswith(('marine_tower_','marine_tower3_','marine_cutaway_','marine_fourth_','marine_route_','marine_next97_','marine_next98_','marine_next99_','marine_next100_','marine_next102_','marine_next104_','marine_next105_','marine_next106_','marine_next107_','marine_next108_','marine_next110_','marine_next111_','marine_next112_','marine_next113_','marine_next114_','marine114_results_','marine_pan100_')) or any(x in name for x in ['offs','runs','idx','indices','_ptr','palette','audio','_pal']):continue
 freq+=np.bincount(np.fromfile(P/fp,'u1'),minlength=256)
# Count the exact reconstructed opening pages, not packed halfword indices.
from marine_opening_v101 import decode_opening
freq+=np.bincount(np.frombuffer(decode_opening(linked,P/'level4_data'),'u1'),minlength=256)
# Shore far is now an alias of the shared exact row bank, not a stand-alone incbin.
# Count the entire decoded historical shore atlas explicitly.
freq+=np.bincount(np.fromfile(P/'level4_data/upper-v90/far.bin','u1'),minlength=256)
assert np.array_equal(old[freq>0],pal[freq>0])
changed=np.flatnonzero(old!=pal)
assert len(changed)==32 and all(freq[i]==0 and (old==old[i]).sum()>1 for i in changed)
for name,h,w in [('near',392,1096),('mid',320,672)]:
 q=np.fromfile(E/(name+'.bin'),'u1').reshape(h,w)
 a=np.frombuffer(linked('marine_tower_'+name+'_packed',E/(name+'-packed.bin')),'u1')
 p=np.frombuffer(linked('marine_tower_'+name+'_ptr',E/(name+'-ptr.bin')),'<u2')
 o=np.frombuffer(linked('marine_tower_'+name+'_offs',E/(name+'-offs.bin')),'<u2')
 r=np.frombuffer(linked('marine_tower_'+name+'_runs',E/(name+'-runs.bin')),'<u2').reshape(-1,2)
 z=np.zeros_like(q);assert o[-1]==len(r)==len(p) and len(o)==h+1
 for y in range(h):
  for i in range(o[y],o[y+1]):
   l,hx=map(int,r[i]);s=int(p[i]);assert (s&1)==(l&1) and 0<=l<hx<=w and s+hx-l<=len(a);z[y,l:hx]=a[s:s+hx-l]
 assert np.array_equal(q,z)
far=np.frombuffer(linked('marine_tower_far',E/'far.bin'),'u1').reshape(280,440)
def rn(v,n,d):return (1 if v>=0 else -1)*((abs(v)*n+d//2)//d)
crops=0
for cx in range(1036,1153,2):
 for cy in range(-215,-81):
  for h,w,x,y in [(392,1096,cx-320,cy+232),(320,672,(rn(cx,1,2)&~1)-158,rn(cy,7,10)+160),(280,440,(rn(cx,1,5)&~1)-64,rn(cy,1,2)+120)]:
   assert x%2==0 and 0<=x<=w-240 and 0<=y<=h-160,(cx,cy,h,w,x,y)
  crops+=1
# Also check signed camera transition back to prior lower viewport.
for cx in range(1062,1153,2):
 for cy in range(-81,1):
  assert 0<=cy+232<=392-160 and 0<=rn(cy,7,10)+160<=320-160 and 0<=rn(cy,1,2)+120<=280-160
old_near=np.fromfile(D/'near.bin','u1').reshape(328,1096)
new_near=np.fromfile(E/'near.bin','u1').reshape(392,1096)[64:].copy()
lev=np.fromfile(E/'second-lever.bin','u1').reshape(3,43,36)[0]
yy,xx=np.where(lev);new_near[yy+43,xx+875]=lev[yy,xx]
delta=new_near!=old_near;mask=np.unpackbits(np.fromfile(E/'near-overlap-additions.bin','u1'),count=delta.size).reshape(delta.shape).astype(bool)
assert np.array_equal(delta,mask) and not (delta&(old_near!=0)).any()
assert np.array_equal(np.fromfile(E/'mid.bin','u1').reshape(320,672)[40:],np.fromfile(D/'mid.bin','u1').reshape(280,672))
oldfar=np.fromfile(D/'far.bin','u1').reshape(240,440);fdelta=far[40:]!=oldfar
fmask=np.unpackbits(np.fromfile(E/'far-seam-mask.bin','u1'),count=fdelta.size).reshape(fdelta.shape).astype(bool)
assert np.array_equal(fdelta,fmask)
# Exact actual two supplied source connector cels, plus independent
# lower/upper outlets, lever and source creature. Sparse rows exact.
for name,w,h,n in [('first-connector',62,38,2),('lower-outlet',52,51,1),('upper-outlet',28,55,1),('lever',34,42,3),('walrus-high',118,100,1),('second-net',58,27,1),('second-guard',42,56,3),('second-lever',36,43,3),('third-lever',34,39,1),('third-outlet',34,103,1),('second-connector',38,31,2),('first-pipe-elbow',23,34,1),('second-guard-combat',42,56,7),('guard-prone',49,18,1)]:
 sym='marine_tower_'+name.replace('-','_');F=E if (E/(name+'.bin')).exists() else D
 q=np.frombuffer(linked(sym,F/(name+'.bin')),'u1').reshape(n,h,w)
 r=np.frombuffer(linked(sym+'_runs',F/(name+'-runs.bin')),'u1').reshape(-1,2);o=np.frombuffer(linked(sym+'_offs',F/(name+'-offs.bin')),'<u2').reshape(n,h+1)
 for i,a in enumerate(q):
  for j,row in enumerate(a):
   m=np.zeros(w,bool)
   for l,z in r[o[i,j]:o[i,j+1]]:assert 0<=l<z<=w and not m[l:z].any();m[l:z]=True
   assert np.array_equal(m,row!=0)
 if name=='second-connector':assert np.count_nonzero(q[0]!=q[1])>=379
 if name=='first-connector':
  assert np.count_nonzero(q[0]!=q[1])>=390 and not np.array_equal(q[0],q[1])
print('PASS: linked source tower spans, exact source connector, 32 safe palette slots,',crops,'bounded high viewport crops')
