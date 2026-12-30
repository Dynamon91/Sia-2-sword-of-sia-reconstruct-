"""Actual native high ledge/blue orb controller test."""
from pathlib import Path
import struct,hashlib
P=Path(__file__).resolve().parent.parent
s=(P/'qa/test_marine_v100_cargo.py').read_text();s=s.split('def planes():')[0].replace("data=(P/'qa/marine-v99-earned.srm').read_bytes()","data=(P/'qa/marine-v104-guard-earned.srm').read_bytes()")
exec(compile(s,str(P/'qa/test_marine_v100_cargo.py'),'exec'))
assert hashlib.sha256(data).hexdigest()=='a02f9d6d576632f58e7738ec501a7b1afdc9c94dd981211dd5bcac92f78b571a'
def high105():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['grip','pull','grabs','tops','drops','orbgets','bank'],struct.unpack('<7I',C.string_at(ptr+0x480+178*4,28))))
def tier104():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return struct.unpack('<I',C.string_at(ptr+0x480+165*4,4))[0]
def energy():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return struct.unpack('<I',C.string_at(ptr+0x480+135*4,4))[0]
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
   assert abs(c-ox)<=6*dt and abs(cy-oy)<=6*dt,(last_camera,q,c,cy)
   camera_steps.append((abs(c-ox),abs(cy-oy),dt))
 last_camera=(q['tick'],c,cy)
def snap(n):
 shot('marine-v105-'+n);print(n,telemetry(),high105(),marine(),state80(),state88(),tier104(),energy(),flush=True)
enter();assert marine()['platform']==25 and telemetry()['gem']==2047 and yy()==10
go(2215);assert energy()==4 and not marine()['extra']&4194304
go(2140);snap('approach');assert not high105()['grip']
for j in range(90):
 run1([8,7] if j<4 else [7])
 if high105()['grip']:break
snap('hang');assert high105()['grip'] and not telemetry()['grounded']
for j in range(25):run1([])
snap('hold');assert high105()['grip'] and high105()['pull']==0
step(4,[5])
for j in range(120):
 run1([])
 if telemetry()['grounded']:break
snap('release');assert telemetry()['grounded'] and yy()==10 and high105()['drops']==1
go(2140);step(4,[])
for j in range(90):
 run1([8,7] if j<4 else [7])
 if high105()['grip']:break
snap('regrab');assert high105()['grip']
poses=set()
for j in range(90):
 run1([4]);st=high105()
 if st['grip']:
  pose=st['pull']//4
  if pose not in poses:poses.add(pose);snap('pull-'+str(pose))
 if tier104()==3 and telemetry()['grounded']:break
assert poses=={0,1,2,3}
snap('high-crest');assert tier104()==3 and telemetry()['grounded'] and yy()==-52 and marine()['platform']==26
before=energy();go(2215);snap('blue-orb');assert energy()==5 and high105()['orbgets']==1 and marine()['extra']&4194304
go(2278);snap('high-barrel-right');assert yy()==-44
step(4,[3]);step(12);assert telemetry()['screen']==4
saved=C.string_at(core.retro_get_memory_data(0),size)
assert saved[:0xE00]==data[:0xE00] and saved[0xEA0:]==data[0xEA0:]
(P/'qa/marine-v105-earned.srm').write_bytes(saved)
core.retro_reset();enter();snap('cold-high-board');assert marine()['platform']==26 and energy()==5 and telemetry()['gem']==2047 and yy()==-52
print('PASS: high ledge hang, voluntary release/regrab, four source pull cels, blue orb, barrel and cold save verified.')
go(2215);assert energy()==5 and high105()['orbgets']==0
# Reverse into prior source guard deck with the earned orb preserved.
for j in range(150):
 q=telemetry();run1([6] if q['x']>2135 else [])
 if telemetry()['grounded'] and yy()==10:break
snap('reverse-guard')
assert telemetry()['grounded'] and yy()==10 and tier104()==2 and energy()==5 and marine()['extra']&4194304
# Independent actual acquired-save restart; prior charge convention remains
# playable (not a claim that the source footage shows an orb cast here).
C.memmove(core.retro_get_memory_data(0),saved,size);core.retro_reset();enter();assert energy()==5
step(4,[]);step(32,[0]);snap('held-charge')
step(4,[]);snap('cast-released')
assert energy()==4
print('PASS: reverse guard return and held-B source-compatible magic release verified.')

assert len(camera_steps)>35
print('SOURCE105_CAMERA',len(camera_steps),max(x/dt for x,y,dt in camera_steps),max(y/dt for x,y,dt in camera_steps))
for v in ['102','104']:
 for p in (P/('proof/v0.'+v)).glob('*.png'):
  q=P/'qa'/('marine-v'+v+'-'+p.name);assert q.exists() and q.read_bytes()==p.read_bytes(),p.name
print('PASS: all 35 prior Marine source proof images unchanged.')
