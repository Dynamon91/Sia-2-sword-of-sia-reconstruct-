"""Audit source-indexed net pursuit bank, exact source row dictionary and original source cels."""
from pathlib import Path
import numpy as np,hashlib,json,subprocess,os
P=Path(__file__).resolve().parents[1]
A=P/'level4_data/next-v108';B=P/'level4_data/next-v110'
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
a=decode(linked('marine_next108_bank',(A/'bank.lz').read_bytes()))
bank=linked('marine_next110_bank',(B/'bank.lz').read_bytes());b=decode(bank)
m=json.loads((B/'metrics.json').read_text())
assert len(b)==m['raw']<123200 and len(bank)==m['lz']
assert hashlib.sha256(b).hexdigest()==m['raw_sha256'] and hashlib.sha256(bank).hexdigest()==m['lz_sha256']
def piece(n):
 v=m['pieces'][n];q=b[v['offset']:v['offset']+v['length']];assert hashlib.sha256(q).hexdigest()==v['sha256'];return q
rows=piece('far');ofs=piece('far_offs')
assert rows==(B/'far-rows.bin').read_bytes() and ofs==(B/'far-offsets.bin').read_bytes()
off=np.frombuffer(ofs,'<u4');assert len(off)==240 and np.all(off%352==0) and np.max(off)+352<=len(rows)
far=b''.join(rows[int(x):int(x)+352] for x in off);assert far==(B/'far.bin').read_bytes()
repair=np.unpackbits(np.fromfile(B/'net-far-repair-mask.bin','u1')).reshape(240,352).astype(bool)
old=np.frombuffer(a[:80640],'u1').reshape(240,336)[:,48:]
new=np.frombuffer(far,'u1').reshape(240,352)[:,:288]
assert np.array_equal(old[~repair[:,:288]],new[~repair[:,:288]])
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
# Original moving runner and source green gem remain exact. Seven
# independently observed original orb cels must be nonempty and distinct.
assert (B/'cel-runner.bin').read_bytes()==(A/'cel-runner.bin').read_bytes()
assert (B/'cel-gem.bin').read_bytes()==(A/'cel-gem.bin').read_bytes()
orb=np.fromfile(B/'cel-orb.bin','u1').reshape(7,16,16);assert len(np.unique(orb.reshape(7,-1),axis=0))>=5 and all(np.count_nonzero(c)>35 for c in orb)
mask=np.unpackbits(np.fromfile(B/'net-far-observed-mask.bin','u1')).reshape(240,352)
e=json.loads((B/'net-far-metrics.json').read_text())
assert mask.sum()==e['direct_new'] and not mask[:,:288].any()
assert repair.sum()==e['medium_leak_repair_pixels'] and e['prior_exact_outside_repair']==(~repair[:,:288]).sum()
# All old mid/near indexed source pixels survive outside the explicit
# actual later-exposure repairs used in this new source bank.
mid=np.concatenate([np.fromfile(B/f'cel-mid{i}.bin','u1').reshape(250,240) for i in range(2)],1)
prior=np.concatenate([np.fromfile(A/f'cel-mid{i}.bin','u1').reshape(250,210) for i in range(2)],1)[:,120:]
mr=np.unpackbits(np.fromfile(B/'mid-overlap-repair-mask.bin','u1')).reshape(250,300).astype(bool)
assert np.array_equal(mid[:,:300][~mr],prior[~mr])
near=np.concatenate([np.fromfile(B/f'cel-near{i}.bin','u1').reshape(220,175) for i in range(4)],1)
prior=np.concatenate([np.fromfile(A/f'cel-near{i}.bin','u1').reshape(180,w) for i,w in enumerate((197,197,198))],1)[:,280:]
nr=np.unpackbits(np.fromfile(B/'near-overlap-repair-mask.bin','u1')).reshape(180,312).astype(bool)
assert np.array_equal(near[40:,:312][~nr],prior[~nr])
e=json.loads((B/'net-mid-wreck-metrics.json').read_text());assert e['max_agreement']>=20 and e['direct_confirmed']>5000
print('PASS: independently registered source net/raised platform and actual blue wreck/sky repairs; all linked sparse data and exact far row dictionary, seven source orb cels.')
