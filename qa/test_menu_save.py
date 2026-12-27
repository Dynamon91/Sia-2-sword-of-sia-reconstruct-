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
 if nframe%3==0:captures.append(last.copy())
@AUD
def audio(a,b):pass
@BATCH
def batch(samples,n):
 if n:audio_chunks.append(C.string_at(samples,n*4))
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

def ui():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 a=struct.unpack('<16I',C.string_at(ptr+128,64))
 return dict(zip(['pick','slot','valid','flags','saved','error','menu_audio','return','seq0','seq1','seq2','gems0','gems1','gems2','safe_x','safe_y'],a))
def tap(k):
 step(16,[k]);step(16);return telemetry()
def go(k,screen,pick=None):
 q=tap(k)
 if screen==2 and q['screen']==11:
  shot('menu-native-loading');q=step(180)
 print('input',k,q['screen'],ui(),flush=True)
 assert q['screen']==screen,(q,ui(),screen)
 if pick is not None:assert ui()['pick']==pick,ui()
 return q
def savequit():
 go(3,8,0);go(5,8,1);go(8,4)
 assert not ui()['error']
q=step(90);assert q['screen']==0
print('SAVE RAM size',core.retro_get_memory_size(0),flush=True)
assert core.retro_get_memory_size(0)>=512
shot('menu-title')
audio_chunks.clear();step(60);x=np.frombuffer(b''.join(audio_chunks),'<i2').astype(float);print('menu audio RMS',np.sqrt(np.mean(x*x)),flush=True);assert np.sqrt(np.mean(x*x))>100
go(3,1,0);shot('menu-main-play')
go(5,1,1);shot('menu-main-options')
go(8,6,0);shot('menu-options')
go(8,6,0);assert ui()['flags']==0 and ui()['menu_audio']==0
audio_chunks.clear();step(60);x=np.frombuffer(b''.join(audio_chunks),'<i2').astype(float);print('muted audio RMS',np.sqrt(np.mean(x*x)),flush=True);assert np.sqrt(np.mean(x*x))<10
go(8,6,0);assert ui()['flags']==1
go(5,6,1);go(8,6,1);assert ui()['flags']==3
go(5,6,2);go(8,10,0);shot('menu-controls');go(0,6,2);go(0,1,1)
go(5,1,2);shot('menu-main-credits');go(8,7,0);shot('menu-credits');go(0,1,2)
go(5,1,0);go(8,4,0);shot('menu-files-empty')
go(8,2);assert ui()['valid']==1 and telemetry()['gem']==0
# Acquire first gem using normal D-pad + ladder.
while telemetry()['x']<110:step(1,[7])
step(1);step(62,[4]);assert telemetry()['gem']==1
shot('menu-slot-one-game')
go(3,8,0);shot('menu-pause')
go(5,8,1);go(8,4,0);assert ui()['gems0']==1 and ui()['valid']==1
shot('menu-files-one')
go(5,4,1);go(8,2);assert telemetry()['gem']==0 and ui()['valid']==3
step(16,[7]);step(3);x2=telemetry()['x'];savequit()
assert ui()['gems1']==0
go(5,4,2);go(8,2);assert ui()['valid']==7 and telemetry()['gem']==0
step(7,[7]);step(3);x3=telemetry()['x'];savequit();shot('menu-files-three')
# Store actual SRAM to disk, completely unload/reload emulator then load the
# saved SRAM bytes just as a frontend does. No gameplay RAM writes.
ptr=core.retro_get_memory_data(0);size=core.retro_get_memory_size(0);data=C.string_at(ptr,size)
(P/'qa'/'three-slots.srm').write_bytes(data)
assert len(data)==size and data.count(b'5AIS')>=3
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi))
core.retro_set_controller_port_device(0,1)
step(12);ptr=core.retro_get_memory_data(0);print("cold SRAM size",core.retro_get_memory_size(0),flush=True);assert ptr and core.retro_get_memory_size(0)==size
C.memmove(ptr,(P/'qa'/'three-slots.srm').read_bytes(),size);core.retro_reset()
step(90);assert telemetry()['screen']==0 and ui()['valid']==7 and ui()['flags']==3
go(3,1,0);go(8,4,0);shot('menu-cold-three')
go(8,5,0);shot('menu-continue-new-game')
go(8,2);assert telemetry()['gem']==1 and telemetry()['y']==86
print('cold slot 1',telemetry(),ui(),flush=True);shot('menu-slot-one-continued')
savequit();go(5,4,1);go(8,5,0);go(8,2);assert telemetry()['gem']==0 and abs(telemetry()['x']-x2)<=2
print('cold slot 2',telemetry(),ui(),flush=True);savequit()
go(5,4,2);go(8,5,0);go(8,2);assert telemetry()['gem']==0 and abs(telemetry()['x']-x3)<=2
print('cold slot 3',telemetry(),ui(),flush=True);savequit()
# Explicit New Game overwrite protection.
go(8,5,0);go(5,5,1);go(8,9,0);shot('menu-overwrite-confirm');before=ui()['seq2'];go(8,5,1);assert ui()['seq2']==before
go(8,9,0);go(5,9,1);go(8,2);assert telemetry()['x']==63 and telemetry()['gem']==0
assert ui()['gems0']==1 and ui()['gems1']==0 and ui()['seq2']>before
print('PASS: real three independent SRAM files, settings, cold loading, confirmation, menu audio and mute, save and quit.',flush=True)
core.retro_unload_game();core.retro_deinit()
