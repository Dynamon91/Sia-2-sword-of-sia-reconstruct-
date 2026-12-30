"""Audit source-indexed net pursuit bank, exact source row dictionary and original source cels."""
from pathlib import Path
import numpy as np,hashlib,json,subprocess,os
P=Path(__file__).resolve().parents[1]
A=P/'level4_data/next-v112';B=P/'level4_data/next-v113'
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
a=decode(linked('marine_next112_bank',(A/'bank.lz').read_bytes()))
bank=linked('marine_next113_bank',(B/'bank.lz').read_bytes());b=decode(bank)
m=json.loads((B/'metrics.json').read_text())
assert len(b)==m['raw']<123200 and len(bank)==m['lz']
assert hashlib.sha256(b).hexdigest()==m['raw_sha256'] and hashlib.sha256(bank).hexdigest()==m['lz_sha256']
def piece(n):
 v=m['pieces'][n];q=b[v['offset']:v['offset']+v['length']];assert hashlib.sha256(q).hexdigest()==v['sha256'];return q
rows=piece('far');ofs=piece('far_offs')
assert rows==(B/'far-rows.bin').read_bytes() and ofs==(B/'far-offsets.bin').read_bytes()
off=np.frombuffer(ofs,'<u4');assert len(off)==240 and np.all(off%364==0) and np.max(off)+364<=len(rows)
far=b''.join(rows[int(x):int(x)+364] for x in off);assert far==(B/'far.bin').read_bytes()
old=np.fromfile(A/'far.bin','u1').reshape(240,360)[:,116:]
current=np.frombuffer(far,'u1').reshape(240,364)
repair=np.unpackbits(np.fromfile(B/'final-far-repair-mask.bin','u1')).reshape(240,364).astype(bool)
assert np.array_equal(old[~repair[:,:244]],current[:,:244][~repair[:,:244]])
e=json.loads((B/'final-far-repair-metrics.json').read_text());assert repair.sum()==e['repaired'] and repair[:,:244].sum()==e['prior_overlap_repaired'] and e['score_max']>=3
rp=np.fromfile(B/'final-far-repair-provenance.bin','<u2').reshape(240,364);assert np.all(rp[repair]>4000)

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
# Earlier native source actors and orb are exactly retained.
for name in ('runner','gem'):assert (A/f'cel-{name}.bin').read_bytes()==(B/f'cel-{name}.bin').read_bytes()
m=json.loads((B/'overlap-metrics.json').read_text())
mask=np.unpackbits(np.fromfile(B/'final-far-observed-mask.bin','u1')).reshape(240,364)
assert mask.sum()==m['far_direct_new'] and not mask[:,:244].any()
mid=np.concatenate([np.fromfile(B/f'cel-mid{i}.bin','u1').reshape(250,w) for i,w in enumerate((184,184,182))],1)
prior=np.concatenate([np.fromfile(A/f'cel-mid{i}.bin','u1').reshape(250,w) for i,w in enumerate((184,184,182))],1)[:,280:]
mr=np.unpackbits(np.fromfile(B/'mid-overlap-mask.bin','u1'))[:67500].reshape(250,270).astype(bool)
assert np.array_equal(mid[:,:270][~mr],prior[~mr]) and mr.sum()==m['mid_changed']
near=np.concatenate([np.fromfile(B/f'cel-near{i}.bin','u1').reshape(220,210) for i in range(4)],1)
prior=np.concatenate([np.fromfile(A/f'cel-near{i}.bin','u1').reshape(220,210) for i in range(4)],1)[:,580:]
nr=np.unpackbits(np.fromfile(B/'near-overlap-mask.bin','u1')).reshape(220,260).astype(bool)
assert np.array_equal(near[:,:260][~nr],prior[~nr]) and nr.sum()==m['near_changed']
for data,prov in [(near,np.fromfile(B/'final-near-provenance.bin','<u2').reshape(220,840)),(mid,np.fromfile(B/'final-mid-refined-provenance.bin','<u2').reshape(250,550))]:
 assert np.all(prov[data!=0]>0);assert np.count_nonzero(prov>112)>5000
print('PASS: actual final pursuit source atlas, exact far overlap outside registered sky stripe repair, source runner/gem unchanged.')
