"""Audit source-indexed net pursuit bank, exact source row dictionary and original source cels."""
from pathlib import Path
import numpy as np,hashlib,json,subprocess,os
P=Path(__file__).resolve().parents[1]
A=P/'level4_data/next-v113';B=P/'level4_data/next-v114'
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
a=decode(linked('marine_next113_bank',(A/'bank.lz').read_bytes()))
bank=linked('marine_next114_bank',(B/'bank.lz').read_bytes());b=decode(bank)
m=json.loads((B/'metrics.json').read_text())
assert len(b)==m['raw']<123200 and len(bank)==m['lz']
assert hashlib.sha256(b).hexdigest()==m['raw_sha256'] and hashlib.sha256(bank).hexdigest()==m['lz_sha256']
def piece(n):
 v=m['pieces'][n];q=b[v['offset']:v['offset']+v['length']];assert hashlib.sha256(q).hexdigest()==v['sha256'];return q
rows=piece('far');ofs=piece('far_offs')
assert rows==(B/'far-rows.bin').read_bytes() and ofs==(B/'far-offsets.bin').read_bytes()
off=np.frombuffer(ofs,'<u4');assert len(off)==240 and np.all(off%320==0) and np.max(off)+320<=len(rows)
far=b''.join(rows[int(x):int(x)+320] for x in off);assert far==(B/'far.bin').read_bytes()
old=np.fromfile(A/'far.bin','u1').reshape(240,364)[:,116:]
current=np.frombuffer(far,'u1').reshape(240,320)
repair=np.unpackbits(np.fromfile(B/'hut-far-repair-mask.bin','u1')).reshape(240,320).astype(bool)
hidden=np.unpackbits(np.fromfile(B/'hut-far-hidden-mask.bin','u1')).reshape(240,320).astype(bool)
assert np.array_equal(old[~repair[:,:248]],current[:,:248][~repair[:,:248]])
e=json.loads((B/'hut-far-repair-metrics.json').read_text());assert repair.sum()==e['repaired'] and repair[:,:248].sum()==e['prior_overlap_repaired'] and e['score_max']>=3 and hidden.sum()==e['genuinely_hidden_donor_pixels']
rp=np.fromfile(B/'hut-far-repair-provenance.bin','<u2').reshape(240,320);assert np.all(rp[repair&~hidden]>4100)
assert not np.any(hidden&~repair)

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
mask=np.unpackbits(np.fromfile(B/'hut-far-observed-mask.bin','u1')).reshape(240,320)
assert mask.sum()==m['far_direct_new'] and not mask[:,:248].any()
mid=np.concatenate([np.fromfile(B/f'cel-mid{i}.bin','u1').reshape(250,215) for i in range(2)],1)
prior=np.concatenate([np.fromfile(A/f'cel-mid{i}.bin','u1').reshape(250,w) for i,w in enumerate((184,184,182))],1)[:,300:]
mr=np.unpackbits(np.fromfile(B/'mid-overlap-mask.bin','u1'))[:62500].reshape(250,250).astype(bool)
assert np.array_equal(mid[:,:250][~mr],prior[~mr]) and mr.sum()==m['mid_changed']
near=np.concatenate([np.fromfile(B/f'cel-near{i}.bin','u1').reshape(220,w) for i,w in enumerate((204,204,202))],1)
prior=np.concatenate([np.fromfile(A/f'cel-near{i}.bin','u1').reshape(220,210) for i in range(4)],1)[:,590:]
nr=np.unpackbits(np.fromfile(B/'near-overlap-mask.bin','u1'))[:55000].reshape(220,250).astype(bool)
assert np.array_equal(near[:,:250][~nr],prior[~nr]) and nr.sum()==m['near_changed']
for data,prov in [(near,np.fromfile(B/'hut-near-provenance.bin','<u2').reshape(220,610)),(mid,np.fromfile(B/'hut-mid-refined-provenance.bin','<u2').reshape(250,430))]:
 assert np.all(prov[data!=0]>0);assert np.count_nonzero(prov>113)>5000
# Original final source results layout is linked and decompresses to
# exact cleaned source base, never a captured source number or recording UI.
res=linked('marine114_results_lz',(B/'marine-results.lz').read_bytes());raw=decode(res)
assert raw==(B/'marine-results-base.bin').read_bytes() and len(raw)==76800
e=json.loads((B/'marine-results-metrics.json').read_text());assert hashlib.sha256(raw).hexdigest()==e['raw_sha256'] and hashlib.sha256(res).hexdigest()==e['lz_sha256']
assert e['source_actual']['rating']==93 and e['source_actual']['gems']==23 and max(e['prior_user_supplied_result_cue_correlations'])>.95
p=np.frombuffer(raw,'<u2').reshape(160,240);assert not p[:13].any() and not p[:34,204:].any()
for l,t,r,b in e['cleared_rects']:assert not p[t:b,l:r].any()
d=json.loads((B/'dialogue-obj-metrics.json').read_text());assert d['npc']['source_text_pixels']>700 and d['sia']['source_text_pixels']>1700
d=json.loads((B/'ground-death-obj-metrics.json').read_text());assert len(d)==6 and [q['frame'] for q in d]==[3298,3306,3314,3316,3320,3324]
print('PASS: actual source hut, final NPC, dialogue text and exact cleaned source result base; explicit direct sky repairs and source donor for genuinely hidden sky; six distinct ground-death source cels.')
