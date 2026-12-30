"""Lossless native-linked upper route atlas, source geometry and cels."""
from pathlib import Path
import numpy as np,hashlib,json,subprocess,os
P=Path(__file__).resolve().parents[1];D=P/'level4_data/next-v104'
m=json.loads((D/'bank-metrics.json').read_text())
rom=(P/'build/rom-unpadded.gba').read_bytes()
nm=Path(os.environ['ARM_TOOLCHAIN'])/'arm-none-eabi-nm'
syms={a[2]:int(a[0],16) for l in subprocess.check_output([nm,str(P/'build/rom.elf')],text=True).splitlines() if len(a:=l.split())==3}
def linked(sym,b):
 o=syms[sym]-0x08000000;assert 0<=o<=len(rom)-len(b) and rom[o:o+len(b)]==b,(sym,o);return b
def decode(q):
 assert q[0]==0x10;n=int.from_bytes(q[1:4],'little');i=4;out=bytearray()
 while len(out)<n:
  flag=q[i];i+=1
  for k in range(8):
   if len(out)==n:break
   if flag&(1<<(7-k)):
    a,b=q[i:i+2];i+=2;d=((a&15)<<8|b)+1;assert d<=len(out);count=(a>>4)+3
    for _ in range(count):out.append(out[-d])
   else:out.append(q[i]);i+=1
 assert len(out)==n
 return bytes(out)
assert len(linked('marine_next99_palette',(P/'level4_data/next-v99/palette.bin').read_bytes()))==512
enc=linked('marine_next104_bank',(D/'bank.lz').read_bytes())
assert hashlib.sha256(enc).hexdigest()==m['lz_sha256']
raw=decode(enc);assert len(raw)==m['raw']<123200 and hashlib.sha256(raw).hexdigest()==m['raw_sha256']
for n,d in m['pieces'].items():
 z=raw[d['offset']:d['offset']+d['length']];assert d['offset']%4==0 and len(z)==d['length'] and hashlib.sha256(z).hexdigest()==d['sha256']
def get(n):
 d=m['pieces'][n];return raw[d['offset']:d['offset']+d['length']]
assert get('far')==(D/'far-candidate.bin').read_bytes() and len(get('far'))==208*280 and all(get('far'))
for n,d in m['cels'].items():
 h,w,p=d['h'],d['w'],d['poses'];pay=get(n+'_packed');runs=np.frombuffer(get(n+'_runs'),'u1').reshape(-1,2);off=np.frombuffer(get(n+'_offs'),'<u2');ptr=np.frombuffer(get(n+'_ptr'),'<u2')
 assert len(off)==p*(h+1) and len(ptr)==len(runs)
 q=np.zeros((p,h,w),'u1')
 for i in range(p):
  for y in range(h):
   prev=0
   for k in range(off[i*(h+1)+y],off[i*(h+1)+y+1]):
    l,r=map(int,runs[k]);o=int(ptr[k]);assert prev<=l<r<=w and o%2==(d['x']+l)%2 and o+r-l<=len(pay)
    q[i,y,l:r]=np.frombuffer(pay[o:o+r-l],'u1');prev=r
 expect=(D/('cel-'+n+'.bin')).read_bytes()
 assert q.tobytes()==expect and hashlib.sha256(expect).hexdigest()==d['sha256']
# Four separately native-linked climb poses from actual source cels.
c=(D/'crate-climb-obj-candidate.bin').read_bytes();assert len(c)==8192
for i,z in enumerate(np.frombuffer(c,'u1').reshape(4,64,32)):
 tile=z.reshape(8,8,4,8).transpose(0,2,1,3).copy().tobytes()
 linked('marine_crate103_tiles'+str(i),tile)
obs=np.unpackbits(np.fromfile(D/'far-observed-mask.bin','u1'))
rep=np.unpackbits(np.fromfile(D/'far-repair-mask.bin','u1'))
assert len(obs)==len(rep)==208*280 and int(rep.sum())==3 and not np.any(obs&rep)
assert int(obs.sum())==json.loads((D/'layer-metrics.json').read_text())['direct_far_pixels']
print('PASS: linked upper crate/guard bank lossless, exact indexed source cels, four actual native OBJ climb cels, and bounded staging.')
