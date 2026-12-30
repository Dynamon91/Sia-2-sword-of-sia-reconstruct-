"""Audit source-indexed next pursuit bank, source island and exact earlier overlap."""
from pathlib import Path
import numpy as np,hashlib,json,subprocess,os
P=Path(__file__).resolve().parents[1]
A=P/'level4_data/next-v107';B=P/'level4_data/next-v108'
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
a=decode(linked('marine_next107_bank',(A/'bank.lz').read_bytes()))
bank=linked('marine_next108_bank',(B/'bank.lz').read_bytes());b=decode(bank)
m=json.loads((B/'metrics.json').read_text())
assert len(b)==m['raw']<123200 and len(bank)==m['lz']
assert hashlib.sha256(b).hexdigest()==m['raw_sha256'] and hashlib.sha256(bank).hexdigest()==m['lz_sha256']
def piece(n):
 v=m['pieces'][n];q=b[v['offset']:v['offset']+v['length']];assert hashlib.sha256(q).hexdigest()==v['sha256'];return q
far=piece('far');assert far==(B/'far.bin').read_bytes()
repair=np.unpackbits(np.fromfile(B/'next-far-repair-mask.bin','u1')).reshape(240,336).astype(bool)
old=np.frombuffer(a[:76800],'u1').reshape(240,320)[:,64:]
new=np.frombuffer(far,'u1').reshape(240,336)[:,:256]
assert np.array_equal(old[~repair[:,:256]],new[~repair[:,:256]])
assert not repair[:,:192].any()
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
# Original moving runner and green gem source cels remain unchanged.
assert (B/'cel-runner.bin').read_bytes()==(A/'cel-runner.bin').read_bytes()
assert (B/'cel-gem.bin').read_bytes()==(A/'cel-gem13.bin').read_bytes()
mask=np.unpackbits(np.fromfile(B/'next-far-observed-mask.bin','u1')).reshape(240,336)
e=json.loads((B/'next-far-metrics.json').read_text())
assert mask.sum()==e['direct_new'] and not mask[:,:256].any()
assert repair.sum()==e['medium_leak_repair_pixels'] and e['prior_exact_outside_repair']==(~repair[:,:256]).sum()
import csv
rows=list(csv.DictReader((B/'island-mid-camera.csv').open()))
assert len(rows)>=12 and min(int(row['anchors']) for row in rows)>=2 and min(float(row['mean_ncc']) for row in rows)>=.88
print('PASS: independently registered source island and next boards, exact linked atlas, earlier sky overlap outside explicit repair, unchanged runner/gem cels.')
