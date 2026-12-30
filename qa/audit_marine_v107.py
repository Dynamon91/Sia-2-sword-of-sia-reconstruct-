"""Audit source-indexed source pursuit bank, exact linked pixels and dialogue sprites."""
from pathlib import Path
import numpy as np,hashlib,json,subprocess,os
P=Path(__file__).resolve().parents[1]
A=P/'level4_data/next-v106';B=P/'level4_data/next-v107'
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
a=decode(linked('marine_next106_bank',(A/'bank.lz').read_bytes()))
bank=linked('marine_next107_bank',(B/'bank.lz').read_bytes());b=decode(bank)
m=json.loads((B/'metrics.json').read_text())
assert len(b)==m['raw']<123200 and len(bank)==m['lz']
assert hashlib.sha256(b).hexdigest()==m['raw_sha256'] and hashlib.sha256(bank).hexdigest()==m['lz_sha256']
def piece(n):
 v=m['pieces'][n];q=b[v['offset']:v['offset']+v['length']];assert hashlib.sha256(q).hexdigest()==v['sha256'];return q
far=piece('far');assert far==(B/'far.bin').read_bytes()
assert np.array_equal(np.frombuffer(far,'u1').reshape(240,320)[:,:256],np.frombuffer(a[:69120],'u1').reshape(240,288)[:,32:])
for name,cel in m['cels'].items():
 poses,h,w=cel['poses'],cel['h'],cel['w'];out=np.zeros((poses,h,w),'u1')
 payload=piece(name+'_packed');runs=np.frombuffer(piece(name+'_runs'),'u1').reshape(-1,2)
 offs=np.frombuffer(piece(name+'_offs'),'<u2');ptr=np.frombuffer(piece(name+'_ptr'),'<u2')
 assert len(offs)==poses*(h+1) and len(ptr)==len(runs)
 for p in range(poses):
  for y in range(h):
   for j in range(offs[p*(h+1)+y],offs[p*(h+1)+y+1]):
    l,r=map(int,runs[j]);start=int(ptr[j]);assert 0<=l<r<=w and start+r-l<=len(payload)
    out[p,y,l:r]=np.frombuffer(payload[start:start+r-l],'u1')
 assert out.tobytes()==(B/f'cel-{name}.bin').read_bytes()
 assert hashlib.sha256(out.tobytes()).hexdigest()==cel['sha256']
# Independently animated original flag, unchanged checkpoint statue and
# same original green gem cel. All six source orange runner assets linked.
for name in ('flag','statue'):
 assert (B/f'cel-{name}.bin').read_bytes()==(A/f'cel-{name}.bin').read_bytes()
assert (B/'cel-gem13.bin').read_bytes()==(A/'cel-gem12.bin').read_bytes()
assert m['cels']['runner']['poses']==6
mask=np.unpackbits(np.fromfile(B/'chase-far-observed-mask.bin','u1')).reshape(240,352)
e=json.loads((B/'chase-far-metrics.json').read_text());assert mask.sum()==e['direct_new'] and not mask[:,:288].any()
# Dialogue-only palette preserves every index used by original Sia idle.
import re
def array(text,name,dtype):
 a=re.search(name+r'\[\d+\]\s*=\s*\{(.*?)\};',text,re.S);assert a,name
 return np.array([int(x) for x in a.group(1).split(',')],dtype)
source=(P/'src/obj_assets.c').read_text();header=(P/'src/marine_dialog107_obj.h').read_text()
orig=array(source,'obj_palette','<u2');idle=np.unique(array(source,'idle_obj_tiles','<u4').view('u1'))
for n in ('sia','runner'):
 name='marine_dialog107_pal_'+n;pal=array(header,name,'<u2');linked(name,pal.tobytes());assert np.array_equal(pal[idle],orig[idle])
 for suffix in (('portrait','text0','text1') if n=='sia' else ('portrait','text0')):
  name='marine_dialog107_'+n+'_'+suffix+'_tiles';z=array(header,name,'<u4');linked(name,z.tobytes())
  assert len(z)==(1024 if suffix=='portrait' else 512)
meta=json.loads((B/'dialogue-obj-metrics.json').read_text());assert meta['sia']['frame']==2940 and meta['runner']['frame']==2960
assert meta['sia']['source_portrait_mae']<5 and meta['runner']['source_portrait_mae']<5
print('PASS: actual linked pursuit source bank and prior far overlap exact; six source runner cels, source dialogue OBJ pixels and idle palette exact.')
