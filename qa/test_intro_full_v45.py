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

# Decode the exact packed source frames independently of the cartridge decoder.
# Compare actual libretro output on every visible refresh; CPU telemetry is
# only the index/time, never substituted for pixels.
from scipy import signal
D=P/'cinematic'
off=np.fromfile(D/'offsets.bin',dtype='<u4')
dat=(D/'frames.bin').read_bytes()
pals=np.fromfile(D/'palettes.bin',dtype='<u2').reshape(-1,256)
scenes=np.fromfile(D/'scene_ids.bin',dtype=np.uint8)
assert len(scenes)==3226 and len(off)==len(scenes)+1
assert int(off[-1])==len(dat)
dst=np.zeros(9600,dtype='<u4')
cache={}
decoded=-1
def get_frame(f):
 global decoded
 while decoded<f:
  decoded+=1
  ptr=int(off[decoded]);pos=0
  while True:
   w=struct.unpack_from('<I',dat,ptr)[0];ptr+=4
   if not w:
    assert ptr==int(off[decoded+1]),(decoded,ptr,int(off[decoded+1]))
    break
   pos+=w&65535;n=(w>>16)&32767
   assert n>0 and pos+n<=len(dst)
   if w&0x80000000:
    dst[pos:pos+n]=struct.unpack_from('<I',dat,ptr)[0];ptr+=4
   else:
    dst[pos:pos+n]=np.frombuffer(dat,dtype='<u4',offset=ptr,count=n);ptr+=4*n
   pos+=n
  pix=pals[scenes[decoded]][dst.view(np.uint8)].reshape(160,240).astype(np.int32)
  cache[decoded]=np.stack([((pix&31)*255)//31,(((pix>>5)&31)*255)//31,(((pix>>10)&31)*255)//31],axis=2).astype(np.int16)
  for old in list(cache):
   if old<decoded-2:del cache[old]
 return cache[f]
step(90);assert telemetry()['screen']==0
step(2,[3]);step(3);assert telemetry()['screen']==1
step(12,[8]);step(12);assert telemetry()['screen']==4
cinerecord=True;audio_chunks.clear()
q=step(1,[8])
begun=False;visible=set();captured=[];max_error=0.;wrong=[];seen=0
for i in range(8000):
 if q['screen']==2 and q['cine_finished']:break
 if q['screen']==3 and q['cine_shown']>0:
  f=q['cine_frame'];assert 0<=f<len(scenes)
  expected=get_frame(f)
  actual=np.asarray(last,dtype=np.int16)
  candidates=[(float(np.abs(actual-expected).mean()),f)]
  if f>0:candidates.append((float(np.abs(actual-get_frame(f-1)).mean()),f-1))
  best,k=min(candidates)
  if best<=2.0:
   begun=True
   for score,j in candidates:
    if score<=2.0: visible.add(j)
   seen+=1
   max_error=max(max_error,best)
   if f in (0,600,1260,2205,3225) and f not in captured:
    shot('audit-intro-%04d'%f);captured.append(f)
  elif begun:
   wrong.append((i,f,best))
   if len(wrong)<8: print('PIXEL MISMATCH',wrong[-1],flush=True)
 q=step(1)
assert q['screen']==2 and q['cine_finished'] and q['cine_shown']==3226 and q['cine_frame']==3225
assert q['cine_late']==0 and q['cine_audio']==0
missing=sorted(set(range(3226))-visible)
print('INTRO_PIXELS',seen,'refreshes',len(visible),'source indices matched',max_error,'max RGB MAE','missing',missing[:20],'mismatch',wrong[:20],flush=True)
assert not wrong and not missing
# Audio source is the existing exact user-supplied clip. Cross-correlate the
# native callback PCM with the packed GBA audio for ten distributed times.
a=np.frombuffer(b''.join(audio_chunks),dtype='<i2').reshape(-1,2).mean(axis=1)
b=np.fromfile(D/'audio.bin',dtype=np.int8).astype(float)[:1761826]
ar=signal.resample_poly(a,1,2);stats=[]
for t in [5,20,40,60,80,90,95,98,103,105]:
 x=b[t*16384:(t+1)*16384];s=(t-1)*16384;y=ar[s:min(len(ar),(t+2)*16384)]
 corr=signal.correlate(y,x,mode='valid',method='fft')
 csum=np.r_[0,np.cumsum(y*y)]
 norm=np.sqrt(np.maximum(csum[len(x):]-csum[:-len(x)],0)*sum(x*x))+1e-8
 score=np.where(norm>1e-3,corr/norm,0);k=np.argmax(abs(score))
 lag=(s+k-t*16384)/16384;c=float(score[k]);assert c>0.85 and c<=1.00001
 stats.append((t,lag,c))
 print('AUDIO',t,'seconds',round(lag,6),'lag',round(c,4),'correlation',flush=True)
lags=[x[1] for x in stats]
assert max(lags)-min(lags)<0.001
cinerecord=False
q=step(20,[7]);assert q['screen']==2 and q['x']>63
print('PASS: all 3226 packed intro indices visible, no late frames or mismatched refreshes, native audio in sync, gameplay responds.',flush=True)
core.retro_unload_game();core.retro_deinit()
