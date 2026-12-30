"""Native source crate/upper guard, real earned v102 save and controller inputs."""
from pathlib import Path
import struct,hashlib
P=Path(__file__).resolve().parent.parent
s=(P/'qa/test_marine_v100_cargo.py').read_text()
s=s.split('def planes():')[0].replace("data=(P/'qa/marine-v99-earned.srm').read_bytes()","data=(P/'qa/marine-v102-earned.srm').read_bytes()")
exec(compile(s,str(P/'qa/test_marine_v100_cargo.py'),'exec'))
assert hashlib.sha256(data).hexdigest()=='6f468803edcc7e22df17c92334085b965a3e577265f3709493d3ecb50e648f57'
def v104():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['grip','pull','tier','grabs','tops','drops','bank','guardhp','guardhits','shots','skullgets'],struct.unpack('<11I',C.string_at(ptr+0x480+163*4,44))))
orig_run1=run1
camera_steps=[];last_camera=None
def run1(keys=()):
 global last_camera
 orig_run1(keys);q=telemetry()
 if q['screen']!=29:last_camera=None;return
 c=state80()['cx'];cy=state88()['cy'];cy=cy if cy<2**31 else cy-2**32
 if last_camera is not None:
  oldtick,ox,oy=last_camera;dt=q['tick']-oldtick
  if dt>0 and dt<=12:
   assert abs(c-ox)<=6*dt and abs(cy-oy)<=6*dt,(last_camera,q,c,cy)
   camera_steps.append((abs(c-ox),abs(cy-oy),dt))
 last_camera=(q['tick'],c,cy)
def snap(n):
 shot('marine-v104-'+n)
 print(n,telemetry(),v104(),marine(),state80(),state88(),flush=True)
enter();assert marine()['platform']==23 and telemetry()['gem']==1023 and yy()==98
snap('cold-start')
# Walk into wall, never snap to raised crate.
for j in range(30):run1([7])
snap('wall')
assert telemetry()['grounded'] and telemetry()['x']<=2052 and not v104()['grip']
# Jump at the visible contact lip, hold the real directional input.
step(4,[])
for j in range(80):
 run1([8,7] if j<4 else [7])
 if v104()['grip']:break
snap('hang');assert v104()['grip'] and not telemetry()['grounded']
for j in range(30):run1([])
snap('hold');assert v104()['grip'] and v104()['pull']==0
# Voluntary drop then genuine regrab.
step(4,[5])
for j in range(100):
 run1([])
 if telemetry()['grounded']:break
snap('dropped');assert telemetry()['grounded'] and not v104()['grip'] and v104()['drops']==1
step(4,[])
for j in range(90):
 run1([8,7] if j<4 else [7])
 if v104()['grip']:break
snap('regrab');assert v104()['grip']
poses=set()
for j in range(80):
 run1([4]);st=v104()
 if st['grip']:
  pose=st['pull']//4
  if pose not in poses:poses.add(pose);snap('pull-'+str(pose))
 if st['tier']==1 and telemetry()['grounded']:break
snap('crate-top');assert telemetry()['grounded'] and yy()==61 and v104()['tier']==1 and marine()['platform']==24
# Cold-save check, then genuine jump with normal controls toward upper deck.
step(4,[3]);step(12);assert telemetry()['screen']==4
save=C.string_at(core.retro_get_memory_data(0),size)
(P/'qa/marine-v104-crest.srm').write_bytes(save)
core.retro_reset();enter();snap('cold-crate-top');assert marine()['platform']==24 and yy()==61
step(4,[]);step(2,[8,7])
for j in range(160):
 q=telemetry();run1([7] if q['x']<2110 else [])
 if telemetry()['grounded']:break
snap('upper-board-land');assert v104()['tier']==2 and telemetry()['grounded'] and yy()==10
upper_earned=C.string_at(core.retro_get_memory_data(0),size)
print('PASS: actual crate hang, hold, release, regrab, pull, cold save and jump verified.',flush=True)
def uppercombat():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['comp','body','arrow','phase'],struct.unpack('<4I',C.string_at(ptr+0x480+174*4,16))))
# Actual source archer can wound player with a visible independent arrow.
go(2118);before=marine()['hp'];saw=False
for j in range(220):
 run1([])
 if uppercombat()['arrow'] and not saw:
  saw=True;snap('archer-shot')
 if marine()['hp']<before:break
snap('projectile-contact');assert saw and marine()['hp']==before-1
run1([]);run1([]);snap('source-hurt')
step(4,[3]);step(12);assert telemetry()['screen']==4
core.retro_reset();enter();assert marine()['hp']==before-1 and marine()['platform']==25
# Use actual sword from outside the guard body, then approach source skull.
go(2130);step(4,[]);step(4,[0])
for j in range(70):
 run1([])
 if not v104()['guardhp']:break
snap('archer-hit');assert not v104()['guardhp'] and v104()['guardhits']==1
go(2161);step(4,[]);step(4,[0])
for j in range(10):
 run1([])
 if 13<=telemetry()['attack']<=18:snap('skull-hit');break
step(12,[])
go(2180);snap('fourth-skull');assert marine()['extra']&1048576 and v104()['skullgets']==1 and telemetry()['gem']==1023
# Source next green gem is truly above the board. Walking does not award it.
go(2162);assert telemetry()['gem']==1023
step(4,[]);step(4,[8,6])
got=False
for j in range(160):
 q=telemetry();run1([6] if q['x']>2132 else [])
 if telemetry()['gem']==2047 and not got:
  got=True;assert not telemetry()['grounded'];snap('eleventh-gem-airborne')
 if telemetry()['grounded']:break
assert got and telemetry()['grounded'] and yy()==10
snap('eleventh-gem-return')
step(4,[3]);step(12);assert telemetry()['screen']==4
save=C.string_at(core.retro_get_memory_data(0),size)
assert save[:0xE00]==data[:0xE00] and save[0xEA0:]==data[0xEA0:]
(P/'qa/marine-v104-guard-earned.srm').write_bytes(save)
core.retro_reset();enter();snap('cold-guard-deck');assert marine()['platform']==25 and marine()['extra']&3145728==3145728 and telemetry()['gem']==2047
# Reverse to crate/lower ramp with authentic falling contact.
for j in range(180):
 q=telemetry();run1([6] if q['x']>2068 else [])
 if telemetry()['grounded'] and yy()==61:break
snap('reverse-crate');assert telemetry()['grounded'] and yy()==61
for j in range(180):
 q=telemetry();run1([6] if q['x']>2040 else [])
 if telemetry()['grounded'] and yy()==98:break
snap('reverse-lower');assert telemetry()['grounded'] and yy()==98 and marine()['extra']&3145728==3145728
print('PASS: actual upper archer projectile/contact, source fourth skull and cold reverse traversal verified.',flush=True)

# Independent cold branch from the actual earlier upper deck save: jump over the shot.
C.memmove(core.retro_get_memory_data(0),upper_earned,size);core.retro_reset();enter();assert marine()['platform']==25
go(2118);hp0=marine()['hp']
for j in range(140):
 run1([])
 if uppercombat()['phase']>=44:break
step(4,[8]);saw=False
for j in range(120):
 run1([])
 if uppercombat()['arrow'] and not saw:saw=True;snap('arrow-jump-near-miss')
 if saw and telemetry()['grounded']:break
assert saw and marine()['hp']==hp0 and telemetry()['grounded']
print('PASS: actual independent arrow jump near-miss verified.',flush=True)
for j in range(100):
 run1([7])
 if uppercombat()['body']:break
snap('guard-body-contact');assert uppercombat()['body'] and marine()['hp']==hp0-1 and v104()['guardhp']
print('PASS: actual independent archer body collision verified.',flush=True)
assert len(camera_steps)>30
print('SOURCE104_CAMERA',len(camera_steps),max(x/dt for x,y,dt in camera_steps),max(y/dt for x,y,dt in camera_steps),flush=True)
# All earlier registered Marine camera captures remain exact.
for p in (P/'proof/v0.102').glob('*.png'):
 q=P/'qa'/('marine-v102-'+p.name)
 assert q.exists() and q.read_bytes()==p.read_bytes(),p.name
print('PASS: all twelve previously verified v102 native source captures unchanged.')
