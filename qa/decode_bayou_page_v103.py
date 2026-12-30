"""Decode exact linked independently keyed Bayou camera page index banks."""
import numpy as np,hashlib,json
def decode_bayou_page_bank(linked,D,name,sym,original):
 m=json.loads((D/'metrics.json').read_text())[name]
 keys=np.frombuffer(linked(sym,D/(name+'-keys.bin')),'<u2').reshape(-1,20,60)
 offsets=np.frombuffer(linked(sym+'_offsets',D/(name+'-offsets.bin')),'<u4')
 payload=linked(sym+'_patches',D/(name+'-patches.bin'))
 assert len(keys)==m['keys'] and len(offsets)==m['pages']
 pages=[]
 for i,off in enumerate(offsets):
  if off==0xffffffff:
   assert i%12==0;pages.append(keys[i//12].copy());continue
  assert i%12!=0 and off%2==0
  pos=int(off);q=np.zeros((20,60),'u2')
  for y in range(20):
   shift,n=payload[pos:pos+2];pos+=2
   assert 0<=shift<=i%12
   q[y,:60-shift]=keys[i//12,y,shift:]
   filled=np.zeros(60,bool);filled[:60-shift]=True
   for _ in range(n):
    l,k=payload[pos:pos+2];pos+=2;assert 0<=l<l+k<=60
    q[y,l:l+k]=np.frombuffer(payload,'<u2',k,pos);pos+=2*k;filled[l:l+k]=True
   assert filled.all()
  next_offsets=[int(o) for o in offsets[i+1:] if o!=0xffffffff]
  assert pos==(next_offsets[0] if next_offsets else len(payload))
  pages.append(q)
 out=np.array(pages,'<u2').ravel()
 assert out.tobytes()==original.read_bytes()
 assert hashlib.sha256(out.tobytes()).hexdigest()==m['source_sha256']
 assert keys.nbytes+offsets.nbytes+len(payload)==m['packed']
 return out
