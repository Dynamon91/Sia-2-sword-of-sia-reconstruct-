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
move_to(428,[6]);step(10)
# Normal controller waiting, safely beyond contact range but inside the
# guard's attack radius. Verify multiple native poses via OAM shape/size.
start=telemetry();assert cliffstate()['guard']==1
# Resolve actual ROM asset addresses from linker symbols.
import subprocess
syms={line.split()[-1]:int(line.split()[0],16) for line in subprocess.check_output([str(P.parent/'tooling/arm/usr/bin/arm-none-eabi-nm'),str(P/'build/rom.elf')],text=True).splitlines() if len(line.split())==3}
expected={syms[n]:n for n in ('guardready_obj','guardraise_obj','reachextend_obj')}
cinerecord=True;captures.clear();audio_chunks.clear()
shapes={};samples=[];lastkey=None;stable=0
for j in range(70):
 step(1);assert cliffstate()['guard']==1
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 a,b,c=struct.unpack('<3H',C.string_at(ptr+0x1000+48*8+32*8,6))
 data=C.string_at(ptr+0x1000,2948)
 n=struct.unpack_from('<I',data,2944)[0]
 assert n<=48
 residency=[struct.unpack_from('<IHH',data,8*i) for i in range(n)]
 pose=next((p for p,t,d in residency if t==(c&1023)),None)
 key=expected.get(pose)
 if key==lastkey:stable+=1
 else:stable=0;lastkey=key
 if key and stable>=2 and key not in shapes:
  shapes[key]=j;shot('v18-guard-'+key)
 samples.append((j,key))
assert set(shapes)==set(expected.values()),shapes
print('observed native guard poses',shapes,flush=True)
assert cliffstate()['hits']>=1 and telemetry()['x']==start['x']
step(1,[0]);step(20);assert cliffstate()['guard']==2
shot('v18-guard-defeated')
step(30)
raw=P/'qa'/'v18-guard-audio.pcm';raw.write_bytes(b''.join(audio_chunks))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','59.7275','-i','-','-f','s16le','-ar','32768','-ac','2','-i',str(raw),'-vf','scale=720:480:flags=neighbor','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-af','aresample=44100','-movflags','+faststart',str(P/'qa/v18-guard-gameplay.mp4')],stdin=subprocess.PIPE)
for frame in captures:ff.stdin.write(frame.tobytes())
ff.stdin.close();assert ff.wait()==0
print('native guard captured frames',len(captures),'audio samples',raw.stat().st_size//4)
print('PASS: independently visible ordinary guard readiness, raised and reach poses under normal pad input; defeat still works.',flush=True)
core.retro_unload_game();core.retro_deinit()
