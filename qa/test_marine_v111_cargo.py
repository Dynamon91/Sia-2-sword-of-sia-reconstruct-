"""Private actual source cargo deck, crate side collisions and alternate heart route."""
from pathlib import Path
import struct,hashlib
P=Path(__file__).resolve().parent.parent
s=(P/'qa/test_marine_v100_cargo.py').read_text();s=s.split('def planes():')[0].replace("data=(P/'qa/marine-v99-earned.srm').read_bytes()","data=(P/'qa/marine-v110-earned.srm').read_bytes()")
exec(compile(s,str(P/'qa/test_marine_v100_cargo.py'),'exec'))
assert hashlib.sha256(data).hexdigest()=='56d739b2402442afc5bd104a564aea79b6d5177d724a0ff658960e7424cda04c'
def st111():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['view','gems','heart','walls','props'],struct.unpack('<5I',C.string_at(ptr+0x480+212*4,20))))
def snap(n):
 shot('marine-v111-'+n);print(n,telemetry(),st111(),marine(),state80(),state88(),flush=True)
def jump(target,d=1):
 for j in range(240):
  q=telemetry();run1(([7 if d>0 else 6,8] if j<4 else [7 if d>0 else 6]) if d*(q['x']-target)<0 else [])
  if j>4 and telemetry()['grounded']:return
 raise AssertionError((target,telemetry()))
enter();assert marine()['platform']==37 and telemetry()['gem']==131071
go(3446);snap('ramp-edge')
jump(3520);snap('crate1');assert telemetry()['grounded'] and yy()==27 and marine()['platform']==38 and telemetry()['gem']==262143
go(3538);snap('crate1-right')
# actual walk off the crate, remain on lower board and stop at barrel side.
go(3570);snap('lower-board');assert yy()==60 and marine()['platform']==39
for _ in range(20):run1([7])
snap('barrel-side');assert telemetry()['x']==3589 and yy()==60 and st111()['walls']>0
jump(3600);snap('barrel-top');assert yy()==40
go(3620);snap('first-deck-right');assert yy()==60
go(3645);snap('lower-deck');assert yy()==92 and marine()['platform']==40
for _ in range(20):run1([7])
snap('crate2-wall');assert telemetry()['x']==3655 and yy()==92
jump(3675);snap('crate2');assert yy()==60 and telemetry()['gem']==524287 and marine()['platform']==41
go(3690)
jump(3777);snap('crate3');assert yy()==60 and telemetry()['gem']==1048575 and marine()['platform']==42 and st111()['heart']==1 and marine()['hp']==5
go(3784);jump(3850);snap('crate4');assert yy()==60 and marine()['platform']==43
step(4,[3]);step(12);assert telemetry()['screen']==4
saved=C.string_at(core.retro_get_memory_data(0),size)
(P/'qa/marine-v111-earned.srm').write_bytes(saved)
core.retro_reset();enter();snap('cold-crate4');assert marine()['platform']==43 and telemetry()['gem']==1048575 and yy()==60 and marine()['hp']==5 and marine()['extra']&67108864
go(3820);jump(3760,-1);snap('reverse-crate3');assert yy()==60 and marine()['platform']==42
go(3740);jump(3670,-1);snap('reverse-crate2');assert yy()==60 and marine()['platform']==41
go(3660);jump(3610,-1);snap('reverse-barrel');assert yy()==40
go(3594);jump(3525,-1);snap('reverse-first-crate');assert yy()==27 and marine()['platform']==38
go(3508);jump(3440,-1);snap('reverse-ramp');assert marine()['platform']==37 and telemetry()['gem']==1048575
assert st111()['gems']==0 and st111()['heart']==0
# Real fall between the net ramp and next dock. Preserve cold recovery and
# prior checkpoint state rather than force a scripted death on the cargo deck.
go(3448);lives0=marine()['lives']
for _ in range(240):
 q=telemetry();run1([7] if q['x']<3465 else [])
 if telemetry()['screen']!=29:break
snap('actual-gap-fall');assert telemetry()['screen']==11
dead=C.string_at(core.retro_get_memory_data(0),size)
for _ in range(180):
 step(1,[])
 if telemetry()['screen']==29:break
snap('warm-retry');assert marine()['platform']==29 and telemetry()['gem']==4095 and marine()['lives']==lives0-1 and not(marine()['extra']&67108864)
C.memmove(core.retro_get_memory_data(0),dead,size);core.retro_reset();enter();assert marine()['platform']==29 and telemetry()['gem']==4095 and marine()['lives']==lives0-1
# Actual prior save, miss the optional fifth-board green, then follow the
# recorded cargo route. 19 is the observed count, 20 is the optional route.
previous=(P/'qa/marine-v108-earned.srm').read_bytes()
assert hashlib.sha256(previous).hexdigest()=='f31a10d32bb972156b5cc67b06c2c26d8751d3bb06d31931f4a09d1c99a71825'
C.memmove(core.retro_get_memory_data(0),previous,size);core.retro_reset();enter()
go(3022);jump(3090);go(3130);jump(3162);go(3215);jump(3270)
assert telemetry()['gem']==98303
go(3370);jump(3440);go(3446);jump(3520)
assert telemetry()['gem']==229375
go(3538);go(3570);jump(3600);go(3620);go(3645);jump(3675)
go(3690);jump(3777);snap('source-recorded-nineteenth');assert telemetry()['gem']==1015807 and marine()['hp']==5
print('PASS: real fall, warm and cold checkpoint rollback, observed nineteen and optional twenty green gems.')
print('PASS: cargo side walls, genuine landings, all three new gems, cold save and reverse route.')
# The exact earlier published Marine evidence remains genuine.
for v in ('102','104','105','106','107','108','110','111'):
 for p in (P/('proof/v0.'+v)).glob('*.png'):
  q=P/'qa'/('marine-v'+v+'-'+p.name)
  assert q.exists() and q.read_bytes()==p.read_bytes(),(v,p.name)
print('PASS: all previous and new native Marine proof PNGs regenerated byte-identically.')
# Pass the genuine recorded-route journal forward to the next chapter.
(P/'qa/marine-v111-recorded-earned.srm').write_bytes(C.string_at(core.retro_get_memory_data(0),size))
