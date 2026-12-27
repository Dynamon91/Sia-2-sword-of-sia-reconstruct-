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
records=[]
event_records=[]
last_count=0;sample_count=0
def step(n=1,keys=()):
 global buttons,last_count,sample_count
 buttons=set(keys)
 for i in range(n):
  core.retro_run()
  if telemetry().get('screen')==2:
   v=struct.unpack('<9I',C.string_at((core.retro_get_memory_data(2) or ram_ptr)+512,36))
   assert v[0]==v[1] and v[4]==0 and v[5]==0,('sprite residency regression',v)
   ptr=(core.retro_get_memory_data(2) or ram_ptr)
   ad=struct.unpack('<23I',C.string_at(ptr+0x3c0,92))
   if ad[0]==0x41554432:
    cp=struct.unpack('<10I',C.string_at(ptr+384,40));q=telemetry()
    row=dict(tick=q['tick'],x=q['x'],checkpoint=cp[0],flash=cp[7],respawns=cp[4],uses=cp[9],active=ad[1],requests=ad[20],started=ad[21],muted=ad[22],clock=ad[17],music_end=ad[18])
    if not event_records or any(row[k]!=event_records[-1][k] for k in ('checkpoint','active','requests','started','muted','respawns','uses')):
     event_records.append(row)
    if cinerecord:
     for block in audio_chunks[last_count:]:sample_count+=len(block)//4
     last_count=len(audio_chunks);row['pcm_end']=sample_count;row['frame']=len(records)
     row['p10']=float(np.percentile(np.asarray(last,dtype=np.float32)[14:155,:205].mean(-1),10))
     records.append(row)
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
# cold load actual v0.7 save, not game RAM injection
step(12);size=core.retro_get_memory_size(0);data=(P/'qa'/'fixtures'/'ten-gem-lever.srm').read_bytes()
assert size==len(data);C.memmove(core.retro_get_memory_data(0),data,size);core.retro_reset()
step(90);step(12,[3]);step(12);step(12,[8]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==5
step(12,[8]);step(12);assert telemetry()['screen']==11;step(180)
assert telemetry()['screen']==2 and telemetry()['gem']==10 and climbstate()['lever']==1
shot('checkpoint-legacy-lower')
# Approach actual next ladder, climb and execute source upward swing.
move_to(775,[6]);step(1)
step(62,[4]);show('ladder rising');assert telemetry()['mode']==4
shot('checkpoint-ladder-climb')
step(1,[0]);step(3);assert cpstate()['ladder_attack']==1
shot('checkpoint-ladder-swing');step(20)
if cpstate()['guard8']!=2:
 step(12,[4]);step(1,[0]);step(20)
assert cpstate()['guard8']==2
step(55,[4]);step(2);show('upper ladder');assert telemetry()['grounded'] and yy()==-518
shot('checkpoint-upper-ladder')
# Retrieve the second visible blue energy pickup.
step(1);step(1,[8]);step(60);show('blue refill');assert cpstate()['extra_items']&1 and energy()['energy']==5
# Jump left to wall ledge, grab if short.
move_to(706,[6]);step(1);step(1,[6,8])
for j in range(75):
 q=telemetry()
 if climbstate()['grab']==4:step(16,[4]);break
 if q['grounded'] and yy()==-584:break
 step(1,[6] if q['x']>663 else [])
show('left shelf');assert telemetry()['grounded'] and yy()==-584
shot('checkpoint-wall-shelf')
# Jump right from ledge to floating platform, source gem11 in path.
move_to(667,[7]);step(1);step(1,[7,8])
for j in range(75):
 q=telemetry()
 if q['grounded'] and yy()==-610:break
 step(1,[7] if q['x']<707 else [])
show('first floating');assert telemetry()['grounded'] and yy()==-610
assert telemetry()['gem']==11
shot('checkpoint-gem-eleven')
# Leap toward first skull island through source gem12.
move_to(716,[7]);step(1);step(1,[7,8])
for j in range(75):
 q=telemetry()
 if q['grounded'] and yy()==-640:break
 step(1,[7] if q['x']<806 else [])
show('first skull island');assert telemetry()['grounded'] and yy()==-640
assert telemetry()['gem']==12
move_to(827,[7]);step(2);assert cpstate()['skulls']==1
shot('checkpoint-skull')
# Source heart hangs above first island; ordinary upward leap.
move_to(818,[6]);step(1);step(1,[8]);step(55);assert cpstate()['extra_items']&2 and energy()['health']==5
shot('checkpoint-heart')
# Jump from first skull island toward the next guard.
move_to(855,[7]);step(1);step(1,[7,8])
for j in range(80):
 q=telemetry()
 if q['grounded'] and q['x']>=910:break
 step(1,[7] if q['x']<929 else [])
show('next island');assert telemetry()['grounded'] and telemetry()['x']>=910
step(1,[7]);step(1,[0]);step(5);shot('checkpoint-guard-flash');step(20)
assert cpstate()['guard9']==2
shot('checkpoint-island-guard')
# The gem between the island and checkpoint plateau is collected during
# descent with a short intentional pause near its source location.
move_to(965,[7]);step(1);step(1,[7,8])
for j in range(90):
 q=telemetry()
 if q['grounded'] and q['x']>=1048:break
 if q['x']<1015:step(1,[7])
 elif q['gem']<13 and yy()<-695:step(1)
 elif q['x']<1070:step(1,[7])
 else:step(1)
show('checkpoint plateau');assert telemetry()['grounded'] and telemetry()['x']>=1048
assert telemetry()['gem']==13 and cpstate()['skulls']==1
move_to(1120,[7]);step(3)
assert energy()['page']==7
shot('checkpoint-tutorial-1');step(3,[8]);step(5);assert energy()['page']==8
shot('checkpoint-tutorial-2');step(3,[8]);step(5);assert cpstate()['tutorial']==1
cinerecord=True;captures.clear();audio_chunks.clear();last_count=sample_count=0
move_to(1155,[7]);show('checkpoint triggered');assert cpstate()['checkpoint']==1
shot('checkpoint-flash');step(30)
# Step away from the restored white checkpoint statue so it is clearly
# visible, then traverse the next source diagonal walkway to gem 14.
move_to(1204,[7]);step(3);shot('checkpoint-active')
step(40);cinerecord=False
# Test event timing and actual sample, not just nonzero output.
import json,subprocess
from scipy.signal import correlate,resample_poly
out=P/'qa/foley-v23';raw=out/'checkpoint-native.pcm';raw.write_bytes(b''.join(audio_chunks))
e=next(i for i,row in enumerate(records) if row['checkpoint'])
s=next(i for i,row in enumerate(records) if row['started'])
lastactive=max(i for i,row in enumerate(records) if row['active']==5)
assert records[s]['tick']-records[e]['tick']==7,(records[e],records[s])
assert all(r['muted']==(r['active']==5) for r in records)
assert records[lastactive+1]['muted']==0
assert all(r['started']<=1 for r in records)
assert records[lastactive]['clock']>records[s]['clock']
ref=np.fromfile(P/'game_audio/checkpoint.bin',np.int8)[:-4096].astype(np.float32)
pcm=np.fromfile(raw,'<i2').reshape(-1,2).mean(1).astype(np.float32)
# Compare independently decoded source samples to native audio (mGBA rate 32768).
# Use the central cue waveform, excluding start/end interpolation.
expected=resample_poly(ref,2,1);a=expected[2000:-2000]
start=records[s-1]['pcm_end'];z=pcm[max(0,start-2000):start+len(expected)+2000]
cc=correlate(z,a,mode='valid',method='fft')
den=np.sqrt(np.convolve(z*z,np.ones(len(a),np.float32),mode='valid')*np.dot(a,a));corr=float(np.max(cc/np.maximum(den,1)))
assert corr>.7,corr
print('SOURCE CHECKPOINT',{'activation_frame':e,'audio_start_frame':s,'cue_frames':lastactive-s+1,'correlation':corr,'audio_samples':len(pcm),'recorded_frames':len(captures)},flush=True)
(out/'native-event-report.json').write_text(json.dumps(dict(activation_frame=e,audio_start_frame=s,active_frames=lastactive-s+1,source_playback_corr=corr,records=records),indent=2))
# Actual native capture with decoded emulator audio (no overlay).
ff=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r','59.7275','-i','-','-f','s16le','-ar','32768','-ac','2','-i',str(raw),'-vf','scale=720:480:flags=neighbor','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',str(P/'Lady-Sia-2-v0.23-checkpoint-gameplay.mp4')],stdin=subprocess.PIPE)
for c in captures:ff.stdin.write(c.convert('RGB').tobytes())
ff.stdin.close();assert ff.wait()==0
# Native screenshots at flash stages, no recorder overlay.
sheet=Image.new('RGB',(960,360),'#1b2431');draw=ImageDraw.Draw(sheet)
for k,i in enumerate([e,e+4,e+12,e+18,e+26,e+32,e+39,lastactive+1]):
 i=min(i,len(captures)-1);x=k%4*240;y=k//4*180;sheet.paste(captures[i],(x,y));draw.text((x+5,y+161),f'Native age {i-e} | {records[i]["flash"]} remaining',fill='white')
sheet.save(P/'Lady-Sia-2-v0.23-checkpoint-frames.png')

move_to(1320,[7]);step(2);show('next diagonal summit')
assert telemetry()['grounded'] and yy()==-686 and telemetry()['gem']==14
shot('checkpoint-next-bridge')
# Reverse down the same source bridge, preserving the checkpoint and gem.
move_to(1170,[6]);step(2);assert cpstate()['checkpoint']==1 and telemetry()['gem']==14

# Walk off a platform (ordinary non-debug death) after activation, deliberately
# stop in the real open gap between skull island and checkpoint.
move_to(1020,[6]);step(150);show('backtrack lever shelf')
assert cpstate()['checkpoint']==1 and climbstate()['lever']==1 and telemetry()['gem']==14 and cpstate()['skulls']==1
shot('checkpoint-backtrack-lever')
# The source earlier platform catches this drop. Preserve that genuine
# return route rather than arbitrarily killing the player. Drop to the
# cleared purple corridor, crawl back through it, and deliberately walk
# off its far left edge into a true open drop.
move_to(1083,[7]);step(2);waitground();assert yy()==-414
move_to(1012,[6]);step(1);move_to(899,[5,6]);step(2);assert climbstate()['lever']==1 and cpstate()['skulls']==1
shot('checkpoint-backtrack-crawl')
step(1);move_to(740,[6]);step(100);show('fall restart')
assert cpstate()['respawns']>=1 and abs(telemetry()['x']-1170)<=5 and yy()==-606
assert telemetry()['gem']==14 and cpstate()['skulls']==1 and energy()['health']==5
shot('checkpoint-respawn')
# Save Quit, cold reload. The checkpoint remains active and collectible
# counters persist. User can walk back without respawning collected items.
step(8,[3]);step(12);assert telemetry()['screen']==8
step(12,[5]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==4
ptr=core.retro_get_memory_data(0);size=core.retro_get_memory_size(0)
(P/'qa'/'fourteen-gem-checkpoint.srm').write_bytes(C.string_at(ptr,size))
core.retro_unload_game();core.retro_deinit();core.retro_init();assert core.retro_load_game(C.byref(gi));core.retro_set_controller_port_device(0,1)
step(12);C.memmove(core.retro_get_memory_data(0),(P/'qa'/'fourteen-gem-checkpoint.srm').read_bytes(),size);core.retro_reset()
step(90);step(12,[3]);step(12);step(12,[8]);step(12);step(12,[8]);step(12);assert telemetry()['screen']==5
step(12,[8]);step(12);assert telemetry()['screen']==11;step(180)
assert telemetry()['screen']==2 and telemetry()['gem']==14 and cpstate()['checkpoint']==1 and cpstate()['skulls']==1 and cpstate()['guard8']==cpstate()['guard9']==2
shot('checkpoint-cold-resume')
assert bridge()['overruns']==0
print('PASS: source ladder and upward swing, source blue/heart/skull, gems 11–14, true checkpoint tutorial and activation, ordinary fall restart and independent cold SRAM persistence.',flush=True)
assert max(r['started'] for r in event_records)==1
# After respawn and cold reopening, activation does not repeat.
assert event_records[-1]['checkpoint']==1
assert event_records[-1]['started']==0
(out/'checkpoint-route-events.json').write_text(json.dumps(event_records,indent=2))
core.retro_unload_game();core.retro_deinit()
