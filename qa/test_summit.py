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
def step(n=1,keys=()):
 global buttons,contact_frames
 buttons=set(keys)
 for i in range(n):
  core.retro_run()
  if telemetry().get('screen')==2:
   v=struct.unpack('<9I',C.string_at((core.retro_get_memory_data(2) or ram_ptr)+512,36))
   assert v[0]==v[1] and v[4]==0 and v[5]==0,('sprite residency regression',v)
  q=telemetry()
  if q.get('screen')==2 and q.get('grounded'):
   r=summit()
   if 22<=r['surface']<=25:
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
data=(P/'qa'/'fixtures'/'fourteen-gem-checkpoint.srm').read_bytes()
boot(data);assert telemetry()['gem']==14 and cpstate()['checkpoint']==1
shot('summit-legacy-checkpoint')
move_to(1348,[7]);step(3);check('source tiptoe dialogue');assert energy()['page']==9
shot('summit-tutorial-1');tap(8);assert energy()['page']==10;shot('summit-tutorial-2')
tap(8);assert energy()['page']==11;shot('summit-tutorial-3')
tap(8);assert summit()['tutorial']==1
# Walk rather than tiptoe, source drummer shuts gate.
move_to(1520,[7]);step(2);check('drummer disturbed');assert summit()['gate']==1 and summit()['drummer']==1
shot('summit-bridge')
step(100,[7]);check('gate blocked');assert summit()['blocks']>0 and telemetry()['x']==1578
shot('summit-closed-gate')
# Backtrack to ladder and descend, source wall and floor contact tests.
move_to(1418,[6]);step(1)
step(100,[5]);check('ladder lower landing');assert summit()['surface']==24 and yy()==-596
shot('summit-lower-ladder')
step(60,[6]);check('left wall collision');assert telemetry()['x']==1400 and summit()['wall_hits']>0
move_to(1468,[7]);step(1);step(1,[8]);step(40);waitground();check('bridge ceiling collision')
assert summit()['ceiling_hits']>0 and summit()['surface']==24
# Three separate sword strokes, facing drummer at 1508.
for i in range(3):
 step(3,[7,0]);step(38)
 check('drummer hit %d'%i)
assert summit()['drummer']==2
shot('summit-drummer-fallen')
move_to(1548,[7]);step(30,[7]);check('right wall collision');assert telemetry()['x']==1548
move_to(1538,[6]);step(1);tap(4);check('room lever');assert summit()['gate']==0
shot('summit-lever-open')
move_to(1418,[6]);step(1);step(100,[4]);check('ladder return');assert summit()['surface']==22
# Slow shoulder-button motion, actual tiptoe animation.
step(20,[7,10]);check('tiptoe');assert summit()['tiptoe']==1 and telemetry()['mode']==8
shot('summit-tiptoe')
move_to(1633,[7]);step(1);step(3,[7,0]);step(38)
check('mace defeated');assert summit()['mace']==2 and summit()['gate']==0
shot('summit-mace-fallen')
move_to(1740,[7]);step(2);check('next shelf');assert summit()['surface']==25 and telemetry()['gem']==14
shot('summit-far-shelf')
# Return via the same terrain; gate open, previous checkpoint untouched.
move_to(1418,[6]);step(2);check('return to upper ladder');assert summit()['surface']==22
move_to(1620,[7]);step(2);check('cross gate again');assert summit()['gate']==0
# Save and quit then cold reopen.
step(12,[3]);step(12);step(5,[5]);step(5);step(12,[8]);step(12)
check('save quit')
assert telemetry()['screen']==4
size=core.retro_get_memory_size(0);saved=C.string_at(core.retro_get_memory_data(0),size)
(P/'qa'/'summit-gate-open.srm').write_bytes(saved)
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi));core.retro_set_controller_port_device(0,1)
boot(saved);check('cold reopen');assert telemetry()['gem']==14 and summit()['gate']==0 and summit()['drummer']==2 and summit()['mace']==2 and cpstate()['checkpoint']==1
shot('summit-cold-reopen')
assert bridge()['overruns']==0
# Independent real v0.8 battery: quiet shoulder-button traversal leaves
# drummer and lever untouched (inferred alternative from source tutorial).
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi));core.retro_set_controller_port_device(0,1)
boot(data);move_to(1348,[7]);step(3)
for i in range(3):tap(8)
move_to(1426,[7]);step(2);move_to(1570,[7,10]);step(2,[7,10]);check('quiet crossing')
assert summit()['gate']==0 and summit()['drummer']==0 and summit()['tiptoe']==1 and summit()['surface']==25
shot('summit-quiet-crossing')
print('Frame-by-frame grounded contacts checked:',contact_frames,flush=True)
print('PASS: source tiptoe tutorial, alert and gate collision, source ladder, room walls and bridge underside collision, drummer defeated, switch open, reversible route, tiptoe pose, mace, cold save.',flush=True)
core.retro_unload_game();core.retro_deinit()
