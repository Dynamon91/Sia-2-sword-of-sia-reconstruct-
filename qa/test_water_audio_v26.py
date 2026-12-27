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
rom=Path(__import__('os').environ.get('ROM_OVERRIDE',str(P/'lady-sia-2-pilot.gba'))).read_bytes();buf=C.create_string_buffer(rom)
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
 global buttons,contact_frames
 buttons=set(keys)
 for i in range(n):
  core.retro_run()
  q=telemetry()
  if q.get('screen')==2:
   v=sprite();assert v['expected']==v['drawn'] and v['failed']==0 and v['overflow']==0,(q,v)
   
  if q.get('screen')==2 and q.get('grounded'):
   r=summit()
   if 22<=r['surface']<=29:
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
data=(P/'qa'/'fixtures'/'summit-gate-open.srm').read_bytes()
boot(data);assert telemetry()['gem']==14 and summit()['mace']==2 and summit()['drummer']==2
shot('ridge-legacy')
# Actual source pedestal and gem, jump from ledge to the cap.
move_to(1777,[7]);step(3);show10('before pedestal');shot('ridge-far-terrace')
step(3,[7,8])
for i in range(120):
 q=telemetry()
 if q['grounded'] and summit()['surface']==27:break
 step(1,[7] if q['x']<1822 else [])
show10('pedestal landing');assert summit()['surface']==27 and yy()==-715
assert telemetry()['gem']==15
step(6);assert energy()['page']==12
for i in range(5):
 shot('ridge-magic-tutorial-%d'%i);tap(8,4)
assert ridge()['tutorial']==1
# Exact source water command Down, Right, Up, A+B (libretro button ids).
tap(5,4);tap(7,4);tap(4,4);show10('water directional command')
assert ridge()['combo_step']==3
cinerecord=True;captures.clear();audio_chunks.clear();records=[]
step(8)
def observe():
 ptr=core.retro_get_memory_data(2) or ram_ptr;d=struct.unpack('<25I',C.string_at(ptr+0x3c0,100))
 records.append(dict(frame=len(records),age=ridge()['spell_age'],active=d[1],requested=d[23],started=d[24],audio_end=sum(map(len,audio_chunks))//4,player=telemetry()['x']))
for i in range(4):step(1,[0,8]);observe()
for i in range(66):step(1);observe()
cinerecord=False
import json,os
tag=os.environ.get('TAG','v26')
Q=P/'qa/water-v26';Q.mkdir(exist_ok=True)
(Q/f'{tag}-rgb.raw').write_bytes(b''.join(np.asarray(f).tobytes() for f in captures))
(Q/f'{tag}-pcm.raw').write_bytes(b''.join(audio_chunks))
(Q/f'{tag}-events.json').write_text(json.dumps(records,indent=2))
if tag=='v26':
 start=next(r for r in records if r['started']==1)
 assert start['age']==18 and start['active']==6,start
 assert max(r['started'] for r in records)==1
 for age in (21,25,29,35,47,53,59,65):
  r=next((r for r in records if r['age']==age),None)
  if r:captures[8+r['frame']].save(Q/f'native-age-{age}.png')
 print('WATER CUE',start,'capture',len(captures),'frames',sum(map(len,audio_chunks))//4,'stereo samples',flush=True)
show10('water start');assert ridge()['water_casts']==1
shot('ridge-water-swirl')
for age in [40,70,105,125,160]:
 for i in range(300):
  if ridge()['spell_age']>=age or ridge()['spell_age']==0:break
  step(1)
 shot('ridge-water-%d'%age)
show10('water effect');assert ridge()['boar1']==2 and ridge()['spell_hits']==1
while ridge()['spell_age']:step(1)
show10('after water')
# Move off pedestal right to lower source terrace. Pass corpse and live boar.
move_to(1849,[7]);step(4,[7]);waitground();show10('lower terrace')
assert summit()['surface']==26
move_to(1930,[7]);step(1);show10('boar overlap')
shot('ridge-two-boars')
# Jump across remaining boar to source ladder base; sword if needed.
for j in range(4):
 if telemetry()['x']>=2110:break
 step(4,[7,8]);step(36,[7]);waitground()
move_to(2130,[7]);step(3);
if telemetry()['x']>2135:move_to(2130,[6]);step(3)
show10('ladder base');assert summit()['surface']==26
shot('ridge-ladder-base')
assert ridge()['heart']==1
# Climb continuously; collect distinct animation poses and record new tree.
poses=set();trees=set();lastp=-1;lasttree=-1
for i in range(350):
 step(1,[4])
 sd=sprite();rr=ridge();poses.add(sd['climb_pose']);trees.add(rr['tree_pose'])
 if sd['climb_pose'] and sd['climb_pose']!=lastp:
  shot('ridge-climb-pose-%d'%sd['climb_pose']);lastp=sd['climb_pose']
 assert sd['expected']==sd['drawn'] and sd['failed']==0
 if summit()['surface']==28 and telemetry()['grounded']:break
show10('upper ladder');assert summit()['surface']==28 and yy()==-824
assert len(poses-{0})>=5,poses
shot('ridge-upper-ladder')
# Confirm three real source tree phases, and background drift with fixed player.
phases=set();bg=set()
for j in range(100):
 step(1);v=ridge();phases.add(v['tree_pose']);bg.add(v['bg_x'])
 if v['tree_pose']!=lasttree:shot('ridge-tree-%d'%v['tree_pose']);lasttree=v['tree_pose']
assert phases=={0,1,2} and len(bg)>=2
# Move left over bidirectional wooden bridge to the actual second skull.
move_to(2067,[6]);step(2);show10('second skull')
assert cpstate()['skulls']==3 and telemetry()['gem']==15
shot('ridge-skull-two')
# Source ladder remains reversible; then save on upper shelf and cold reopen.
move_to(2130,[7]);step(2);step(140,[5]);waitground()
show10('ladder descent');assert summit()['surface']==26
step(180,[4]);waitground();show10('ladder ascent again');assert summit()['surface']==28
step(8,[3]);step(12);assert telemetry()['screen']==8
step(12,[5]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==4
size=core.retro_get_memory_size(0);saved=C.string_at(core.retro_get_memory_data(0),size)
(P/'qa'/'ridge-magic-tree.srm').write_bytes(saved)
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi));core.retro_set_controller_port_device(0,1)
boot(saved);show10('cold reopen')
assert telemetry()['gem']==15 and cpstate()['skulls']==3 and ridge()['tutorial']==1 and ridge()['boar1']==2 and ridge()['heart']==1 and summit()['drummer']==2
shot('ridge-cold-reopen')
assert sprite()['overflow']==0 and sprite()['expected']==sprite()['drawn']
print('PASS: new area, 15th gem, actual water sequence, independent boars, full climbing cycle, three animated tree frames, cloud motion while stationary, second skull, reversible ladder, cold save. Ground contacts checked:',contact_frames,flush=True)
core.retro_unload_game();core.retro_deinit()
