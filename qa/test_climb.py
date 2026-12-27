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
# Load genuine v0.6 battery file via normal frontend save operation.
step(12);size=core.retro_get_memory_size(0);data=(P/'qa'/'fixtures'/'eight-gem-energy.srm').read_bytes()
assert size==len(data);C.memmove(core.retro_get_memory_data(0),data,size);core.retro_reset()
step(90);step(12,[3]);step(12);step(12,[8]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==5
step(12,[8]);step(12);assert telemetry()['screen']==11;step(180)
assert telemetry()['screen']==2 and telemetry()['gem']==8 and telemetry()['x']==1353
assert energy()['energy']==4 and energy()['tutorial']==1
shot('climb-legacy-right-ledge')
def catch_hang():
 step(1);step(1,[6,8])
 for j in range(40):
  if climbstate()['grab']==2:break
  step(1,[6])
 assert climbstate()['grab']==2,('no grab',telemetry(),climbstate())
 step(2);shot('climb-first-hang');info('hang')
 step(3,[4]);shot('climb-pull-a');step(5,[4]);shot('climb-pull-b');step(8,[4]);step(2)
 assert telemetry()['grounded'] and yy()==-335
 shot('climb-first-shelf')
catch_hang()
# Source ninth gem to the right above the hanging shelf. Jump out and
# recover, return through the actual ledge catch as shown in the footage.
step(1);step(1,[7,8])
for j in range(70):
 step(1,[7] if telemetry()['x']<1365 else [])
 if telemetry()['grounded']:break
info('ninth gem');assert telemetry()['gem']==9
waitground();assert yy()==-260
move_to(1353,[6]) if telemetry()['x']>1353 else move_to(1353,[7])
catch_hang()
# Walk UP the original diagonal bridge to the small upper island.
move_to(1170,[6]);step(2);info('diagonal summit');assert telemetry()['grounded'] and yy()<=-408
shot('climb-diagonal-summit')
# Jump left to the source purple corridor, tenth gem lies in the gap.
move_to(1155,[6]);step(1);step(1,[6,8])
for j in range(85):
 q=telemetry()
 if q['x']>1110:step(1,[6])
 elif q['gem']<10 and yy()<-462:step(1)
 elif q['x']>1075:step(1,[6])
 else:step(1)
 if q['grounded'] and q['x']<=1092:break
info('purple landing');assert telemetry()['grounded'] and telemetry()['x']<=1092 and telemetry()['gem']==10
assert energy()['page']==5
shot('climb-lever-tutorial-1');step(3,[8]);step(5);assert energy()['page']==6
shot('climb-lever-tutorial-2');step(3,[8]);step(5);assert climbstate()['lever_tutorial']==1
# Prove active thorns physically block, then return to the right lip.
move_to(978,[6]);step(10,[6]);info('thorns blocked');assert climbstate()['thorn_hits']>=1 and climbstate()['lever']==0
shot('climb-thorns-active')
move_to(1082,[7]);step(1);step(1,[6,8])
for j in range(60):
 if climbstate()['grab']==3:break
 step(1,[6])
info('lever ledge catch');assert climbstate()['grab']==3
step(2);shot('climb-lever-hang');step(14,[4]);step(2);assert telemetry()['grounded'] and yy()<-490
shot('climb-lever-upper')
# Kill source guard on lever shelf and touch lever pressing Up.
move_to(1034,[6]);step(1);step(1,[0]);step(19);info('lever guard');assert climbstate()['guard6']==2
move_to(958,[6]);step(1);shot('climb-lever-before');move_to(927,[6]);step(1)
step(2,[4]);step(4);info('lever activated');assert climbstate()['lever']==1 and climbstate()['lever_uses']==1
move_to(958,[7]);step(1);shot('climb-lever-after')
# Drop right from the higher shelf back to corridor, then crawl under
# the source overhang and travel to the next guard, without respawning items.
move_to(1083,[7]);step(2);waitground();assert yy()==-414
shot('climb-thorns-removed')
move_to(1012,[6]);step(1);move_to(899,[5,6]);info('crawl clear');assert telemetry()['mode']==6
shot('climb-crawl-clear')
step(1);move_to(816,[6]);step(1);step(1,[0]);step(20);info('lower guard');assert climbstate()['guard7']==2
shot('climb-lower-guard')
# Backtrack on the lower corridor through the now-cleared passage, retaining
# all items and defeated guards; return toward the ladder by ordinary inputs.
move_to(905,[7]);step(1);move_to(1012,[5,7]);step(2);assert climbstate()['lever']==1 and telemetry()['gem']==10
shot('climb-reverse-crawl')
move_to(899,[5,6]);step(1);move_to(813,[6]);step(2);assert climbstate()['guard7']==2 and telemetry()['gem']==10

# Save through real menu and cold reopen authentic SRAM.
step(8,[3]);step(12);assert telemetry()['screen']==8
step(12,[5]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==4
ptr=core.retro_get_memory_data(0);size=core.retro_get_memory_size(0)
(P/'qa'/'ten-gem-lever.srm').write_bytes(C.string_at(ptr,size))
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi));core.retro_set_controller_port_device(0,1)
step(12);C.memmove(core.retro_get_memory_data(0),(P/'qa'/'ten-gem-lever.srm').read_bytes(),size);core.retro_reset()
step(90);step(12,[3]);step(12);step(12,[8]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==5
step(12,[8]);step(12);assert telemetry()['screen']==11;step(180)
assert telemetry()['screen']==2 and telemetry()['gem']==10 and climbstate()['lever']==1 and climbstate()['guard6']==climbstate()['guard7']==2
shot('climb-cold-resume')
assert bridge()['overruns']==0
print('PASS: previous v0.6 save, ninth/tenth gems, source hang/pull poses, diagonal bridge, lever tutorial, blocked thorns, real lever removes thorns, reverse drop/crawl, two guards, cold SRAM persistence.',flush=True)
core.retro_unload_game();core.retro_deinit()
captures[0].save(P/'qa/climb-gameplay.gif',save_all=True,append_images=captures[1:],duration=84,loop=0)
