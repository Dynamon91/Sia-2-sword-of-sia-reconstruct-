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
fine_camera_seen=set();owl_poses=set();mtn_contacts=0;contact_frames=0;bayou_contact=0;bayou_ticks=[];bayou_seen=set();pixformat=0;last=None;buttons=set();root=str(P/'qa').encode();captures=[];nframe=0;audio_chunks=[];cinerecord=False;capture_motion=False;motion_frames=[]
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
 if capture_motion:motion_frames.append(last.copy())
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
 global buttons,contact_frames,busy_peak,busy_frame,bayou_contact,mtn_contacts
 buttons=set(keys)
 for i in range(n):
  core.retro_run()
  q=telemetry()
  if q.get('screen')==22:
   st=mtn();fine_camera_seen.add(st['cx']&3)
   if 'v53' in globals() and q['x']>=717:
    z=v53()
    if z['owlage']:owl_poses.add(z['owlpose'])
   v=sprite();assert v['expected']==v['drawn'] and not v['failed'] and not v['overflow'] and not v['plan_late'] and not v['vblank_over'],(q,v)
   if q['grounded']:
    assert q['y']==mtn()['foot'],(q,mtn());mtn_contacts+=1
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
 tap(8)
 if telemetry()['screen']==17:
  step(8);tap(8);step(15);assert telemetry()['screen']==18;tap(8)
 step(180)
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

def rope38():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['rope','pose','catches','releases','distance','skull_dead','skull_hits','skull_age'],struct.unpack('<8I',C.string_at(ptr+0x480+110*4,32))))
def ck(n):
 shot('bayou-v38-'+n);print('ROPE',rope38(),climb37(),bayou(),lifecycle(),flush=True)

def magic39():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 a=struct.unpack('<16I',C.string_at(ptr+0x480+118*4,64))
 sign=lambda v:v if v<0x80000000 else v-0x100000000
 return dict(retired=a[0],pose=sign(a[1]),fx=sign(a[2]),fy=sign(a[3]),hits=a[4],wounds=a[5],hold=a[6],charging=a[7],age=a[8],size=a[9],shots=a[10],impacts=a[11],spent=a[12],hud=a[13],mx=sign(a[14]),my=sign(a[15]))
def ck39(n):
 shot('bayou-v39-'+n);print('MAGIC',magic39(),bayou(),lifecycle(),flush=True)

def rope2():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return struct.unpack('<3I',C.string_at(ptr+0x480+134*4,12))
def ck2(n):
 shot('bayou-v39-'+n);print('SECOND ROPE',rope2(),rope38(),magic39(),bayou(),lifecycle(),flush=True)

def late40():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 a=struct.unpack('<17I',C.string_at(ptr+0x480+137*4,68))
 return dict(zip(['zone','statue','delay','flash','uses','guard_dead','guard_hp','guard_hits','guard_wounds','lower_dead','lower_hits','lower_wounds','green_dead','green_hp','green_hits','green_wounds','green_x'],a))
def ck40(n):
 shot('bayou-v40-'+n);print('LATE',late40(),bayou(),lifecycle(),magic39(),flush=True)

def walk41():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 a=struct.unpack('<14I',C.string_at(ptr+0x480+154*4,56))
 return dict(zip(['zone','ogre_dead','ogre_hp','ogre_hits','ogre_wounds','rock_shots','rock_hits','tent_dead','tent_hits','tent_wounds','high_shots','high_hits','extra','ogre_x'],a))
def ck41(n):
 shot('bayou-v41-'+n);print('WALK',walk41(),bayou(),lifecycle(),late40(),flush=True)

def next43():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['skull','skull_hits','skull_wounds','blue','ogre','ogre_hp','ogre_hits','ogre_wounds','rock_shots','rock_hits','whip','whip_hp','whip_hits','whip_wounds','reward_age','ogre_x'],struct.unpack('<16I',C.string_at(ptr+0x480+173*4,64))))
def state43(n):
 proof('v43-'+n);print('NEXT43',next43(),flush=True)
def jump43(target,platform,button=7):
 step(2,[8,button])
 for i in range(120):
  q=telemetry()
  if i%10==0:print('JUMP43',i,q['x'],q['y'],q['grounded'],bayou()['platform'],next43(),flush=True)
  if q['grounded'] and bayou()['platform']==platform:return
  step(1,[button] if (q['x']<target if button==7 else q['x']>target) else [])
 raise AssertionError(('jump43',telemetry(),bayou(),lifecycle(),next43()))
def heart44():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return struct.unpack('<I',C.string_at(ptr+0x480+189*4,4))[0]
def state44(n):
 proof('v44-'+n);print('HEART44',heart44(),next43(),flush=True)
def finale45():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['grab','pull','catches','tops','releases','optional','upper','lower','upper_hp','lower_hp','upper_x','lower_x','upper_hits','lower_hits','upper_wounds','lower_wounds','final','final_hp','final_hits','final_wounds','rock_shots','rock_hits','clear_age'],struct.unpack('<23I',C.string_at(ptr+0x480+190*4,92))))
def state45(n):
 proof('v45-'+n);print('FINALE45',finale45(),flush=True)
def catch45(target,board):
 step(2,[8,4,7]);caught=False
 for i in range(110):
  q=telemetry();f=finale45()
  if i%5==0:print('GRAB45',i,q['x'],q['y'],q['grounded'],bayou()['platform'],f['grab'],f['pull'],flush=True)
  if f['grab'] and not caught:state45('source-ledge-hang');caught=True
  if f['pull']==8:state45('source-ledge-pull')
  if q['grounded'] and bayou()['platform']==board:assert caught;return
  step(1,[4]+([7] if q['x']<target and not f['grab'] else []))
 raise AssertionError(('catch45',telemetry(),bayou(),lifecycle(),finale45()))
def fight45(which,xkey,deadkey):
 for i in range(30):
  f=finale45();q=telemetry();dx=f[xkey]-q['x'] if xkey else 4716-q['x']
  if f[deadkey]:return
  if lifecycle()['phase']:step(25);continue
  # Face the actual enemy, stop at sword range, attack on the ground.
  if abs(dx)>34:step(4,[7] if dx>0 else [6]);step(1)
  elif abs(dx)<9:step(4,[6] if dx>=0 else [7]);step(1)
  else:
   if (q['face']==1)!=(dx>0):step(1,[7] if dx>0 else [6]);step(1)
   step(2,[0]);step(25)
  print('FIGHT45',which,i,telemetry()['x'],telemetry()['y'],bayou()['health'],lifecycle()['lives'],finale45(),flush=True)
 raise AssertionError(('fight45',which,telemetry(),bayou(),lifecycle(),finale45()))

# Genuine v0.50 earned island-8 fixture, produced by previous normal input.

data=(P/'qa/mountain-v69-earned.srm').read_bytes()
step(12);size=core.retro_get_memory_size(0);assert size==len(data)
C.memmove(core.retro_get_memory_data(0),data,size);core.retro_reset()
def boot_to_mountain_results():
 step(90);tap(3);tap(8);tap(8);assert telemetry()['screen']==5
 tap(8);assert telemetry()['screen']==12
 tap(8);wait_until(lambda:telemetry()['screen']==16,90)
 tap(8);wait_until(lambda:telemetry()['screen']==24,240)
def result():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['seconds','gems','skulls','health','energy','rating','ticks','seq','clear'],struct.unpack('<9I',C.string_at(ptr+0x480+315*4,36))))
boot_to_mountain_results();r=result();assert r['gems']==23 and r['rating']==73 and r['clear']==1
shot('marine-v79-previous-native-results')
tap(8);wait_until(lambda:telemetry()['screen']==25,120);shot('marine-v79-prior-map')
tap(7);wait_until(lambda:telemetry()['screen']==26 and telemetry()['mode']>=8,180);shot('marine-v79-selected-map')
tap(8);wait_until(lambda:telemetry()['screen']==28,240);shot('marine-v79-original-dialogue')

def marine():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['magic','platform','seq','hp','lives','archerhp','shots','arrowhits','bladehits','extra','floor','bank','bodyhits','arrowage','parent'],struct.unpack('<15I',C.string_at(ptr+0x480,60))))
def screen(label):
 shot('marine-v80-'+label);print('MARINE79',marine(),flush=True)
 if telemetry()['grounded']:assert telemetry()['y']==marine()['floor']
tap(8);wait_until(lambda:telemetry()['screen']==29,120)

screen('opening');assert marine()['hp']==5
def state80():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return dict(zip(['cx','far','guardhp','guardblade','guardbody','guardweapon','guardphase','guardpose'],struct.unpack('<8I',C.string_at(ptr+0x480+15*4,32))))
D=P/'level4_data/scroll'
p=np.fromfile(P/'level4_data/opening/palette.bin','<u2')
pal=(np.stack([p&31,(p>>5)&31,(p>>10)&31],-1)*255//31).astype('u1')
dic=np.fromfile(D/'scroll-dict.bin','V32');idx=np.fromfile(D/'scroll-indices.bin','<u2')
pages=dic[idx].view('u1').reshape(45,20,60,8,4).transpose(0,1,3,2,4).reshape(45,160,240)
phase_photos={};reverse_photos={};moves=[];contacts=0;direction=1
P82=P/'level4_data/visual-v82';p82=np.fromfile(P82/'palette.bin','<u2');rgb82=(np.stack([p82&31,p82>>5&31,p82>>10&31],-1)*255//31).astype('u1');water82=np.fromfile(P82/'water.bin','u1').reshape(4,12,328);guard82=np.fromfile(P82/'guard-extra.bin','u1').reshape(3,80,88);poseproof={};watererrs=[]

def audit80():
 global contacts
 q=telemetry();m=marine();z=state80()
 if q['screen']!=29:return
 assert 0<=z['cx']<=88 and z['cx']%2==0 and z['far']==z['cx']//2
 assert z['cx']==min(88,max(0,(q['x']-88)&~1))
 v=sprite();assert v['expected']==v['drawn'] and not v['failed'] and not v['overflow'] and not v['plan_late'] and not v['vblank_over'], (q,v)
 if q['grounded']:
  assert q['y']==m['floor'];contacts+=1
 # Renderer debug values may describe the just-drawn hidden page. Compare
 # native pixels to the expected packed page; the caller checks when visible.
 if z['cx'] and z['cx'] not in phase_photos:
  phase_photos[z['cx']]=np.asarray(last).copy()
 if direction==-1 and z['cx'] and z['cx'] not in reverse_photos:reverse_photos[z['cx']]=np.asarray(last).copy()
 moves.append((q['tick'],z['cx'],z['far'],q['x'],direction))
 im=np.asarray(last).astype('i2')
 if z['cx'] and im.shape==(160,240,3):
  # Match actual native water against any source phase and at most one
  # page flip delay. HUD remains an independent sprite, not baked scenery.
  es=[abs(im[148:160,:205]-rgb82[w[:,c:c+205]].astype('i2')).mean() for c in {z['cx'],max(0,z['cx']-2),min(88,z['cx']+2)} for w in water82]
  watererrs.append(float(min(es)))
 if z['guardhp'] and z['guardpose'] in (3,4,5):
  g=z['guardpose']-3;a=guard82[g];l=254-z['cx'];r=min(240,l+88)
  if r>l:
   m=a[:,:r-l]!=0;region=im[56:136,l:r];expected=rgb82[a[:,:r-l]].astype('i2');match=float(np.mean(np.max(abs(region-expected),axis=2)[m]<=12))
   if g not in poseproof or match>poseproof[g]:
    poseproof[g]=match;last.save(P/'qa'/f'marine-v82-guard-source-pose-{g}.png')

def run1(keys=()):
 step(1,keys);audit80()
def go(x):
 for _ in range(500):
  q=telemetry()
  if abs(q['x']-x)<=2 and q['grounded']:return
  run1([7 if q['x']<x else 6] if abs(q['x']-x)>2 else [])
 raise AssertionError((x,telemetry(),marine(),state80()))
# Let companion fly clear, then use real controller to traverse camera.
step(140)
go(176);screen('scroll-archer')
# Attack from correct world-space reach, not by screen position.
for _ in range(240):
 q=telemetry()
 if marine()['archerhp']==0:break
 if q['x']<175:run1([7])
 elif q['x']>185:run1([6])
 elif q['attack']==0:run1([0])
 else:run1()
assert marine()['archerhp']==0 and marine()['bladehits']==2
screen('archer-defeat')
# Return across source camera phases, then drive forward again.
direction=-1;go(88);screen('reverse-dock')
capture_motion=True;direction=1;go(248);screen('hut-guard-ready')
assert state80()['guardhp']==2
# Deliberate weapon contact outside the guard's narrower body box.
go(258)
for _ in range(130):
 if state80()['guardweapon']:break
 run1()
assert state80()['guardweapon']>=1 and state80()['guardbody']==0 and marine()['hp']==3,(state80(),marine(),telemetry())
screen('guard-weapon-hit')
# Retreat until invulnerability is gone. Jump above the actual weapon box
# but outside the guard body. A ground-proximity-only hit would fail this.
go(236);step(100)
go(248)
for _ in range(160):
 if 16<=state80()['guardphase']<=20:break
 run1()
assert 16<=state80()['guardphase']<=20
before=(marine()['hp'],state80()['guardweapon'],state80()['guardbody'])
step(4,[8]);assert not telemetry()['grounded']
for _ in range(80):
 if state80()['guardphase']>=32:break
 run1()
# Enter weapon horizontal range at jump apex, step just into attack phase.
for _ in range(4):run1([7])
screen('guard-air-clear')
assert telemetry()['y']<=90 and (marine()['hp'],state80()['guardweapon'],state80()['guardbody'])==before,(before,state80(),marine(),telemetry())
for _ in range(10):run1([6])
wait_until(lambda:telemetry()['grounded'],180)
go(248)
# Deliberate contact against the body away from the raised-weapon timing.
for _ in range(100):
 if state80()['guardbody']:break
 run1([7] if telemetry()['x']<285 else [])
 if marine()['hp']<2:break
assert state80()['guardbody']>=1,(state80(),marine(),telemetry())
screen('guard-body-hit')
go(248)
# Hit from outside body box. Actual attack result is independent of archer.
for _ in range(320):
 q=telemetry();m=marine();z=state80()
 if z['guardhp']==0:break
 if q['x']<252:run1([7])
 elif q['x']>262:run1([6])
 elif q['attack']==0:run1([0])
 else:run1()
assert state80()['guardhp']==0 and state80()['guardblade']==2 and marine()['extra']==3, (state80(),marine(),telemetry())
screen('guard-prone');go(310);screen('right-hut');assert marine()['platform']==3
capture_motion=False
# Continuous emulator video callback trace, downsampled every second refresh.
# No generated/interpolated frames.
frames=motion_frames[::2]
print('NATIVE_ANIMATION_CAPTURE',len(motion_frames),len(frames),flush=True)
# Source water remains independently animated at fixed extended camera.
wa=np.asarray(last)[148:160].copy()
maxwater=0
for _ in range(50):
 step(1);wb=np.asarray(last)[148:160].copy()
 maxwater=max(maxwater,np.count_nonzero(wa!=wb))
 if maxwater>30:break
print('V80_WATER',maxwater,telemetry()['tick'],state80()['cx'])
assert maxwater>30 and state80()['cx']==88
screen('right-hut-water')
# save/reopen with actual prior campaign bytes preserved and both independent defeats.
step(4,[3]);step(12);assert telemetry()['screen']==4
saved=C.string_at(core.retro_get_memory_data(0),size)
assert saved[:0xE00]==data[:0xE00] and saved[0xFE0:]==data[0xFE0:]
core.retro_reset();boot_to_mountain_results();assert result()==r
tap(8);wait_until(lambda:telemetry()['screen']==29,120)
assert marine()['archerhp']==0 and state80()['guardhp']==0 and C.string_at(core.retro_get_memory_data(0),size)==saved
screen('cold-both-defeated')
# All even near phases, all odd/even half-speed far phases and reverse steps.
assert len(phase_photos)>=40
adjf={(a[1],b[1]) for a,b in zip(moves,moves[1:]) if b[1]-a[1]==2 and a[4]==b[4]==1}
adjr={(a[1],b[1]) for a,b in zip(moves,moves[1:]) if b[1]-a[1]==-2 and a[4]==b[4]==-1}
assert len(adjf)>=36 and len(adjr)>=36,(len(adjf),len(adjr))
# Match actual visible native imagery to the current or just-previous page
# at source dock pillar and far tree, tolerating one refresh of page flipping.
# Far landmark world x102,y27; near landmark world x132,y127.
errs=[];track=[]
for cx,im in sorted(phase_photos.items()):
 for phase in [cx,max(0,cx-2),min(88,cx+2)]:
  fx=phase//2;expected=pal[pages[phase//2]]
  # Hold-out tree and board support on-screen, excluding actors and HUD.
  f0=102-fx;n0=132-phase
  err1=np.abs(im[25:49,f0-9:f0+9].astype(int)-expected[25:49,f0-9:f0+9].astype(int)).mean()
  err2=np.abs(im[125:139,n0-3:n0+5].astype(int)-expected[125:139,n0-3:n0+5].astype(int)).mean()
  score=(err1+err2)/2
  if phase==cx:best=(score,phase,err1,err2)
  elif score<best[0]:best=(score,phase,err1,err2)
 errs.append(best[0]);track.append((cx,*best[1:]))
# Native landmarks, independent of debug positioning: compare adjacent
# visible phases after each expected movement. The archive has occasional
# subpixel differences at anchor seams, so measure registration distributions.
farshift=[];nearshift=[]
for cx in sorted(phase_photos):
 if cx+2 not in phase_photos:continue
 a=phase_photos[cx].astype(int);b=phase_photos[cx+2].astype(int)
 f0=102-cx//2;n0=132-cx
 for out,xx,yy,expected in [(farshift,f0,(25,49),1),(nearshift,n0,(125,139),2)]:
  l,r=xx-4,xx+5;t,bott=yy
  values=[np.abs(a[t:bott,l:r]-b[t:bott,l-sh:r-sh]).mean() for sh in range(4)]
  out.append((int(np.argmin(values)),float(values[expected])))
# Same actual terrain landmarks forward and backward, with the archer
# dead on the reverse traversal. Camera is independent of actor state.
same=[]
for cx in sorted(set(phase_photos)&set(reverse_photos)):
 a=phase_photos[cx].astype(int);b=reverse_photos[cx].astype(int)
 f0=102-cx//2;n0=132-cx
 same.append((np.abs(a[25:49,f0-9:f0+9]-b[25:49,f0-9:f0+9]).mean(),np.abs(a[125:139,n0-3:n0+5]-b[125:139,n0-3:n0+5]).mean()))
assert len(same)>=40 and np.mean(same)<3,(len(same),same)
print('V80_VISUAL_SHIFTS',len(farshift),sum(k==1 for k,e in farshift),len(nearshift),sum(k==2 for k,e in nearshift),'reverse matches',len(same),'MAE',np.mean(same),flush=True)
assert sum(k==1 for k,e in farshift)==len(farshift) and sum(k==2 for k,e in nearshift)==len(nearshift),(farshift,nearshift)
print('V80_CAMERA',len(phase_photos),len(adjf),len(adjr),'contact',contacts,'holdout MAE',float(np.median(errs)),float(np.max(errs)))
assert np.median(errs)<4.0 and np.quantile(errs,.9)<9.0, track
print('V82_SOURCE_ANIMATION',poseproof,'water median native MAE',float(np.median(watererrs)),flush=True)
assert set(poseproof)=={0,1,2} and min(poseproof.values())>.6,poseproof
assert np.median(watererrs)<3.0,watererrs
print('PASS: native scrolling camera both directions, actual two independent guard defeats, source near/far held-out native pixels, cold save and prior campaign intact')

# Write real video callback frames only after the actual route assertions pass.
with (P/"qa/marine-v82-native-motion.rgb").open("wb") as out:
 for im in frames:out.write(im.convert("RGB").tobytes())
