"""Actual native GBA ROM exercised with mGBA libretro; RAM only read for telemetry."""
from pathlib import Path
import ctypes as C,struct
import numpy as np
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent.parent
core=C.CDLL(__import__('os').environ.get('MGBA_LIBRETRO',str(P.parent/'tooling/emulator/usr/lib/x86_64-linux-gnu/libretro/mgba_libretro.so')))
class Info(C.Structure):
 _fields_=[('path',C.c_char_p),('data',C.c_void_p),('size',C.c_size_t),('meta',C.c_char_p)]
# Standard libretro memory map provides EWRAM even in mGBA builds which
# do not expose RETRO_MEMORY_SYSTEM_RAM directly.
class MD(C.Structure):
 _fields_=[('flags',C.c_uint64),('ptr',C.c_void_p),('offset',C.c_size_t),('start',C.c_size_t),('select',C.c_size_t),('disconnect',C.c_size_t),('len',C.c_size_t),('addrspace',C.c_char_p)]
class MM(C.Structure):
 _fields_=[('descriptors',C.POINTER(MD)),('num_descriptors',C.c_uint)]
ram_ptr=0;ram_size=0
ENV=C.CFUNCTYPE(C.c_bool,C.c_uint,C.c_void_p)
VID=C.CFUNCTYPE(None,C.c_void_p,C.c_uint,C.c_uint,C.c_size_t)
AUD=C.CFUNCTYPE(None,C.c_int16,C.c_int16)
BATCH=C.CFUNCTYPE(C.c_size_t,C.POINTER(C.c_int16),C.c_size_t)
POLL=C.CFUNCTYPE(None)
INPUT=C.CFUNCTYPE(C.c_int16,C.c_uint,C.c_uint,C.c_uint,C.c_uint)
contact_frames=0;pixformat=0;last=None;buttons=set();root=str(P/'qa').encode();captures=[];nframe=0;audio_chunks=[];cinerecord=False
@ENV
def env(cmd,data):
 global pixformat,ram_ptr,ram_size
 cmd&=65535
 if cmd==36:
  mm=C.cast(data,C.POINTER(MM))[0]
  for i in range(mm.num_descriptors):
   d=mm.descriptors[i]
   if d.start==0x02000000 and d.len>=0x40000:
    ram_ptr=d.ptr+d.offset;ram_size=d.len
  return True
 if cmd==10:pixformat=C.cast(data,C.POINTER(C.c_int))[0];return True
 if cmd in (9,31,30):C.cast(data,C.POINTER(C.c_char_p))[0]=root;return True
 if cmd==3:C.cast(data,C.POINTER(C.c_bool))[0]=True;return True
 if cmd==17:C.cast(data,C.POINTER(C.c_bool))[0]=False;return True
 return False
@VID
def video(data,w,h,pitch):
 global last,nframe
 if not data or data==C.c_void_p(-1).value:return
 raw=C.string_at(data,pitch*h)
 if pixformat==1:
  a=np.frombuffer(raw,np.uint8).reshape(h,pitch)[:,:w*4].reshape(h,w,4);rgb=a[:,:,[2,1,0]]
 else:
  a=np.frombuffer(raw,np.uint16).reshape(h,pitch//2)[:,:w]
  if pixformat==2:rgb=np.stack([((a>>11)&31)*255//31,((a>>5)&63)*255//63,(a&31)*255//31],axis=-1).astype(np.uint8)
  else:rgb=np.stack([((a>>10)&31)*255//31,((a>>5)&31)*255//31,(a&31)*255//31],axis=-1).astype(np.uint8)
 last=Image.fromarray(np.ascontiguousarray(rgb));nframe+=1
 if cinerecord:captures.append(last.copy())
@AUD
def audio(a,b):pass
@BATCH
def batch(samples,n):
 if cinerecord and n:audio_chunks.append(C.string_at(samples,n*4))
 return n
@POLL
def poll():pass
@INPUT
def input_state(port,dev,index,id):
 if port!=0:return 0
 if id==256:return sum(1<<x for x in buttons)
 return int(id in buttons)
for name,cb in [('environment',env),('video_refresh',video),('audio_sample',audio),('audio_sample_batch',batch),('input_poll',poll),('input_state',input_state)]:
 f=getattr(core,'retro_set_'+name);f.argtypes=[type(cb)];f(cb)
core.retro_get_memory_data.restype=C.c_void_p;core.retro_get_memory_data.argtypes=[C.c_uint]
core.retro_get_memory_size.restype=C.c_size_t;core.retro_get_memory_size.argtypes=[C.c_uint]
core.retro_load_game.argtypes=[C.POINTER(Info)];core.retro_load_game.restype=C.c_bool
core.retro_init()
rom=(P/'lady-sia-2-pilot.gba').read_bytes();buf=C.create_string_buffer(rom)
gi=Info(str(P/'lady-sia-2-pilot.gba').encode(),C.cast(buf,C.c_void_p),len(rom),None)
assert core.retro_load_game(C.byref(gi))
core.retro_set_controller_port_device(0,1)
def telemetry():
 ptr=(core.retro_get_memory_data(2) or ram_ptr);sz=(core.retro_get_memory_size(2) or ram_size)
 if not ptr or not sz:return {}
 data=C.string_at(ptr,sz);off=data.find(struct.pack('<I',0x53494132))
 if off<0:return {}
 a=struct.unpack_from('<16I',data,off)
 return dict(zip(['magic','tick','screen','x','y','mode','gem','face','grounded','attack','cine_frame','cine_time','cine_shown','cine_late','cine_audio','cine_finished'],a))
def step(n=1,keys=()):
 global buttons,contact_frames,busy_peak,busy_frame
 buttons=set(keys)
 for i in range(n):
  core.retro_run()
  q=telemetry()
  if q.get('screen')==2:
   v=sprite();assert v['expected']==v['drawn'] and v['failed']==0 and v['overflow']==0,(q,v)
   if v['bytes']>busy_peak:
    busy_peak=v['bytes'];busy_frame=(q.copy(),v.copy())
    if last is not None:last.save(P/'qa'/'skyway-worst-obj-frame.png')
   
  if q.get('screen')==2 and q.get('grounded'):
   r=summit()
   if 22<=r['surface']<=36:
    assert q['y']==r['contact_y'],('grounded contact mismatch',q,r)
    contact_frames+=1
 return telemetry()
def shot(name):
 assert last is not None
 last.save(P/'qa'/f'{name}.png')
 print(name,telemetry(),flush=True)

def climbstate():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['lever','lever_tutorial','grab','pull','guard6','guard7','bird3','thorn_hits','lever_uses'],struct.unpack('<9I',C.string_at(ptr+320,36))))
def energy():
 ptr=(core.retro_get_memory_data(2) or ram_ptr);return dict(zip(['energy','health','items','tutorial','page','charge','orb','guard4','guard5','shots','impacts','anim','audio','effects'],struct.unpack('<14I',C.string_at(ptr+256,56))))
def bridge():
 ptr=(core.retro_get_memory_data(2) or ram_ptr);return dict(zip(['cx','cy','gems','birds','cycles','peak','gameframes','overruns'],struct.unpack('<8I',C.string_at(ptr+64,32))))
def yy():
 y=telemetry()['y'];return y if y<0x80000000 else y-0x100000000
def info(label):print(label,telemetry(),climbstate(),energy(),bridge(),flush=True)
def move_to(x,keys,n=500):
 for j in range(n):
  q=telemetry()
  if (7 in keys and q['x']>=x) or (6 in keys and q['x']<=x):return
  step(1,keys)
 raise AssertionError(('move timeout',x,telemetry(),climbstate()))
def waitground(n=110):
 for j in range(n):
  if telemetry()['grounded']:return
  step(1)
 raise AssertionError(('ground timeout',telemetry(),climbstate()))

def cpstate():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['checkpoint','tutorial','skulls','extra_items','respawns','guard8','guard9','flash','ladder_attack','checkpoint_uses'],struct.unpack('<10I',C.string_at(ptr+384,40))))
def show(label):print(label,telemetry(),climbstate(),energy(),cpstate(),bridge(),flush=True)
def tap(k,n=3):step(n,[k]);step(4)

def summit():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['tutorial','gate','drummer','mace','tiptoe','blocks','wall_hits','ceiling_hits','drum_wounds','gate_uses','surface','contact_y'],struct.unpack('<12I',C.string_at(ptr+448,48))))
def check(label):
 q=telemetry();ss=summit();print(label,q,ss,bridge(),flush=True)
 if q['grounded']:assert q['y']==ss['contact_y'],(label,q,ss)
def boot(data):
 step(12);size=core.retro_get_memory_size(0)
 assert size==len(data);C.memmove(core.retro_get_memory_data(0),data,size);core.retro_reset()
 step(90);step(12,[3]);step(12);step(12,[8]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==5
 step(12,[8]);step(12);assert telemetry()['screen']==11;step(180)
 assert telemetry()['screen']==2

def ridge():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['tutorial','boar1','boar2','water_casts','spell_age','combo_step','heart','tree_pose','bg_x','bg_y','bird','spell_hits','boar1x','boar2x'],struct.unpack('<14I',C.string_at(ptr+576,56))))
def sprite():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['expected','drawn','bytes','peak_bytes','failed','overflow','vblank_over','climb_pose','frames','plan_late'],struct.unpack('<10I',C.string_at(ptr+512,40))))
def show10(label):
 check(label);print('sprites',sprite(),'ridge',ridge(),flush=True)
 assert sprite()['expected']==sprite()['drawn'] and sprite()['failed']==0

busy_peak=0;busy_frame=None
def sky():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['reach1','reach2','reach_phase','reach2_phase','blue','companion','owl_mode','owl_x','owl_y','owl_commands','owl_pose','skull_fx','reach_hits','fall_saved','reach2x'],struct.unpack('<15I',C.string_at(ptr+640,60))))
def show11(label):
 check(label);print('sprites',sprite(),'skyway',sky(),'energy',energy(),flush=True)
 assert sprite()['expected']==sprite()['drawn'] and sprite()['failed']==0
def jump_to(x,d,surface,n=130,attack_at=None):
 step(3,[d,8])
 struck=False
 for i in range(n):
  q=telemetry()
  if q['grounded'] and summit()['surface']==surface:return
  keys=[d] if (q['x']<x if d==7 else q['x']>x) else []
  if attack_at is not None and not struck and (q['x']>=attack_at if d==7 else q['x']<=attack_at):
   keys.append(0);step(3,keys);struck=True
  else:step(1,keys)
 raise AssertionError(('jump target',x,surface,telemetry(),summit(),sky()))
data=(P/'qa'/'fixtures'/'ridge-magic-tree.srm').read_bytes()
boot(data);assert telemetry()['gem']==15 and cpstate()['skulls']==3
shot('skyway-legacy')
# Source tree remains world-aligned during forward and reverse pan.
pan=[]
for tx,d,label in [(2090,6,'left'),(2130,7,'right')]:
 move_to(tx,[d]);step(5);shot('skyway-tree-pan-'+label)
 q=bridge();cy=q['cy'] if q['cy']<0x80000000 else q['cy']-0x100000000
 pan.append(dict(direction=label,camera=[q['cx'],cy],model_trunk_screen=[2159-q['cx'],-833-cy],tree_pose=ridge()['tree_pose'],world_trunk=[2159,-833]))
import json
(P/'qa/tree-pan-native.json').write_text(json.dumps(pan,indent=2))
assert pan[0]['world_trunk']==pan[1]['world_trunk'] and pan[0]['camera']!=pan[1]['camera']
# Deliberate near miss: step off source cap into gap, lower terrace catches
# actual body rather than fake invisible platform/teleport.
move_to(1975,[6]);step(2);waitground(180);show11('source near miss fall')
assert summit()['surface']==26 and sky()['fall_saved']>=1 and cpstate()['respawns']==0
shot('skyway-fall-to-lower-terrace')
# Return via the actual 154px ladder. Defeat/avoid remaining boar.
while telemetry()['x']<2090:
 step(3,[7,8]);step(32,[7]);waitground()
move_to(2130,[7]);step(3)
if telemetry()['x']>2137:move_to(2130,[6]);step(3)
step(180,[4]);waitground();show11('returned upper ladder')
assert summit()['surface']==28
# Both independent energy orb and enemy appear on-screen with real attack.
move_to(2013,[6]);step(3);show11('live enemy and blue energy')
shot('skyway-live-pickup')
# Collect animated source orb with ordinary jump; stand back on bridge.
step(3,[6,8,0]);shot('skyway-busy-air-slash')
for i in range(90):
 if telemetry()['grounded']:break
 step(1,[6] if telemetry()['x']>1999 else [])
show11('blue pickup collected');assert sky()['blue']==1 and energy()['energy']==5 and summit()['surface']==29
# Leap from the actual bridge edge, strike during air attack; source island
# is higher, so feet must actually land rather than walk across gap.
move_to(1992,[6]);step(2)
jump_to(1938,6,30,attack_at=1964)
show11('island landing');shot('skyway-island-enemy')
# If first strike missed, hold original facing and attack on real terrain.
for i in range(4):
 if sky()['reach1']==2:break
 step(3,[6,0]);step(35)
show11('enemy defeated');assert sky()['reach1']==2
shot('skyway-enemy-defeated')
# Three source floating ledges, 16th gem at actual airborne source position.
captures.clear();audio_chunks.clear();cinerecord=True
move_to(1905,[6]);step(2)
jump_to(1833,6,31)
show11('gem sixteen / first island');assert telemetry()['gem']==16
shot('skyway-gem16')
move_to(1818,[6]);step(2);jump_to(1755,6,32)
show11('second little island');shot('skyway-small-island')
move_to(1738,[6]);step(2);jump_to(1660,6,33)
show11('companion ledge');step(8);assert energy()['page']==17
cinerecord=False
Q=P/'qa/scenery-v24';Q.mkdir(exist_ok=True)
(Q/'native-rgb.raw').write_bytes(b''.join(np.asarray(f).tobytes() for f in captures))
(Q/'native-pcm.raw').write_bytes(b''.join(audio_chunks))
print('NATIVE VIDEO',len(captures),'frames',sum(map(len,audio_chunks))//4,'stereo samples',flush=True)
for i in range(3):
 shot('skyway-owl-tutorial-%d'%i);tap(8,4)
assert sky()['companion']==1
# Source shoulder command flight response; attack/carry label retained,
# carry mechanics not assumed from the recording.
step(5,[10,11]);step(8);show11('companion takeoff')
assert sky()['owl_commands']>=1
shot('skyway-companion-takeoff')
# Climb to upper bridge and collect actual gem17 along ladder.
move_to(1628,[6]);step(3);step(110,[4]);waitground()
show11('upper ladder and gem17');assert summit()['surface']==34 and telemetry()['gem']==17
shot('skyway-gem17')
# Flight independently continues with three actual flaps.
poses=set()
for j in range(90):
 step(1);poses.add(sky()['owl_pose'])
 if j%15==0:shot('skyway-owl-flight-%d'%j)
assert poses=={0,1,2}
# Approach the second source enemy, which walks along upper bridge.
move_to(1555,[6]);step(4);show11('upper enemy approach')
shot('skyway-upper-enemy')
# Shoulder command while opponent visible, then source sword attack(s).
step(5,[10,11]);step(30)
for j in range(8):
 if sky()['reach2']==2:break
 target=sky()['reach2x']+34
 if telemetry()['x']>target+3:move_to(target,[6]);step(2)
 elif telemetry()['x']<target-3:move_to(target,[7]);step(2);step(2,[6])
 step(3,[6,0]);step(35)
show11('upper enemy defeated');assert sky()['reach2']==2
shot('skyway-upper-corpse')
# Source gem18 over upper bridge. Jump to collect, then move toward next ladder.
if telemetry()['x']>1530:move_to(1530,[6]);step(2)
jump_to(1485,6,35)
show11('gem eighteen');assert telemetry()['gem']==18
shot('skyway-gem18')
move_to(1295,[6]);step(4);show11('next ladder base')
assert summit()['surface']==36
shot('skyway-next-ladder')
# Save & Quit, independently cold reopen; legitimate progress, no RAM writes.
step(8,[3]);step(12);assert telemetry()['screen']==8
step(12,[5]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==4
size=core.retro_get_memory_size(0);saved=C.string_at(core.retro_get_memory_data(0),size)
(P/'qa'/'skyway-companion.srm').write_bytes(saved)
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi));core.retro_set_controller_port_device(0,1)
boot(saved);show11('cold reopen')
assert telemetry()['gem']==18 and sky()['reach1']==2 and sky()['reach2']==2 and sky()['blue']==1 and sky()['companion']==1 and cpstate()['skulls']==3
shot('skyway-cold-reopen')
print('Peak actual OBJ bytes:',busy_peak,'worst frame:',busy_frame,'ground contacts:',contact_frames)
assert busy_peak<=16384 and bridge()['overruns']==0
print('PASS: source floating islands, real near-miss lower fall/reverse ladder, animated blue pickup and independent weapon enemy, air slash, owl tutorial and flight, 18 gems, two skulls, upper enemy, next ladder, cold save.',flush=True)
core.retro_unload_game();core.retro_deinit()
