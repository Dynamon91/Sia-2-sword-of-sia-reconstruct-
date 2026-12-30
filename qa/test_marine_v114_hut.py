from pathlib import Path
import struct,hashlib
P=Path(__file__).resolve().parent.parent
s=(P/'qa/test_marine_v100_cargo.py').read_text();s=s.split('def planes():')[0].replace("data=(P/'qa/marine-v99-earned.srm').read_bytes()","data=(P/'qa/marine-v113-earned.srm').read_bytes()")
exec(compile(s,str(P/'qa/test_marine_v100_cargo.py'),'exec'))
assert hashlib.sha256(data).hexdigest()=='aaec432ab329102c2649e874d8168984372c26e3d76571d218aad10adb3f91bb'
def st114():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['view','gems','dialog','pages','victory'],struct.unpack('<5I',C.string_at(ptr+0x480+221*4,20))))
prefix=''
def snap(n):
 shot('marine-v114-'+prefix+n);print(n,telemetry(),st114(),marine(),state80(),state88(),flush=True)
def jump(target,d=1):
 for j in range(240):
  q=telemetry();run1(([7 if d>0 else 6,8] if j<4 else [7 if d>0 else 6]) if d*(q['x']-target)<0 else [])
  if j>4 and telemetry()['grounded']:return
 raise AssertionError((target,telemetry()))
def result():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['seconds','gems','skulls','health','energy','rating','ticks','seq','clear'],struct.unpack('<9I',C.string_at(ptr+0x480+315*4,36))))
def audit_result_pixels(n):
 from PIL import Image
 import numpy as np
 base=np.fromfile(P/'level4_data/next-v114/marine-results-base.bin','<u2').reshape(160,240).astype('i4')
 rgb=(np.stack([base&31,(base>>5)&31,(base>>10)&31],2)*255//31).astype('i2')
 actual=np.array(Image.open(P/'qa'/('marine-v114-'+prefix+n+'.png')).convert('RGB')).astype('i2')
 yy,xx=np.indices((160,240));mask=np.ones((160,240),bool)
 for l,t,r,b in [(128,20,145,38),(151,20,169,38),(63,52,81,69),(63,92,81,109),(151,52,169,69),(151,92,169,109),(167,124,186,142)]:mask&=~((xx>=l)&(xx<r)&(yy>=t)&(yy<b))
 d=np.max(abs(actual-rgb),axis=2);assert d[mask].max()<=8, (n,int(d[mask].max()),np.mean(d[mask]<=8))
 print('SOURCE114_NATIVE_RESULTS',n,int(mask.sum()),float(d[mask].mean()),flush=True)
def route(expected):
 go(5040);jump(5120);snap('last-isolated-platform');assert yy()==84 and marine()['platform']==59
 go(5144);jump(5210);snap('final-crate');assert yy()==60 and marine()['platform']==61
 go(5226);go(5290);snap('last-green');assert yy()==93 and marine()['platform']==60 and telemetry()['gem']==expected
def finish():
 for _ in range(240):
  run1([7])
  if st114()['dialog']==1:break
 snap('npc-dialogue');assert st114()['dialog']==1 and telemetry()['grounded']
 x=telemetry()['x'];step(16,[7]);assert telemetry()['x']==x
 step(12,[]);tap(8);wait_until(lambda:st114()['dialog']==2,100)
 snap('sia-dialogue');assert st114()['pages']==1 and telemetry()['x']==x
 step(16,[]);tap(8);wait_until(lambda:st114()['dialog']==0,100)
 snap('dialogue-accepted');assert st114()['pages']==2 and marine()['extra']&134217728
 for _ in range(240):
  run1([7])
  if st114()['victory']>=12 or telemetry()['screen']!=29:break
 snap('actual-victory');assert st114()['victory']>=12 and marine()['platform']==63
 wait_until(lambda:telemetry()['screen']==30,180);snap('native-results');audit_result_pixels('native-results');print('RESULT114',result(),flush=True)
 return result()
enter();assert marine()['platform']==58 and telemetry()['gem']==8388607
route(33554431)
# Genuine reverse from original final crate/deck, then repeat the final approach.
go(5240);jump(5210,-1);snap('reverse-final-crate');assert yy()==60
go(5196);jump(5120,-1);snap('reverse-last-isolated');assert yy()==84 and marine()['platform']==59
go(5096);jump(5004,-1);snap('reverse-sixth');assert yy()==92 and marine()['platform']==58 and telemetry()['gem']==33554431
route(33554431);v=finish();assert v['gems']==25 and v['skulls']==20 and v['health']==25 and v['energy']==25 and v['rating']==95 and v['seconds']>0 and v['clear']==1
saved=C.string_at(core.retro_get_memory_data(0),size)
(P/'qa/marine-v114-earned.srm').write_bytes(saved)
core.retro_reset();boot_to_mountain_results();tap(8);wait_until(lambda:telemetry()['screen']==30,180)
snap('cold-frozen-results');audit_result_pixels('cold-frozen-results');assert result()==v
# Replay actual source route with two prior optional misses => source 23,
# score93. Time is player-driven, never the source playback's fixed 01:46.
recorded=(P/'qa/marine-v113-recorded-earned.srm').read_bytes()
assert hashlib.sha256(recorded).hexdigest()=='8c533e63adb8b2edc7975cdd6ed3700585e72f1410a2ea55487f2c6c8847446f'
C.memmove(core.retro_get_memory_data(0),recorded,size);core.retro_reset();enter();assert telemetry()['gem']==6258687
prefix='recorded-';route(31424511);v2=finish();assert v2['gems']==23 and v2['skulls']==20 and v2['health']==25 and v2['energy']==25 and v2['rating']==93 and v2['clear']==1
snap('source-recorded-results')
print('PASS: actual source dialogue two pages, victory and variable native results, source 23/93 and optional 25/95, cold persistence.')
for v in ('102','104','105','106','107','108','110','111','112','113','114'):
 for p in (P/('proof/v0.'+v)).glob('*.png'):
  q=P/'qa'/('marine-v'+v+'-'+p.name)
  assert q.exists() and q.read_bytes()==p.read_bytes(),(v,p.name)
print('PASS: all previous and new native Marine proof PNGs regenerated byte-identically.')
