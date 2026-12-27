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
contact_frames=0;bayou_contact=0;bayou_ticks=[];bayou_seen=set();pixformat=0;last=None;buttons=set();root=str(P/'qa').encode();captures=[];nframe=0;audio_chunks=[];cinerecord=False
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
vertical_seen=set();vertical_draw=[]
def step(n=1,keys=()):
 global buttons,contact_frames,busy_peak,busy_frame,bayou_contact
 buttons=set(keys)
 for i in range(n):
  core.retro_run()
  q=telemetry()
  if q.get('screen')==14:
   v=sprite();b=bayou()
   ptr=core.retro_get_memory_data(2) or ram_ptr
   if v['failed'] or v['overflow'] or v['plan_late'] or v['vblank_over']:
    print('FAIL_TIMING',struct.unpack('<5I',C.string_at(ptr+0x480+19*4,20)), 'far-near',struct.unpack('<2I',C.string_at(ptr+0x480+108*4,8)),'state',q,b,v,flush=True)
   assert not v['failed'] and not v['overflow'] and not v['plan_late'] and not v['vblank_over'],(q,v)
   if q['grounded']:assert q['y']==b['foot'];bayou_contact+=1
   ptr=core.retro_get_memory_data(2) or ram_ptr
   bayou_ticks.append(struct.unpack('<5I',C.string_at(ptr+0x480+19*4,20)))
   bayou_seen.add(b['cx'])
   cy=struct.unpack('<i',C.string_at(ptr+0x480+97*4,4))[0];vertical_seen.add(cy)
   if cy<0:vertical_draw.append(bayou_ticks[-1][0])
  if q.get('screen')==2:
   v=sprite();
   if (v['vblank_over'] or v['plan_late']) and not globals().get('late_seen'):print('FIRST LATE',q,v,bridge(),ending(),flush=True);globals()['late_seen']=1
   assert v['expected']==v['drawn'] and v['failed']==0 and v['overflow']==0,(q,v)
   if v['bytes']>busy_peak:
    busy_peak=v['bytes'];busy_frame=(q.copy(),v.copy())
    if last is not None:last.save(P/'qa'/'finish-worst-obj-frame.png')
   
  if q.get('screen')==2 and q.get('grounded'):
   r=summit()
   if 22<=r['surface']<=50:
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
   shot("finish-final-guard-live");keys.append(0);step(3,keys);struck=True
  else:step(1,keys)
 raise AssertionError(('jump target',x,surface,telemetry(),summit(),sky()))

def high():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 return dict(zip(['guard','bird','bird_x','bird_y','guard_x','guard_hits','branch_climb','upper_climb'],struct.unpack('<8I',C.string_at(ptr+704,32))))
def state(label):
 show11(label);print('HIGH',high(),'SKULL',cpstate()['skulls'],flush=True)

def finalcliff():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 v=struct.unpack('<16I',C.string_at(ptr+768,64))
 return dict(wallguard=v[0],guard_hits=v[1],shot=v[2],shot_x=v[3],shot_y=v[4],sack_hits=v[5],sack_pose=list(v[6:10]),bottom=[x if x<0x80000000 else x-0x100000000 for x in v[10:14]],bird_flags=v[14],highjump=v[15])
def st(label):
 state(label);print('FINAL CLIFF',finalcliff(),flush=True)

def ending():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 v=struct.unpack('<19I',C.string_at(ptr+832,76))
 return dict(boars=list(v[:3]),boar_x=list(v[3:6]),guard=v[6],guard_hits=v[7],clear_age=v[8],cleared=v[9],seconds=v[10],gems=v[11],skull_pickups=v[12],skull_points=v[13],health=v[14],energy=v[15],rating=v[16],defeats=v[17],tree_pose=v[18])
def fin(label):
 st(label);print('END',ending(),flush=True)

def bayou():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['magic','platform','safe','gems','falls','seq','foot','dialogue','oldx','cx','farcx','health','tentpose','enemyx','hits','attackhits','tent','creature','water'],struct.unpack('<19I',C.string_at(ptr+0x480,76))))
def vstep(n=1,keys=()):
 step(n,keys)
 if telemetry()['screen']==14:
  q=telemetry();b=bayou();v=sprite()
  assert b['cx']//2==b['farcx']
  assert not v['failed'] and not v['overflow'] and not v['plan_late'] and not v['vblank_over'],(q,v)
  if q['grounded']:assert q['y']==b['foot'],(q,b)
def snap(name):
 last.save(P/'qa'/('bayou-'+name+'.png'));print(name,telemetry(),bayou(),sprite(),guard_state(),thrower(),flush=True)
def enter(cold=False,gems_expected=22):
 step(90);tap(3);tap(8);tap(8);assert telemetry()['screen']==5
 tap(8);assert telemetry()['screen']==12 and ending()['gems']==gems_expected
 tap(8);step(180)
 if not cold:
  for i in range(4):
   assert telemetry()['screen']==13,(i,telemetry())
   snap('dialogue'+str(i));tap(8)
 step(10);assert telemetry()['screen']==14,telemetry()
def guard_state():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['defeated','hp','pose','hits','wounds','flyx','flyy','flypose'],struct.unpack('<8I',C.string_at(ptr+0x480+24*4,32))))
def thrower():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['pose','active','rockx','rocky','shots','hits','skull_age'],struct.unpack('<7I',C.string_at(ptr+0x480+32*4,28))))


def lifecycle():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['lives','phase','deaths','hurtpose','gameover','heart_age','cause','fade','invuln'],struct.unpack('<9I',C.string_at(ptr+0x480+39*4,36))))
def proof(n):
 last.save(P/'qa'/('bayou-'+n+'.png'));print(n,telemetry(),bayou(),lifecycle(),guard_state(),thrower(),flush=True)
def wait_until(predicate,count=140):
 for i in range(count):
  if predicate():return
  step(1)
 raise AssertionError(('timeout',telemetry(),bayou(),lifecycle()))


def island():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['defeated','hp','pose','enemyx','hits','wounds','ogre','rock','rockx','rocky','shots','rockhits'],struct.unpack('<12I',C.string_at(ptr+0x480+48*4,48))))
def check34(name):
 proof(name);print('ISLAND',island(),flush=True)
def move(x,d):
 sign=1 if d==7 else -1
 for i in range(160):
  if sign*(x-telemetry()['x'])<=0:return
  step(1,[d])
 raise AssertionError(('move',x,telemetry(),island()))
def jump(x,d,platform):
 sign=1 if d==7 else -1
 step(2,[8,d])
 for i in range(120):
  q=telemetry()
  if i%10==0:print('JUMP',i,q['x'],q['y'],q['grounded'],bayou()['platform'],lifecycle()['phase'],flush=True)
  if q['grounded'] and bayou()['platform']==platform:return
  step(1,[d] if sign*(x-q['x'])>0 else [])
 raise AssertionError(('jump',x,telemetry(),bayou(),lifecycle()))

def raft():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 a=struct.unpack('<26I',C.string_at(ptr+0x480+60*4,104))
 return dict(g1=list(a[:6]),g2=list(a[6:12]),bat=list(a[12:18]),energy=a[18],energy_age=a[19],ogre=a[20],rock=a[21],rockx=a[22],rocky=a[23],shots=a[24],rockhits=a[25])
def check35(n):
 proof(n);print('RAFT',raft(),flush=True)

def approach36():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['dead','hp','ogrex','strikes','wounds','deathpose','raftleft','carry','highpose'],struct.unpack('<9I',C.string_at(ptr+0x480+86*4,36))))
def check36(n):
 check35(n);print('APPROACH',approach36(),flush=True)

def climb37():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 a=struct.unpack('<13I',C.string_at(ptr+0x480+95*4,52))
 signed=lambda x:x if x<0x80000000 else x-0x100000000
 return dict(climb=a[0],pose=a[1],cy=signed(a[2]),catches=a[3],tops=a[4],releases=a[5],dead=a[6],hp=a[7],hits=a[8],wounds=a[9],heart=a[10],healed=a[11],vertical=a[12])
def check37(n):
 check36(n);print('CLIMB',climb37(),flush=True)
data=(P/'qa'/'bayou-v36-raft-earned.srm').read_bytes()
step(12);size=core.retro_get_memory_size(0);assert size==len(data)
C.memmove(core.retro_get_memory_data(0),data,size);core.retro_reset();enter(True)
assert telemetry()['gem']==8 and bayou()['gems']==255 and bayou()['platform']==12 and approach36()['dead']
check37('v37-raft-start')
# Move a few pixels to the actual rung center while standing on
# the genuinely drifting raft. Jump+Up uses ordinary controller input.
for i in range(90):
 q=telemetry()
 if abs(q['x']-1700)<=5 and q['grounded']:break
 if q['x']<1695:step(1,[7])
 elif q['x']>1705:step(1,[6])
 else:step(1)
else:raise AssertionError(('raft alignment',telemetry(),approach36()))
step(2,[8,4])
for i in range(50):
 if climb37()['climb']:break
 step(1,[4])
else:raise AssertionError(('ladder catch',telemetry(),climb37(),approach36()))
check37('v37-catch')
step(10,[4]);check37('v37-climb-mid')
assert climb37()['climb'] and climb37()['cy']<0
step(4);y0=telemetry()['y'];x0=telemetry()['x'];step(18);print('PAUSE',y0,x0,telemetry(),climb37(),'TIMERS',bayou_ticks[-10:],flush=True)
assert climb37()['climb'] and telemetry()['y']==y0 and telemetry()['x']==x0
check37('v37-pause')
# Descend to bottom, then release naturally. Need actual moving raft
# underneath the ladder at the moment of descent.
while climb37()['climb']:step(3,[5])
for i in range(90):
 if telemetry()['grounded'] or lifecycle()['phase']:break
 # If needed, use normal horizontal direction to land on actual raft.
 q=telemetry();z=approach36();target=z['raftleft']+22
 step(1,[7] if q['x']<target-3 else [6] if q['x']>target+3 else [])
check37('v37-descend-raft')
assert telemetry()['grounded'] and bayou()['platform']==12 and lifecycle()['lives']==3 and telemetry()['y']-climb37()['cy']<=153
# Align under the ladder again, then climb all the way to its source
# wooden surface. The actual upper guard can damage Sia when close.
def climb_up():
 for i in range(160):
  q=telemetry();z=climb37()
  if q['grounded'] and bayou()['platform']==13:return
  if lifecycle()['phase']:
   wait_until(lambda:lifecycle()['phase']==0);continue
  if z['climb']:step(1,[4]);continue
  if q['grounded'] and bayou()['platform']==12:
   if q['x']<1695:step(1,[7])
   elif q['x']>1705:step(1,[6])
   else:step(2,[8,4])
  else:step(1,[4])
 raise AssertionError(('climb up',telemetry(),climb37(),bayou()))
climb_up();check37('v37-first-platform')
assert telemetry()['y']==51 and climb37()['tops']>=1 and bayou()['safe']==13
# Let the guard's source whip reach Sia; health must change once and
# original HUD display reflect it. Recover on upper plank or raft.
for i in range(120):
 if climb37()['wounds']:break
 step(1)
else:raise AssertionError(('upper guard did not attack',telemetry(),climb37()))
check37('v37-upper-guard-damage')
assert bayou()['health']==4 and lifecycle()['lives']==3
# Recover and defeat the upper guard with two regular sword hits.
for i in range(150):
 if climb37()['dead']:break
 if lifecycle()['phase']:wait_until(lambda:lifecycle()['phase']==0)
 if bayou()['platform']==12 and telemetry()['grounded']:climb_up()
 q=telemetry();d=6 if q['x']>1662 else 7
 if abs(q['x']-1662)>30:step(2,[d])
 else:
  step(1,[d,0]);step(26);check37('v37-upper-hit-'+str(i))
else:raise AssertionError(('upper guard fight',telemetry(),climb37()))
assert climb37()['dead'] and climb37()['hits']==2
step(22);check37('v37-upper-corpse')
# Source heart is to the left of the original guard. Source footage
# HP1→HP2 confirms +1 health, not an arbitrary full refill.
hp=bayou()['health'];assert hp<5
move(1645,6);check37('v37-heart-pickup')
assert climb37()['heart'] and climb37()['healed']==1 and bayou()['health']==hp+1
assert telemetry()['gem']==8 and bayou()['gems']==255 and bayou()['platform']==13
# Save actual upper grounded contact and cold reopen. All earlier
# corpses/energy/8 gems and two other slots unchanged.
step(4,[3]);step(12);assert telemetry()['screen']==4
after=C.string_at(core.retro_get_memory_data(0),size)
assert after[:512]==data[:512] and after[0x440:0x4c0]==data[0x440:0x4c0]
(P/'qa'/'bayou-v37-upper-earned.srm').write_bytes(after)
core.retro_reset();enter(True);check37('v37-upper-cold')
assert bayou()['platform']==13 and telemetry()['y']==51 and climb37()['cy']==-96
assert climb37()['dead'] and climb37()['heart'] and approach36()['dead'] and raft()['energy'] and telemetry()['gem']==8
# Source next suspended wooden board is reachable by actual jump
# from first upper platform, not a cutscene. World second foot -10.
step(2,[8])
for i in range(90):
 if telemetry()['grounded'] and bayou()['platform']==14:break
 step(1)
else:raise AssertionError(('second plank',telemetry(),bayou(),climb37()))
check37('v37-second-platform')
assert telemetry()['y']==(0xffffffff-9) and bayou()['platform']==14
step(4,[3]);step(12);assert telemetry()['screen']==4
after=C.string_at(core.retro_get_memory_data(0),size)
assert after[:512]==data[:512] and after[0x440:0x4c0]==data[0x440:0x4c0]
(P/'qa'/'bayou-v37-second-earned.srm').write_bytes(after)
core.retro_reset();enter(True);check37('v37-second-cold')
assert bayou()['platform']==14 and telemetry()['y']==(0xffffffff-9) and climb37()['dead'] and climb37()['heart']
# Walk from the second platform's right lip and land on the first
# lower platform. Do not lose a life to a legitimate lower landing.
move(1738,7)
for i in range(90):
 q=telemetry()
 if q['grounded'] and bayou()['platform']==13:break
 yy=q['y'] if q['y']<0x80000000 else q['y']-0x100000000
 step(1,[6] if yy>=-8 and q['x']>1702 else [])
else:raise AssertionError(('lower plank landing',telemetry(),bayou(),climb37(),lifecycle()))
check37('v37-fall-to-lower')
assert lifecycle()['lives']==3 and bayou()['platform']==13
# Descend the real ladder from its upper lip and land on moving raft.
for i in range(90):
 if abs(telemetry()['x']-1700)<=5:break
 step(1,[7] if telemetry()['x']<1695 else [6])
step(3,[5])
assert climb37()['climb']
while climb37()['climb']:step(3,[5])
for i in range(90):
 if telemetry()['grounded'] or lifecycle()['phase']:break
 q=telemetry();target=approach36()['raftleft']+22
 step(1,[7] if q['x']<target-3 else [6] if q['x']>target+3 else [])
check37('v37-return-raft')
assert telemetry()['grounded'] and bayou()['platform']==12 and lifecycle()['lives']==3 and telemetry()['y']-climb37()['cy']<=153
assert climb37()['dead'] and climb37()['heart'] and telemetry()['gem']==8
# Real water fall still consumes one life even after a vertical route.
step(24,[6]);step(1);wait_until(lambda:lifecycle()['phase']==1)
assert lifecycle()['cause']==2 and lifecycle()['lives']==2
wait_until(lambda:lifecycle()['phase']==0);check37('v37-raft-fall-retry')
assert bayou()['platform']==12 and telemetry()['gem']==8 and climb37()['dead'] and climb37()['heart']
step(4,[3]);step(12);assert telemetry()['screen']==4
after=C.string_at(core.retro_get_memory_data(0),size)
assert after[:512]==data[:512] and after[0x440:0x4c0]==data[0x440:0x4c0]
(P/'qa'/'bayou-v37-raft-retry.srm').write_bytes(after)
core.retro_reset();enter(True);check37('v37-raft-retry-cold')
assert lifecycle()['lives']==2 and telemetry()['gem']==8 and climb37()['dead'] and climb37()['heart']
assert min(vertical_seen)==-96 and max(vertical_seen)==0 and len(vertical_seen)>=80
print('VERTICAL_PHASES',len(vertical_seen),'RANGE',min(vertical_seen),max(vertical_seen),'VERTICAL_DRAW_MAX',max(vertical_draw))
print('CONTACTS',bayou_contact,'CAMERA_PHASES',len(bayou_seen),'DRAW_TICKS',max(t[0] for t in bayou_ticks),'MAX_GAP_TICKS',max(t[4] for t in bayou_ticks))
print('PASS: genuine ladder catch, pause, descend, ascent, upper damage/defeat, source +1 heart, upper board jump, cold upper saves, lower landing, real fall/retry and prior progress')
