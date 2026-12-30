"""Exact native linked shared dictionary pages and complete reachable
Mountain far rows, without changing native renderer behavior."""
from pathlib import Path
import numpy as np,subprocess,os,hashlib
P=Path(__file__).resolve().parents[1];D=P/'level4_data/safe-bank-v93'
nm=Path(os.environ['ARM_TOOLCHAIN'])/'arm-none-eabi-nm'
syms={a[2]:int(a[0],16) for l in subprocess.check_output([nm,str(P/'build/rom.elf')],text=True).splitlines() if len(a:=l.split())==3}
rom=(P/'build/rom-unpadded.gba').read_bytes()
def linked(sym,p):
 b=p.read_bytes();off=syms[sym]-0x08000000;assert 0<=off<=len(rom)-len(b) and rom[off:off+len(b)]==b,(sym,off);return b
groups=[
 ('marine-open-hut',16,[('marine_pack16','opening','level4_data/scroll_pack/dict16.bin','level4_data/scroll_pack/idx16.bin'),('marine_hut','hut','level4_data/hut-v86/dict.bin','level4_data/hut-v86/idx.bin')]),
 ('marine-boats',16,[('marine_boat0','boat0','level4_data/boat-v87/boat-bank0-dict.bin','level4_data/boat-v87/boat-bank0-idx.bin'),('marine_boat40','boat40','level4_data/boat-v87/boat-bank40-dict.bin','level4_data/boat-v87/boat-bank40-idx.bin'),('marine_boat80','boat80','level4_data/boat-v87/boat-bank80-dict.bin','level4_data/boat-v87/boat-bank80-idx.bin')]),
 ('bayou-scroll',32,[('bayou','bayou','level2_data/scroll_dict.bin','level2_data/scroll_indices.bin'),('bayou_v36','bayou-v36','level2_data/scroll_dict_v36.bin','level2_data/scroll_indices_v36.bin')])]
for name,w,entries in groups:
 groupaddr=[]
 for prefix,n,oldpath,oldidx in entries:
  ds=prefix+'_dict' if prefix!='bayou_v36' else 'bayou_dict_v36';isym=prefix+'_idx' if prefix.startswith('marine') else 'bayou_indices_v36' if prefix=='bayou_v36' else 'bayou_indices'
  if name.startswith('marine'):
   # v99: overlap the two original 16-byte address ranges while preserving each complete decoded page.
   nd=P/'level4_data/safe-bank-v99'
   a=linked('marine_pack16_dict',nd/'marine-dict-prefix.bin')
   b=linked('marine_boat0_dict',nd/'marine-dict-common-and-boats.bin')
   assert syms['marine_boat0_dict']-syms['marine_pack16_dict']==len(a)
   assert len(a)+len(b)==(63088+64397-3294)*16
   q=np.frombuffer((a+b)[:63088*16] if name=='marine-open-hut' else b,dtype=f'V{w}')
   ni=np.frombuffer(linked(isym,nd/(n+'-idx.bin')),'<u2')
  else:
   q=np.frombuffer(linked(ds,D/(name+'-dict.bin')),dtype=f'V{w}')
   from decode_bayou_page_v103 import decode_bayou_page_bank
   ni=decode_bayou_page_bank(linked,P/'level4_data/page-delta-v103','bayou36' if prefix=='bayou_v36' else 'bayou',isym,D/(n+'-idx.bin'))
  old=np.fromfile(P/oldpath,dtype=f'V{w}');oi=np.fromfile(P/oldidx,'<u2')
  assert len(q)<=65536 and len(ni)==len(oi) and np.array_equal(q[ni],old[oi])
  groupaddr.append(syms[ds])
 assert len(set(groupaddr))==1,groupaddr
 print('PASS: shared actual linked dictionary',name,len(q),'all source decoded pages byte-exact')
for sym,name,h,w,newh,maxcy in [('mountain69_far','mountain74_far',384,2560,348,940),('mountain70_base_far','mountain70_base_far',384,1280,348,940),('mountain76_sky_far','mountain76_sky_far',300,1664,299,699)]:
 q=np.fromfile(P/'level3_data'/(name+'.bin'),'u1').reshape(h,w)
 from verify_mountain_far109_crop import verify_mountain_far109_crop
 d=np.frombuffer(linked(sym,D/(name+'-crop.bin')) if sym=='mountain76_sky_far' else verify_mountain_far109_crop(P,rom,syms,sym),'u1').reshape(newh,w)
 assert np.array_equal(q[:newh],d) and maxcy//5+160==newh
 print('PASS: every reachable far row exact',sym,newh,'of',h,'rows; omitted inaccessible tail')
