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
def step(n=1,keys=()):
 global buttons
 buttons=set(keys)
 for i in range(n):core.retro_run()
 return telemetry()
def shot(name):
 assert last is not None
 last.save(P/'qa'/f'{name}.png')
 print(name,telemetry(),flush=True)
q=step(90);print('boot',q,flush=True);assert q and q['screen']==0
shot('01-title')
step(2,[3]);step(3);assert telemetry()['screen']==1;shot('02-menu')
step(12,[8]);step(12);assert telemetry()['screen']==4
step(2,[8]);q=step(30);assert q['screen']==3 and q['cine_audio']==1
# The current source-supported frontend includes a file selector and a real
# 171-refresh loading screen after an early intro skip.
q=step(1,[3])
for _ in range(10):
 if q['screen']==11:break
 q=step(1)
assert q['screen']==11 and q['cine_audio']==0
loading_frames=0
raw=np.fromfile(P/'menu_data'/'loading.bin',dtype='<u2').reshape(160,240).astype(np.int32)
expected=np.stack([((raw&31)*255)//31,(((raw>>5)&31)*255)//31,(((raw>>10)&31)*255)//31],axis=2)
while q['screen']==11 and loading_frames<180:
 loading_frames+=1
 if loading_frames==60:
  error=float(np.abs(np.asarray(last,dtype=np.int16)-expected).mean())
  print('LOADING_IMAGE_RGB_MAE',error,flush=True)
  assert error<=2.0 and q['x']==63 and q['gem']==0
  shot('audit-loading')
 q=step(1)
assert 170<=loading_frames<=173,loading_frames
print('LOADING_REFRESHES',loading_frames,flush=True)
assert q['screen']==2 and q['cine_audio']==0 and q['cine_finished']==0
step(8)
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
# Normal reverse traverse: back to bridge, no forced camera/script.
step(65,[6]);q=telemetry();print('back',q,bridge(),flush=True)
assert q['x']<350 and q['gem']==2
snap('bridge-return')
print('PASS: native scrolling bridge, source camera projection, two gems, birds and reverse traversal.',bridge(),flush=True)
core.retro_unload_game();core.retro_deinit()
captures[0].save(P/'qa/bridge-gameplay.gif',save_all=True,append_images=captures[1:],duration=84,loop=0)
