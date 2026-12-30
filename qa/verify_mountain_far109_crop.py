from pathlib import Path
import numpy as np,json,hashlib
def verify_mountain_far109_crop(P,rom,syms,sym):
 P=Path(P);D=P/'level3_data/far-crop-v109';B=P/'level4_data/safe-bank-v93'
 m=json.loads((D/'metrics.json').read_text())
 def linked(k,name,expected):
  b=(D/(k+'.bin')).read_bytes();off=syms[name]-0x08000000
  assert off%4==0 and rom[off:off+len(b)]==b==expected.tobytes(),(k,name)
  assert hashlib.sha256(b).hexdigest()==m[k]['sha256']
 if sym=='mountain69_far':
  q=np.fromfile(B/'mountain74_far-crop.bin','u1').reshape(348,2560)
  linked('ext-upper','mountain69_far_upper',q[:299,:928]);linked('ext-lower',sym,q[140:,:2344])
  # Every possible non-sky exterior viewport is inside one contiguous bank.
  assert (((998*2)//3+24)&~1)+240<=928 and 699//5+160<=299
  assert (((3122*2)//3+24)&~1)+240<=2344 and 940//5+160<=348
  return q.tobytes()
 assert sym=='mountain70_base_far'
 q=np.fromfile(B/'mountain70_base_far-crop.bin','u1').reshape(348,1280)
 linked('base',sym,q[:,:1200])
 assert (((1404*2)//3+24)&~1)+240<=1200 and 940//5+160<=348
 return q.tobytes()
