"""Actual source fifth, raised and net decks, optional gem and blue orb."""
from pathlib import Path
import struct,hashlib
P=Path(__file__).resolve().parent.parent
s=(P/'qa/test_marine_v100_cargo.py').read_text();s=s.split('def planes():')[0].replace("data=(P/'qa/marine-v99-earned.srm').read_bytes()","data=(P/'qa/marine-v108-earned.srm').read_bytes()")
exec(compile(s,str(P/'qa/test_marine_v100_cargo.py'),'exec'))
assert hashlib.sha256(data).hexdigest()=='f31a10d32bb972156b5cc67b06c2c26d8751d3bb06d31931f4a09d1c99a71825'
def st110():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['phase','pages','runnerx','runnery','pose','bank','lands','gemgets','barrel','nextbank','newgems','netbank','netgems','orbs'],struct.unpack('<14I',C.string_at(ptr+0x480+198*4,56))))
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
   assert abs(c-ox)<=6*dt and abs(cy-oy)<=12*dt
   camera_steps.append((abs(c-ox),abs(cy-oy),dt))
 last_camera=(q['tick'],c,cy)
def snap(n):
 shot('marine-v110-'+n);print(n,telemetry(),st110(),marine(),state80(),state88(),sprite(),flush=True)
enter();assert marine()['platform']==33 and telemetry()['gem']==32767
go(3022);snap('fifth-gap-edge')
for j in range(240):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<3090 else [])
 if telemetry()['grounded'] and telemetry()['x']>=3058:break
snap('fifth-board');assert telemetry()['grounded'] and telemetry()['x']>=3058 and marine()['platform']==34 and yy()==90
go(3096)
for j in range(240):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<3162 else [])
 if telemetry()['gem']==65535 and not telemetry()['grounded'] and 'air16' not in globals():
  air16=True;snap('optional-gem16-air')
 if telemetry()['grounded'] and telemetry()['x']>=3146:break
snap('raised-board');assert telemetry()['grounded'] and telemetry()['gem']==65535 and marine()['platform']==35 and yy()==58
go(3215)
for j in range(240):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<3270 else [])
 if telemetry()['gem']==131071 and not telemetry()['grounded'] and 'air17' not in globals():
  air17=True;snap('green-gem17-air')
 if telemetry()['grounded'] and telemetry()['x']>=3235:break
snap('net-deck');assert telemetry()['grounded'] and telemetry()['gem']==131071 and marine()['platform']==36 and yy()==19 and st110()['netgems']==2
go(3370);snap('source-orb-approach')
for j in range(240):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<3440 else [])
 if st110()['orbs'] and not telemetry()['grounded'] and 'orbproof' not in globals():
  orbproof=True;snap('blue-orb-air')
 if telemetry()['grounded'] and telemetry()['x']>=3395:break
snap('ramp-landing');assert telemetry()['grounded'] and marine()['platform']==37 and st110()['orbs']==1 and marine()['extra']&33554432
step(4,[3]);step(12);assert telemetry()['screen']==4
saved=C.string_at(core.retro_get_memory_data(0),size)
assert saved[:0xE00]==data[:0xE00] and saved[0xEA0:]==data[0xEA0:]
(P/'qa/marine-v110-earned.srm').write_bytes(saved)
last_camera=None;core.retro_reset();enter();snap('cold-ramp');assert marine()['platform']==37 and telemetry()['gem']==131071 and marine()['extra']&33554432
go(3370);snap('reverse-net');assert marine()['platform']==36 and yy()==19 and st110()['orbs']==0
print('SOURCE110_CAMERA',len(camera_steps),max(x/dt for x,y,dt in camera_steps),max(y/dt for x,y,dt in camera_steps))
print('PASS: actual fifth, raised and net board, two source green gems, source blue orb, cold save and reverse ramp.')
# Reverse all newly crossed source gaps, preserving the two gems and orb.
go(3240)
for j in range(240):
 q=telemetry();run1(([6,8] if j<4 else [6]) if q['x']>3190 else [])
 if telemetry()['grounded'] and telemetry()['x']<=3220:break
snap('reverse-raised-board');assert telemetry()['grounded'] and marine()['platform']==35 and yy()==58 and telemetry()['gem']==131071
go(3150)
for j in range(240):
 q=telemetry();run1(([6,8] if j<4 else [6]) if q['x']>3090 else [])
 if telemetry()['grounded'] and telemetry()['x']<=3132:break
snap('reverse-fifth-board');assert telemetry()['grounded'] and marine()['platform']==34 and yy()==90
go(3060)
for j in range(240):
 q=telemetry();run1(([6,8] if j<4 else [6]) if q['x']>3000 else [])
 if telemetry()['grounded'] and telemetry()['x']<=3026:break
snap('reverse-fourth-board');assert telemetry()['grounded'] and marine()['platform']==33 and yy()==98 and telemetry()['gem']==131071 and marine()['extra']&33554432
# Real fall, no artificial reset: earlier actual checkpoint clears late
# pickups and conversation exactly as on the source retry.
lives0=marine()['lives']
for j in range(220):
 q=telemetry();run1([7] if q['x']<3040 else [])
 if telemetry()['screen']!=29:break
snap('deliberate-gap-fall');assert telemetry()['screen']==11
dead=C.string_at(core.retro_get_memory_data(0),size)
for j in range(180):
 step(1,[])
 if telemetry()['screen']==29:break
snap('warm-checkpoint');assert marine()['platform']==29 and telemetry()['gem']==4095 and marine()['lives']==lives0-1 and not (marine()['extra']&33554432)
C.memmove(core.retro_get_memory_data(0),dead,size);core.retro_reset();enter();assert marine()['platform']==29 and telemetry()['gem']==4095 and marine()['lives']==lives0-1
# A replay of the actual previous earned save, deliberately matching the
# source recorded route: miss the optional fifth-board green, collect
# the next green above the high net. User can backtrack for the missed one.
C.memmove(core.retro_get_memory_data(0),data,size);last_camera=None;core.retro_reset();enter()
go(3022)
for j in range(240):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<3090 else [])
 if telemetry()['grounded'] and telemetry()['x']>=3058:break
go(3130)
for j in range(240):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<3162 else [])
 if telemetry()['grounded'] and telemetry()['x']>=3146:break
snap('optional-missed');assert telemetry()['grounded'] and marine()['platform']==35 and telemetry()['gem']==32767
go(3215)
for j in range(240):
 q=telemetry();run1(([7,8] if j<4 else [7]) if q['x']<3270 else [])
 if telemetry()['grounded'] and telemetry()['x']>=3235:break
snap('recorded-route-sixteenth');assert telemetry()['grounded'] and telemetry()['gem']==98303 and marine()['platform']==36
print('PASS: genuine reverse three gaps, one-life warm/cold checkpoint rollback and optional miss with source recorded sixteen-gem route.')
# All published native Marine proof captures must be genuinely regenerated.
for v in ('102','104','105','106','107','108','110'):
 for p in (P/('proof/v0.'+v)).glob('*.png'):
  q=P/'qa'/('marine-v'+v+'-'+p.name)
  assert q.exists() and q.read_bytes()==p.read_bytes(),(v,p.name)
print('PASS: all v0.102/v0.104/v0.105/v0.106/v0.107/v0.108/v0.110 native proof PNGs regenerated byte-identically.')
