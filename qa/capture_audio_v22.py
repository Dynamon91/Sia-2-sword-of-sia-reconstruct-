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
 pass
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
import os,sys,json
rom=Path(os.environ.get("SIA_ROM",str(P/"lady-sia-2-pilot.gba"))).read_bytes();buf=C.create_string_buffer(rom)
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
# Fresh boot, ordinary button input only. Read-only RAM telemetry.
class SI(C.Structure):
 _fields_=[('library_name',C.c_char_p),('library_version',C.c_char_p),('valid_extensions',C.c_char_p),('need_fullpath',C.c_bool),('block_extract',C.c_bool)]
si=SI();core.retro_get_system_info(C.byref(si))
print(si.library_name.decode(),si.library_version.decode(),flush=True)
def auddebug():
 ptr=(core.retro_get_memory_data(2) or ram_ptr)
 v=struct.unpack('<20I',C.string_at(ptr+0x3c0,80))
 if v[0]!=0x41554432:return None
 return dict(active=v[1],pending=v[2],loops=v[3],wraps=v[4],wrap_with_effect=v[5],suppressed=v[6],preemptions=v[7],last_started=v[8],requested=list(v[9:13]),started=list(v[13:17]),clock=v[17],music_end=v[18],effect_end=v[19])
def legacy():
 ptr=core.retro_get_memory_data(2) or ram_ptr
 return struct.unpack('<14I',C.string_at(ptr+256,56))[-2:]
step(90);step(2,[3]);step(3);assert telemetry()['screen']==1
step(12,[8]);step(12);assert telemetry()['screen']==4
step(8,[8]);step(30);step(4,[3]);step(8);assert telemetry()['screen']==11
step(180);assert telemetry()['screen']==2
cinerecord=True;audio_chunks=[]; rows=[];sample_count=0;last_count=0
record=[]
def frame(keys=()):
 global sample_count,last_count
 step(1,keys)
 for a in audio_chunks[last_count:]:sample_count+=len(a)//4
 last_count=len(audio_chunks)
 q=telemetry();aa=auddebug();
 if len(rows)>=delay-30:record.append(last.copy())
 rows.append(dict(frame=len(rows),pcm_end=sample_count,x=q['x'],y=q['y'],ground=q['grounded'],gem=q['gem'],effects=legacy()[1],audio=aa))
 return q
mode=sys.argv[1];delay=int(sys.argv[2]);tag=sys.argv[3]
for i in range(delay):frame()
if mode=='hit':
 for i in range(120):
  if telemetry()['x']>=110:break
  frame([7])
 frame()
 for i in range(62):frame([4])
 assert telemetry()['gem']==1
 for i in range(65):frame()
else:
 for i in range(220):frame()
 assert telemetry()['gem']==0
out=P/'qa/audio-v22';(out/f'{tag}.pcm').write_bytes(b''.join(audio_chunks))
(out/f'{tag}.json').write_text(json.dumps(dict(mode=mode,delay=delay,rows=rows,core=si.library_version.decode())))
edges=[z for i,z in enumerate(rows) if i==0 or rows[i-1]['gem']!=z['gem'] or rows[i-1]['effects']!=z['effects'] or ((z['audio'] or {}).get('wraps')!=(rows[i-1]['audio'] or {}).get('wraps'))]
print(tag,'frames',len(rows),'samples',sample_count,'events',[(z['frame'],z['gem'],z['effects'],z['audio']) for z in edges],flush=True)
if tag=='preview-wrap':
 import subprocess
 data=np.fromfile(out/f'{tag}.pcm','<i2').reshape(-1,2)
 frame_start=max(0,delay-30);sample_start=rows[frame_start-1]['pcm_end'] if frame_start else 0
 pcm=out/'preview-trimmed.pcm';pcm.write_bytes(data[sample_start:].astype('<i2').tobytes())
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','59.7275','-i','-','-f','s16le','-ar','32768','-ac','2','-i',str(pcm),'-vf','scale=720:480:flags=neighbor','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',str(P/'Lady-Sia-2-v0.22-audio-gameplay.mp4')]
 ff=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for pic in record:ff.stdin.write(pic.convert('RGB').tobytes())
 ff.stdin.close();assert ff.wait()==0
 print('preview frames',len(record),'actual audio samples',len(data)-sample_start)
core.retro_unload_game();core.retro_deinit()
