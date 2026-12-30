"""Source first pursuit, real native controller input from v106 earned save."""
from pathlib import Path
import struct,hashlib
P=Path(__file__).resolve().parent.parent
s=(P/'qa/test_marine_v100_cargo.py').read_text();s=s.split('def planes():')[0].replace("data=(P/'qa/marine-v99-earned.srm').read_bytes()","data=(P/'qa/marine-v106-earned.srm').read_bytes()")
exec(compile(s,str(P/'qa/test_marine_v100_cargo.py'),'exec'))
assert hashlib.sha256(data).hexdigest()=='66713831ba03804bc15819b38bb187882fe27fe8b28a812175302affaf7e66f5'
def st107():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['phase','pages','runnerx','runnery','pose','bank','lands','gemgets','barrel'],struct.unpack('<9I',C.string_at(ptr+0x480+198*4,36))))
orig_run1=run1
camera_steps=[];last_camera=None
def run1(keys=()):
 global last_camera
 orig_run1(keys);q=telemetry()
 if q['screen']!=29:last_camera=None;return
 c=state80()['cx'];cy=state88()['cy'];cy=cy if cy<2**31 else cy-2**32
 if last_camera is not None:
  oldtick,ox,oy=last_camera;dt=q['tick']-oldtick
  if 0<dt<=12:
   assert abs(c-ox)<=6*dt and abs(cy-oy)<=12*dt,(last_camera,q,c,cy)
   camera_steps.append((abs(c-ox),abs(cy-oy),dt))
 last_camera=(q['tick'],c,cy)
def snap(n):
 shot('marine-v107-'+n);print(n,telemetry(),st107(),marine(),state80(),state88(),sprite(),flush=True)
enter();assert marine()['platform']==29 and telemetry()['gem']==4095
for j in range(50):
 run1([7])
 if st107()['phase']==1:break
for j in range(30):run1([])
snap('sia-dialogue');assert st107()['phase']==1
x=telemetry()["x"];step(4,[8])
for j in range(30):run1([])
snap('runner-dialogue');assert st107()['phase']==2 and telemetry()['x']==x
step(4,[0])
for j in range(3):run1([])
snap('conversation-cleared');assert st107()['phase']==0 and st107()['pages']==2 and marine()['extra']&16777216
poses=set()
for j in range(180):
 run1([7]);poses.add(st107()['pose'])
 if telemetry()['x']>=2598:break
snap('first-cargo-barrel');assert telemetry()['grounded'] and telemetry()['x']>=2595 and telemetry()['x']<=2599
# Jump from actual deck across raised barrel, then walk to edge.
for j in range(180):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<2630 else [])
 if telemetry()['grounded'] and telemetry()['x']>=2622:break
snap('first-gap-edge');assert telemetry()['grounded'] and telemetry()['x']>=2622 and yy()==91
for j in range(200):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<2730 else [])
 if st107()['gemgets'] and not telemetry()['grounded'] and 'airproof' not in globals():
  airproof=True;snap('green-gem13-air')
 if telemetry()['grounded'] and telemetry()['x']>=2698:break
snap('board-landing');assert telemetry()['grounded'] and telemetry()['x']>=2698 and telemetry()['gem']==8191 and marine()['platform']==31
assert st107()['gemgets']==1
step(4,[3]);step(12);assert telemetry()['screen']==4
saved=C.string_at(core.retro_get_memory_data(0),size)
assert saved[:0xE00]==data[:0xE00] and saved[0xEA0:]==data[0xEA0:]
(P/'qa/marine-v107-earned.srm').write_bytes(saved)
core.retro_reset();enter();snap('cold-board');assert marine()['platform']==31 and telemetry()['gem']==8191 and marine()['extra']&16777216
print('PASS: actual source dialogue, runner chase, barrel, first gap, gem13 and cold save',flush=True)
# Reverse jump crosses the same physical gap, not an automatic teleport.
for j in range(60):
 q=telemetry();run1([6] if q['x']>2705 else [])
 if q['x']<=2705 and q['grounded']:break
assert telemetry()['grounded'] and telemetry()['x']>=2698
for j in range(200):
 q=telemetry();run1(([6,8] if j<4 else [6]) if q['x']>2628 else [])
 if telemetry()['grounded'] and telemetry()['x']<=2636:break
snap('reverse-gap');assert telemetry()['grounded'] and telemetry()['x']<=2636 and telemetry()['x']>2621 and telemetry()['gem']==8191
# Deliberately walk into the source gap without jumping. Restore the actual
# pre-dialogue checkpoint snapshot; no fabricated state or second award.
lives0=marine()['lives']
for j in range(200):
 q=telemetry();run1([7] if q['x']<2670 else [])
 if telemetry()['screen']!=29:break
snap('deliberate-gap-fall');assert telemetry()['screen']==11
dead=C.string_at(core.retro_get_memory_data(0),size)
for j in range(180):
 step(1,[])
 if telemetry()['screen']==29:break
snap('checkpoint-rollback');assert marine()['platform']==29 and telemetry()['gem']==4095 and marine()['lives']==lives0-1 and not (marine()['extra']&16777216)
C.memmove(core.retro_get_memory_data(0),dead,size);core.retro_reset();enter();assert marine()['platform']==29 and telemetry()['gem']==4095 and marine()['lives']==lives0-1
assert len(poses)>=3 and len(camera_steps)>70
print('SOURCE107_CAMERA',len(camera_steps),max(x/dt for x,y,dt in camera_steps),max(y/dt for x,y,dt in camera_steps))
print('PASS: true reverse gap, deliberate water fall and warm/cold checkpoint rollback.')
# All published native proof captures must be genuinely regenerated.
for v in ('102','104','105','106','107'):
 for p in (P/('proof/v0.'+v)).glob('*.png'):
  q=P/'qa'/('marine-v'+v+'-'+p.name)
  assert q.exists() and q.read_bytes()==p.read_bytes(),(v,p.name)
print('PASS: all v0.102/v0.104/v0.105/v0.106/v0.107 native proof PNGs regenerated byte-identically.')
