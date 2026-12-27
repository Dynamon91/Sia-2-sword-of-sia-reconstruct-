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
data=(P/'qa'/'fixtures'/'finalcliff-21-gems.srm').read_bytes()
boot(data);assert telemetry()['gem']==21 and cpstate()['skulls']==15 and summit()['surface']==45
fin('genuine v13 checkpoint')
# Actual source tan boars on the same broad terrace. Approach to sword
# range, stop, and strike twice without forced health or enemy changes.
for z in [0,1]:
 for j in range(8):
  f=ending()
  if f['boars'][z]==2:break
  for k in range(240):
   px=telemetry()['x'];bx=ending()['boar_x'][z];d=bx-px
   if 33<=d<=47:break
   step(1,[7] if d>47 else [6])
  else:raise AssertionError(('tan boar approach',z,ending(),telemetry()))
  if telemetry()['face']==0:step(1,[7]);step(1)
  step(3,[0]);step(19)
 fin('tan boar '+str(z));assert ending()['boars'][z]==2 and cpstate()['respawns']==0
 shot('finish-tan-boar-'+str(z))
cinerecord=True
# Leave the source purple terrace onto the tree's yellow cap.
move_to(1765,[7]);step(4)
poses=set()
for j in range(40):
 step(1);poses.add(ending()['tree_pose'])
 if j in (0,12,24):shot('finish-tree-'+str(j))
assert len(poses)>=3
move_to(1869,[7]);step(2);waitground(150)
fin('intermediate source lip');assert summit()['surface']==48
shot('finish-lip')
jump_to(1950,7,49)
fin('gem22 lower plateau');assert telemetry()['gem']==22
shot('finish-gem22')
# This continuous normal run arrives with one heart; use the unlocked
# Water ability to avoid a lethal contact instead of deliberately bypassing.
if energy()['health']<=1:
 for j in range(100):
  d=ending()['boar_x'][2]-telemetry()['x']
  if d>=88:break
  step(1,[6])
 else:raise AssertionError(('retreat to safely cast',ending(),telemetry()))
 tap(5);tap(7);tap(4);step(4,[8,0]);step(190)
 fin('dark boar Water victory');assert ending()['boars'][2]==2
else:
 for j in range(500):
  q=telemetry();f=ending()
  if q['x']>=f['boar_x'][2]-43:break
  step(1,[7])
 step(3,[7,8]);step(45,[7]);waitground(150)
 fin('dark boar bypass')
# This one-heart continuous run uses the unlocked Water ability from
# the far sign approach, outside the projectile's reconstructed reach.
if energy()['health']<=1:
 move_to(2250,[7]);step(3)
 tap(5);tap(7);tap(4);step(4,[8,0]);step(190)
 fin('final guard Water victory');assert ending()['guard']==2 and cpstate()['respawns']==0
# Exit sign and gap, then fight the last floating-island guard.
move_to(2318,[7]);step(2)
shot('finish-sign')
cinerecord=False
import subprocess
raw=P/'qa/scenery-v21/capture.pcm';raw.write_bytes(b''.join(audio_chunks))
ff=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','59.7275','-i','-','-f','s16le','-ar','32768','-ac','2','-i',str(raw),'-vf','scale=720:480:flags=neighbor','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',str(P/'Lady-Sia-2-v0.21-gameplay.mp4')],stdin=subprocess.PIPE)
for pic in captures:ff.stdin.write(pic.convert('RGB').tobytes())
ff.stdin.close();assert ff.wait()==0
print('native preview frames',len(captures),'audio samples',raw.stat().st_size//4,flush=True)
jump_to(2396,7,50,attack_at=2354)
fin('final island')
for j in range(8):
 if ending()['guard']==2:break
 if telemetry()['x']>2396:move_to(2396,[6]);step(2)
 elif telemetry()['x']<2390:move_to(2390,[7]);step(2)
 step(1,[7]);step(2);step(4,[0]);step(22)
fin('final guard defeated')
assert ending()['guard']==2
# Automatic source-style fist pose and black results.
if telemetry()['screen']==2:shot('finish-victory')
for j in range(150):
 if telemetry()['screen']==12:break
 step(1)
assert telemetry()['screen']==12
step(20)
v=ending();print('RESULT',v,flush=True)
assert v['cleared']==1 and v['gems']==22 and v['skull_pickups']==4 and v['skull_points']==20
assert v['rating']==22+20+v['health']+v['energy'] and v['defeats']>=3
shot('finish-results')
assert bridge()['overruns']==0 and sprite()['overflow']==0 and sprite()['vblank_over']==0 and sprite()['plan_late']==0
size=core.retro_get_memory_size(0);saved=C.string_at(core.retro_get_memory_data(0),size)
(P/'qa'/'level1-cleared.srm').write_bytes(saved)
assert saved[128:]==data[128:], 'other save slots/settings changed'
# Cold restart with genuine cleared SRAM, select Continue. No game loading
# or repeated clear reward; no further writes to the completed record.
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi));core.retro_set_controller_port_device(0,1)
step(12);C.memmove(core.retro_get_memory_data(0),saved,size);core.retro_reset()
step(90);step(12,[3]);step(12);step(12,[8]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==5
step(12,[8]);step(12);assert telemetry()['screen']==12
assert ending()['rating']==v['rating'] and ending()['gems']==22 and ending()['skull_pickups']==4
assert C.string_at(core.retro_get_memory_data(0),size)==saved
shot('finish-cold-results')
step(8,[0]);step(8);assert telemetry()['screen']==4
assert C.string_at(core.retro_get_memory_data(0),size)==saved
shot('finish-cleared-file')
print('PASS: actual Level 1 source ending, 22 gems, four skull pickups, computed result, cold cleared-slot reload, no duplicate reward; grounded contact checks',contact_frames,'peak OBJ bytes',busy_peak)
