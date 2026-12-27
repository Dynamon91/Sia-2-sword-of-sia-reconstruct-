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
pixformat=0;last=None;buttons=set();root=str(P/'qa').encode();captures=[];nframe=0;audio_chunks=[];cinerecord=False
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
 if not cinerecord and nframe%5==0:captures.append(last.copy())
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
audio_edges=[]
last_audio=None
def step(n=1,keys=()):
 global buttons,last_audio
 buttons=set(keys)
 for i in range(n):
  core.retro_run()
  ptr=core.retro_get_memory_data(2) or ram_ptr
  if ptr:
   v=struct.unpack('<20I',C.string_at(ptr+0x3c0,80))
   if v[0]==0x41554432:
    key=v[1:17]
    if key!=last_audio:
     audio_edges.append(dict(t=telemetry(),active=v[1],pending=v[2],loops=v[3],wraps=v[4],wrap_with_effect=v[5],suppressed=v[6],preemptions=v[7],last_started=v[8],requested=list(v[9:13]),started=list(v[13:17])))
     last_audio=key
 return telemetry()
def shot(name):
 assert last is not None
 last.save(P/'qa'/f'{name}.png')
 print(name,telemetry(),flush=True)
q=step(90);print('boot',q,flush=True);assert q and q['screen']==0
shot('01-title')
step(2,[3]);step(3);assert telemetry()['screen']==1;shot('02-menu')
step(12,[8]);step(12);assert telemetry()['screen']==4
step(8,[8]);q=step(30);assert q['screen']==3 and q['cine_audio']==1
q=step(4,[3]);q=step(8);assert q['screen']==11;shot('route-loading')
q=step(180);assert q['screen']==2 and q['cine_audio']==0
def bridge():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 a=struct.unpack('<8I',C.string_at(ptr+64,32))
 return dict(zip(['cx','cy','gems','birds','cycles','peak','gameframes','overruns'],a))
def snap(name):
 step(2);shot(name);print('bridge',bridge(),flush=True)
snap('bridge-opening')
# Move to the original starting ladder by ordinary inputs.
while telemetry()['x']<110:step(1,[7])
step(1)
step(62,[4]);q=telemetry();print('plateau',q,bridge(),flush=True)
assert q['gem']==1 and q['y']==86
snap('bridge-first-gem')
while telemetry()['x']<134:step(1,[7])
step(1)
step(2,[7,8]);q=step(30,[7]);print('jump to bridge',q,bridge(),flush=True)
snap('bridge-jump')
if q['mode']==5:step(4,[4,7])
# Continue over the observed floating ledge with ordinary pad.
for j in range(60):
 q=telemetry()
 if q['y']<=41 and q['grounded'] and q['x']>=186:break
 step(1,[7])
q=telemetry();print('landed',q,bridge(),flush=True)
assert q['x']>=186 and q['y']<=41 and q['grounded']
snap('bridge-land')
while telemetry()['x']<300:step(1,[7])
q=telemetry();print('gem2',q,bridge(),flush=True);assert q['gem']==2
snap('bridge-second-gem')
while telemetry()['x']<430:step(1,[7])
step(20);q=telemetry();print('ledge',q,bridge(),flush=True)
assert q['x']>=420 and bridge()['birds']!=0
snap('bridge-birds-fly')

def cliffstate():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['guard','hits','crawl','cliff','ladder'],struct.unpack('<5I',C.string_at(ptr+96,20))))
def info(label): print(label,telemetry(),bridge(),cliffstate(),flush=True)
def move_to(x,keys,n=500):
 for i in range(n):
  q=telemetry()
  if (7 in keys and q['x']>=x) or (6 in keys and q['x']<=x):break
  step(1,keys)
 else: raise AssertionError(('movement timeout',x,telemetry(),cliffstate()))
# First gap: take off from the slope lip, cross to the second cliff.
move_to(460,[7]);step(1)
step(1,[7,8]);step(28,[7]);info('gap airborne');shot('cliff-gap-jump')
for j in range(40):
 if telemetry()['grounded'] and telemetry()['x']>=520:break
 step(1,[7])
info('second cliff');assert telemetry()['grounded'] and cliffstate()['cliff']
shot('cliff-second-ledge')
# deliberately stand under the roots: hit must occur, then use down+right.
move_to(578,[7]);step(10,[7]);info('spike hit');assert cliffstate()['hits']>=1
move_to(674,[5,7]);info('crawled');assert telemetry()['mode']==6
shot('cliff-crawl-end')
step(1)
# Jump through the two recorded green gems.
move_to(722,[7]);step(1);step(1,[7,8])
for j in range(45):
 q=telemetry()
 if q['x']>=786:step(1)
 else:step(1,[7])
 if j>5 and q['grounded']:break
info('upper gems');shot('cliff-gems')
assert telemetry()['gem']>=4
# Reverse along original narrow crawl passage and leap left to the guard.
move_to(673,[6]);step(1);move_to(574,[5,6]);shot('cliff-crawl-return');step(1)
move_to(526,[6]);step(1);step(1,[6,8])
for j in range(50):
 q=telemetry()
 if q['grounded'] and q['x']<=468:break
 step(1,[6])
info('guard platform');assert telemetry()['grounded'] and telemetry()['x']<=468
shot('cliff-guard')
move_to(428,[6]);step(1);step(1,[0]);step(20);info('guard defeated')
assert cliffstate()['guard']==2 and telemetry()['gem']==5
shot('cliff-guard-defeated')
move_to(395,[6]);step(90,[4]);info('ladder climb')
assert cliffstate()['ladder']==1
shot('cliff-ladder-top')

def upperstate():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['guard2','mace','upper','loading_count'],struct.unpack('<4I',C.string_at(ptr+192,16))))
# Defeat the second guard from the top of the original ladder.
step(2,[7]);step(1);step(1,[0]);step(18)
print('upper guard',telemetry(),upperstate(),flush=True)
assert upperstate()['guard2']==2
shot('route-upper-guard-defeated')
# Cross the newly recovered bridge, deliberately jump over gem 6. The actual
# captured gem is in the air; jump after passing below its reach instead.
move_to(451,[7]);step(1);step(1,[7,8]);step(40,[7]);move_to(552,[7]);step(3,[7]);info('bridge crossed');shot('route-upper-bridge')
assert not bridge()['gems']&32,('gem6 should remain missed',bridge())
assert upperstate()['upper']==1 and telemetry()['x']>=552
# Gem 6 might be collected by walking (source y is just above player head).
# For missed-item test we deliberately bypass gem 7 by keeping low initially,
# then return to the left crossing and take it with a jump.
move_to(680,[7]);step(2);info('rocky rise');shot('route-rocky-rise')
move_to(740,[7]);step(2);print('after lower pass',telemetry(),upperstate(),flush=True)
# Return across same bridge to upper shelf, no load or forced state reset.
move_to(490,[6]);step(2);print('back across bridge',telemetry(),upperstate(),flush=True)
assert telemetry()['x']<500 and upperstate()['guard2']==2 and bridge()['gems']&32
assert bridge()['gems']&64,bridge()
shot('route-return-shelf')
# If gem 6 remains uncollected this jump recovers it. If already collected,
# revisiting must not respawn it.
before=telemetry()['gem']
step(1,[8]);step(30);print('return gem',telemetry(),upperstate(),flush=True)
# Proceed back to the rocky rise, leap through source gem 7.
move_to(695,[7]);step(1);step(1,[7,8]);step(15,[7]);step(25)
print('rise pickup',telemetry(),upperstate(),flush=True)
# Third guard on the source plateau, approach with facing right and sword.
move_to(765,[7]);step(1);step(1,[0]);step(22)
print('mace enemy',telemetry(),upperstate(),flush=True)
assert upperstate()['mace']==2
shot('route-mace-defeated')
assert bridge()['overruns']==0

def energy_state():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['energy','health','items','tutorial','page','charge','orb','guard4','guard5','shots','impacts','anim','audio','effects'],struct.unpack('<14I',C.string_at(ptr+256,56))))
print('energy pickups',energy_state(),flush=True)
assert energy_state()['energy']>0 and energy_state()['items']&2
assert energy_state()['audio'] and energy_state()['effects']>=7
# Initiate source sign tutorial by walking toward the cliff edge.
move_to(825,[7]);step(4);print('tutorial',energy_state(),flush=True)
assert energy_state()['page']==0
for i in range(5):
 assert energy_state()['page']==i
 shot(f'energy-tutorial-{i+1}')
 step(3,[8]);step(5)
assert energy_state()['tutorial']==1 and energy_state()['page']==0xffffffff
# Hold B, aim right and release (actual source tutorial mechanic).
before=energy_state()['energy'];step(1,[0]);step(20,[0]);step(12,[7,0]);assert energy_state()['charge']==1
shot('energy-charge')
step(3);assert energy_state()['shots']==1 and energy_state()['energy']==before-1
shot('energy-projectile')
step(28);print('orb hit',energy_state(),flush=True)
# Jump across source gap and retrieve eighth gem. The projectile may hit
# the landing guard (not automatically force a kill on the first hit).
move_to(850,[7]);step(1);step(1,[7,8])
for j in range(65):
 step(1,[7] if telemetry()['x']<966 else [])
 if telemetry()['grounded'] and telemetry()['x']>=932:break
print('landing',telemetry(),energy_state(),flush=True);assert telemetry()['grounded'] and telemetry()['x']>=932
assert telemetry()['gem']==8
shot('energy-next-platform')
# Approach the patrol and attack normally.
for j in range(60):
 step(1,[7,0] if j%18==0 else [7])
 if energy_state()['guard4']==2:break
print('next guard',telemetry(),energy_state(),flush=True);assert energy_state()['guard4']==2
shot('energy-guard4-defeated')
# Cross second observed gap to the wooden bridge.
move_to(1072,[7]);step(1);step(1,[7,8])
for j in range(68):
 step(1,[7] if telemetry()['x']<1170 else [])
 if telemetry()['grounded'] and telemetry()['x']>=1152:break
print('bridge landing',telemetry(),energy_state(),flush=True);assert telemetry()['grounded'] and telemetry()['x']>=1152
shot('energy-bridge')
move_to(1180,[7]);step(1);step(1,[0]);step(20);print('bridge guard',energy_state(),flush=True);assert energy_state()['guard5']==2
shot('energy-bridge-guard')
move_to(1350,[7]);step(3);print('right ledge',telemetry(),energy_state(),bridge(),flush=True);assert telemetry()['grounded'] and telemetry()['x']>=1350
shot('energy-right-ledge')
assert bridge()['overruns']==0
# Save & Quit and cold load authentic battery SRAM, ensure campaign v06 flags
# and all previous item/guard states survive, plus tutorial no longer repeats.
step(8,[3]);step(12);assert telemetry()['screen']==8
step(12,[5]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==4
ptr=core.retro_get_memory_data(0);size=core.retro_get_memory_size(0)
(P/'qa'/'eight-gem-energy.srm').write_bytes(C.string_at(ptr,size))
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi));core.retro_set_controller_port_device(0,1)
step(12);ptr=core.retro_get_memory_data(0);assert core.retro_get_memory_size(0)==size
C.memmove(ptr,(P/'qa'/'eight-gem-energy.srm').read_bytes(),size);core.retro_reset()
step(90);step(12,[3]);step(12);assert telemetry()['screen']==1
step(12,[8]);step(12);assert telemetry()['screen']==4
step(12,[8]);step(12);assert telemetry()['screen']==5
step(12,[8]);step(12);assert telemetry()['screen']==11
step(180);assert telemetry()['screen']==2 and telemetry()['gem']==8
assert energy_state()['energy']==4 and energy_state()['health']==4 and energy_state()['tutorial']==1 and energy_state()['guard4']==energy_state()['guard5']==2
shot('energy-cold-save')
print('PASS: native tutorial pages, source sound playback/trigger, charge/release, eight gems, five defeated guards, two gaps and bridge.',flush=True)
core.retro_unload_game();core.retro_deinit()
captures[0].save(P/'qa/energy-gameplay.gif',save_all=True,append_images=captures[1:],duration=84,loop=0)

import json
(P/"qa/audio-v22/energy-route-events.json").write_text(json.dumps(audio_edges,indent=2))
print("audio events",len(audio_edges),audio_edges[-1],flush=True)
