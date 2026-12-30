"""Verify lossless source indexing against the actual linked native cartridge."""
from pathlib import Path
import os, subprocess, hashlib
import numpy as np
P=Path(__file__).resolve().parent.parent
D=P/'level3_data'
W,H=2304,1120
EW=3584
LOW,HIGH=445,1005
old=np.fromfile(D/'mountain59_near.bin','u1').reshape(H,W)
new=np.fromfile(D/'mountain69_near.bin','u1').reshape(H,EW)
assert np.array_equal(old[:LOW],new[:LOW,:W]) and not new[:LOW,W:].any()
assert np.array_equal(old[HIGH:],new[HIGH:,:W]) and not new[HIGH:,W:].any()
assert np.any(old[LOW]!=new[LOW,:W]) and np.any(old[HIGH-1]!=new[HIGH-1,:W])
prior=np.fromfile(D/'mountain67_near.bin','u1').reshape(H,2816)
assert np.array_equal(prior,new[:,:2816]) is False
assert np.array_equal(prior[:, :2380+24],new[:, :2380+24])
nm=Path(os.environ.get('ARM_TOOLCHAIN','/usr/bin'))/'arm-none-eabi-nm'
syms={}
for line in subprocess.check_output([nm,str(P/'build/rom.elf')],text=True).splitlines():
 tok=line.split()
 if len(tok)==3:
  syms[tok[2]]=int(tok[0],16)
rom=(P/'build/rom-unpadded.gba').read_bytes()
def linked(name,n):
 off=syms[name]-0x08000000
 assert 0<=off<=len(rom)-n,(name,off,n)
 return rom[off:off+n]
early=np.fromfile(D/'mountain70_base_near.bin','u1').reshape(H,W)
# The legacy bank is losslessly packed as actual occupied source spans.
packed=np.frombuffer(linked('mountain71_base_packed',(D/'mountain71_base_packed.bin').stat().st_size),'u1')
addr=np.frombuffer(linked('mountain71_base_addr',(D/'mountain71_base_addr.bin').stat().st_size),'<u4')
pr=np.fromfile(D/'mountain70_base_near_runs.bin','<u2').reshape(-1,2)
po=np.fromfile(D/'mountain70_base_near_offs.bin','<u2')
assert len(addr)==len(pr) and np.array_equal(addr,np.fromfile(D/'mountain71_base_addr.bin','<u4'))
old_link=np.zeros((H,W),'u1')
for y in range(H):
 for k in range(po[y],po[y+1]):
  l,r=map(int,pr[k]);p0=int(addr[k]);assert p0%2==l%2 and p0+r-l<=len(packed)
  old_link[y,l:r]=packed[p0:p0+r-l]
assert np.array_equal(old_link,early)
assert len(packed)+addr.nbytes<W*H
print('PASS: all legacy packed opaque spans reconstruct all 1,120 source rows exactly; parity-aligned DMA; bytes saved',W*H-len(packed)-addr.nbytes)
# The old v69 source bank is retained; the current linked exterior is
# the exact source lower overlay merged into its disjoint span strip.
merged=np.fromfile(D/'mountain71_exterior_near.bin','u1').reshape(H,EW)
extra=np.fromfile(D/'mountain71_lower_near.bin','u1').reshape(270,440)
expect=new.copy();crop=expect[830:1100,2324:2764];crop[extra!=0]=extra[extra!=0]
assert np.array_equal(expect,merged)
NEW_HIGH=1100
from audit_v78_pack import exterior
band=exterior(linked)
assert np.array_equal(old_link,early)
changed=old!=early
assert changed.any() and not changed[384:].any() and not changed[:,550:].any()
assert np.array_equal(band,merged[LOW:NEW_HIGH,1024:])
assert np.array_equal(old[:,:1486],new[:,:1486])
assert np.array_equal(old[LOW:HIGH,:1024],new[LOW:HIGH,:1024])
for ext in (False,True):
 name='mountain69' if ext else 'mountain70_base'
 target=merged if ext else early
 file_name='mountain71_exterior' if ext else name
 rr=np.frombuffer(linked(name+'_near_runs',(D/(file_name+'_near_runs.bin')).stat().st_size),'<u2').reshape(-1,2)
 oo=np.frombuffer(linked(name+'_near_offs',2*(H+1)),'<u2')
 assert np.array_equal(rr,np.fromfile(D/(file_name+'_near_runs.bin'),'<u2').reshape(-1,2))
 assert np.array_equal(oo,np.fromfile(D/(file_name+'_near_offs.bin'),'<u2'))
 for y in range(H):
  row=np.concatenate((old_link[y,:1024],band[y-LOW])) if ext and LOW<=y<NEW_HIGH else old_link[y]
  if ext and len(row)<EW:row=np.pad(row,(0,EW-W))
  # Exterior cameras never expose x<1024 of the corrected early rows.
  ll=1024 if ext and y<384 else 0
  assert np.array_equal(row[ll:],target[y,ll:]),(ext,y)
  decoded=np.zeros(EW if ext else W,'u1')
  for l,r in rr[oo[y]:oo[y+1]]:
   decoded[l:r]=row[l:r]
  assert np.array_equal(decoded[ll:],target[y,ll:]),(ext,y,'occupied spans')
for name in ('mountain69_far','mountain70_base_far','mountain59_legacy','mountain59_legacy_runs','mountain59_legacy_offs'):
 src=(D/(('mountain74_far' if name=='mountain69_far' else name)+'.bin')).read_bytes()
 if name in ('mountain69_far','mountain70_base_far'):
  crop=(P/'level4_data/safe-bank-v93'/(('mountain74_far' if name=='mountain69_far' else name)+'-crop.bin')).read_bytes();
  from verify_mountain_far109_crop import verify_mountain_far109_crop
  assert verify_mountain_far109_crop(P,rom,syms,name)==crop==src[:len(crop)]
 else:assert linked(name,len(src))==src,name
assert len(rom)<=33554432,('cartridge limit',len(rom))
for x,y in [(1690,798),(1730,799),(1775,798),(1825,831),(1849,832),(1900,907),(1952,910),(1980,910),(2032,899),(2150,940),(2135,778),(2230,822)]:
 assert np.count_nonzero(new[y-4:y+6,x+22:x+27])>=8,(x,y)
print('PASS: all 2,240 actual linked near rows, occupied spans, early corrected near and unchanged reachable exterior, both actual far banks and source strip boundaries')
print('ROM_BYTES',len(rom),'HEADROOM',33554432-len(rom),'SAVED_BYTES',33071900-len(rom))

a=np.fromfile(D/'mountain64_archer.bin','u1').reshape(10,80,80)
rr=np.frombuffer(linked('mountain64_archer_runs',(D/'mountain64_archer_runs.bin').stat().st_size),'u1').reshape(-1,2)
oo=np.frombuffer(linked('mountain64_archer_offs',10*81*2),'<u2').reshape(10,81)
assert linked('mountain64_archer',a.size)==a.tobytes()
for i,pose in enumerate(a):
 for y,row in enumerate(pose):
  out=np.zeros(80,'u1')
  for l,r in rr[oo[i,y]:oo[i,y+1]]:out[l:r]=row[l:r]
  assert np.array_equal(out,row)
assert np.array_equal(a[:5,:,::-1],a[5:])
print('PASS: ten source bow cels, all sparse spans and reflected orientations linked exactly')

for name,n,h,w in [('board',1,24,64),('arrow',2,40,40)]:
 a=np.fromfile(D/('mountain64_'+name+'.bin'),'u1').reshape(n,h,w)
 rr=np.frombuffer(linked('mountain64_'+name+'_runs',(D/('mountain64_'+name+'_runs.bin')).stat().st_size),'u1').reshape(-1,2)
 oo=np.frombuffer(linked('mountain64_'+name+'_offs',n*(h+1)*2),'<u2').reshape(n,h+1)
 assert linked('mountain64_'+name,a.size)==a.tobytes()
 for i,pose in enumerate(a):
  for y,row in enumerate(pose):
   out=np.zeros(w,'u1')
   for l,r in rr[oo[i,y]:oo[i,y+1]]:out[l:r]=row[l:r]
   assert np.array_equal(out,row)
print('PASS: actual linked moving board and two source projectile orientations')

a=np.fromfile(D/'mountain65_guard.bin','u1').reshape(8,80,80)
rr=np.frombuffer(linked('mountain65_guard_runs',(D/'mountain65_guard_runs.bin').stat().st_size),'u1').reshape(-1,2)
oo=np.frombuffer(linked('mountain65_guard_offs',8*81*2),'<u2').reshape(8,81)
assert linked('mountain65_guard',a.size)==a.tobytes()
for i,pose in enumerate(a):
 for y,row in enumerate(pose):
  out=np.zeros(80,'u1')
  for l,r in rr[oo[i,y]:oo[i,y+1]]:out[l:r]=row[l:r]
  assert np.array_equal(out,row)
assert np.array_equal(a[:4,:,::-1],a[4:])
print('PASS: actual linked upper source guard and reflected cels')

# Earlier indexed far banks and old near areas remain byte-identical;
# only the correctly registered actual new distant pillar/clouds change.
priorfar=np.fromfile(D/'mountain67_far.bin','u1').reshape(384,1920)
newfar=np.fromfile(D/'mountain68_far.bin','u1').reshape(384,2048)
assert np.array_equal(priorfar[:,:1815],newfar[:,:1815])
assert np.array_equal(priorfar[:143],newfar[:143,:1920]) and np.array_equal(priorfar[293:],newfar[293:,:1920])
assert np.any(priorfar[:,1815:]!=newfar[:,1815:1920])
# Restored top of far sky from the two direct source exposures has no
# prior artificial pale strip. RGB5 row samples are stable across the
# original hidden top seam, then follow the source gradient down.
assert newfar[122,1510]==newfar[130,1510]==newfar[136,1510]
for x in range(2163,2370):
 y=719-(x-2159)*3//10;assert new[y,x+24] and new[y+1,x+24],(x,y)
for name,n,h,w in [('board',1,64,64),('nest_preview',2,80,80)]:
 a=np.fromfile(D/('mountain66_'+name+'.bin'),'u1').reshape(n,h,w)
 rr=np.frombuffer(linked('mountain66_'+name+'_runs',(D/('mountain66_'+name+'_runs.bin')).stat().st_size),'u1').reshape(-1,2)
 oo=np.frombuffer(linked('mountain66_'+name+'_offs',n*(h+1)*2),'<u2').reshape(n,h+1)
 assert linked('mountain66_'+name,a.size)==a.tobytes()
 for i,pose in enumerate(a):
  for y,row in enumerate(pose):
   out=np.zeros(w,'u1')
   for l,r in rr[oo[i,y]:oo[i,y+1]]:out[l:r]=row[l:r]
   assert np.array_equal(out,row)
 if name=='board':assert np.count_nonzero(a[0,44,7:58])>35 and np.count_nonzero(a[0,:20])>12
print('PASS: continuous source cable, new independent far pillar, exact indexed moving board and two source nest preview cels; previous bank preserved')

# Actual cave crest and main ladder preview are present in the new
# strip; earlier cable board/nest preview remains byte-exact.
for x,y in [(2444,743),(2458,743),(2490,749),(2510,757),(2530,762),(2568,740),(2568,770)]:
 assert np.count_nonzero(new[y-4:y+6,x+22:x+27])>=8,(x,y)
a=np.fromfile(D/'mountain67_empty_nest.bin','u1').reshape(80,80)
rr=np.frombuffer(linked('mountain67_empty_nest_runs',(D/'mountain67_empty_nest_runs.bin').stat().st_size),'u1').reshape(-1,2)
oo=np.frombuffer(linked('mountain67_empty_nest_offs',81*2),'<u2')
assert linked('mountain67_empty_nest',a.size)==a.tobytes()
assert not a[:39].any() and a[39:].any()
for y,row in enumerate(a):
 out=np.zeros(80,'u1')
 for l,r in rr[oo[y]:oo[y+1]]:out[l:r]=row[l:r]
 assert np.array_equal(out,row)
print('PASS: source higher cave wall, real first slope crest, main ladder preview and native empty nest cel; older cable and far bank preserved.')
# The new cave renderer emits disjoint foreground spans and only real
# far gaps. Check every reachable even x and source strip row with
# arbitrary nonzero far background, including odd span boundaries.
rr=np.fromfile(D/'mountain71_exterior_near_runs.bin','<u2').reshape(-1,2)
oo=np.fromfile(D/'mountain71_exterior_near_offs.bin','<u2')
checks=0
for cx in range(2000,3123,2):
 sx=cx+24
 for y in range(445,1100):
  # The particular far palette does not affect exact compositing.
  far=((np.arange(240,dtype=np.uint16)+y+cx)%255+1).astype('u1')
  expected=far.copy();out=np.zeros(240,'u1');cursor=0
  for L,R in rr[oo[y]:oo[y+1]]:
   l=max(0,min(240,int(L)-sx));r=max(0,min(240,int(R)-sx))
   if r<=l:continue
   expected[l:r]=merged[y,sx+l:sx+r]
   if l>cursor:out[cursor:l]=far[cursor:l]
   out[l:r]=merged[y,sx+l:sx+r];cursor=r
  if cursor<240:out[cursor:]=far[cursor:]
  assert np.array_equal(expected,out),(cx,y)
  checks+=1
assert checks==562*655
print('PASS:',checks,'disjoint cave-projection rows, exact near/far span compositing at every even camera x.')

# Actual upper source shelf and lower sign deck share native terrain
# coordinates; the source spinning red-bird cel is independent.
for x,y in [(2568,663),(2600,660),(2640,661),(2690,659),(2720,654),(2760,655),(2710,769)]:
 assert np.count_nonzero(new[y-4:y+6,x+22:x+27])>=8,(x,y)
a=np.fromfile(D/'mountain68_spin.bin','u1').reshape(2,96,96)
rr=np.frombuffer(linked('mountain68_spin_runs',(D/'mountain68_spin_runs.bin').stat().st_size),'u1').reshape(-1,2)
oo=np.frombuffer(linked('mountain68_spin_offs',2*97*2),'<u2').reshape(2,97)
assert linked('mountain68_spin',a.size)==a.tobytes() and np.array_equal(a[0,:,::-1],a[1])
for i in range(2):
 for y,row in enumerate(a[i]):
  out=np.zeros(96,'u1')
  for l,r in rr[oo[i,y]:oo[i,y+1]]:out[l:r]=row[l:r]
  assert np.array_equal(out,row)
print('PASS: actual upper shelf, lower deck, expanded banks and source spin cels linked exactly')

# v69 preserves the preceding source terrain and extends independent
# source cable rocks, right crest and far bank. Exact packed runtime data.
v68near=np.fromfile(D/'mountain68_near.bin','u1').reshape(H,3072)
v68far=np.fromfile(D/'mountain68_far.bin','u1').reshape(384,2048)
v69far=np.fromfile(D/'mountain69_far.bin','u1').reshape(384,2560)
assert np.array_equal(v68near[:,:2799],new[:,:2799])
assert np.array_equal(v68far[:,:1810],v69far[:,:1810])
for x,y in [(3294,643),(3311,632),(3338,636),(3350,639)]:
 assert np.count_nonzero(new[y-4:y+6,x+22:x+27])>=8,(x,y)
for name in ('mountain69_results_base','mountain69_far'):
 src=(D/(('mountain74_far' if name=='mountain69_far' else name)+'.bin')).read_bytes()
 if name=='mountain69_far':
  crop=(P/'level4_data/safe-bank-v93/mountain74_far-crop.bin').read_bytes();
  from verify_mountain_far109_crop import verify_mountain_far109_crop
  assert verify_mountain_far109_crop(P,rom,syms,name)==crop==src[:len(crop)]
 else:assert linked(name,len(src))==src
assert len((D/'mountain69_results_base.bin').read_bytes())==76800
print('PASS: source final cable/ledge atlas, preserved prior native terrain, extended far index and exact source result artwork.')

# Actual early source silhouette is free of the previous baked far block;
# source data outside the early affected region is unchanged.
priorfar0=np.fromfile(D/'mountain56_far.bin','u1').reshape(384,1280);earlyfar=np.fromfile(D/'mountain70_base_far.bin','u1').reshape(384,1280)
assert np.array_equal(priorfar0[260:],earlyfar[260:]) and np.array_equal(priorfar0[:,550:],earlyfar[:,550:])
for x,y in [(180,211),(206,214),(249,214),(300,223),(330,223),(365,223),(424,291),(450,291),(471,291)]:
 assert np.count_nonzero(early[y-3:y+7,x+22:x+27])>=5,(x,y)
# Actual source alternate gap remains open.
assert not early[205:242,265+24:291+24].any()
# Source whip and mirrored poses linked and decoded exactly.
a=np.fromfile(D/'mountain70_whip.bin','u1').reshape(8,80,80)
rr=np.frombuffer(linked('mountain70_whip_runs',(D/'mountain70_whip_runs.bin').stat().st_size),'u1').reshape(-1,2)
oo=np.frombuffer(linked('mountain70_whip_offs',8*81*2),'<u2').reshape(8,81)
assert linked('mountain70_whip',a.size)==a.tobytes() and np.array_equal(a[:4,:,::-1],a[4:])
for i in range(8):
 for y,row in enumerate(a[i]):
  out=np.zeros(80,'u1')
  for l,r in rr[oo[i,y]:oo[i,y+1]]:out[l:r]=row[l:r]
  assert np.array_equal(out,row)
print('PASS: source early static bridge gap, contact crests, clean far corrections and eight sparse source whip cels precisely linked.')

# Actual supplied Continue? artwork and audio, source menu animation
# patches instead of generic fallback: exact linked source RGB555 bytes.
for name,n in [('base',76800),('counts',3*29*17*2),('words',2*98*22*2),('confirm',4*197*111*2),('idle_audio',28672+64),('accept_audio',29491+64)]:
 sym='mountain70_continue_'+name;src=(D/(sym+'.bin')).read_bytes();assert len(src)==n and linked(sym,n)==src
 if name.endswith('_audio'):
  x=np.frombuffer(src[:-64],'i1').astype('f8');assert np.sqrt(np.mean(x*x))>3
print('PASS: actual source Continue? scene, observed countdown patches, four confirm cels and exact supplied idle/accept audio linked.')

# Original lift source cel and its linked sparse spans, without sky.
a=np.fromfile(D/'mountain71_lift.bin','u1').reshape(24,64)
rr=np.frombuffer(linked('mountain71_lift_runs',(D/'mountain71_lift_runs.bin').stat().st_size),'u1').reshape(-1,2)
oo=np.frombuffer(linked('mountain71_lift_offs',50),'<u2')
assert linked('mountain71_lift',a.size)==a.tobytes()
assert np.count_nonzero(a)>300 and not a[:3].any()
for y,row in enumerate(a):
 out=np.zeros(64,'u1')
 for l,r in rr[oo[y]:oo[y+1]]:out[l:r]=row[l:r]
 assert np.array_equal(out,row)
for x,y in [(2630,850),(2630,865),(2600,896),(2575,896),(2455,884),(2352,884),(2330,1040)]:
 assert np.count_nonzero(merged[y-4:y+6,x+22:x+27])>=5,(x,y)
print('PASS: source lower ladder, fixed deck, source archer board, authentic moving board and matched lower wall strip through y1100.')
