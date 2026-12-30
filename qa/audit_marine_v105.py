"""Private high-camera extension, preserve every linked v104 indexed pixel."""
from pathlib import Path
import numpy as np,hashlib,json,subprocess,os
P=Path(__file__).resolve().parents[1]
A=P/'level4_data/next-v104';B=P/'level4_data/next-v105'
rom=(P/'build/rom-unpadded.gba').read_bytes()
nm=Path(os.environ['ARM_TOOLCHAIN'])/'arm-none-eabi-nm'
syms={a[2]:int(a[0],16) for l in subprocess.check_output([nm,str(P/'build/rom.elf')],text=True).splitlines() if len(a:=l.split())==3}
def linked(sym,b):
 o=syms[sym]-0x08000000;assert 0<=o<=len(rom)-len(b) and rom[o:o+len(b)]==b,(sym,o);return b
def decode(q):
 assert q[0]==0x10;n=int.from_bytes(q[1:4],'little');i=4;out=bytearray()
 while len(out)<n:
  flag=q[i];i+=1
  for k in range(8):
   if len(out)==n:break
   if flag&(1<<(7-k)):
    a,b=q[i:i+2];i+=2;d=((a&15)<<8|b)+1;assert d<=len(out);count=(a>>4)+3
    for _ in range(count):out.append(out[-d])
   else:out.append(q[i]);i+=1
 assert len(out)==n
 return bytes(out)
a=decode(linked('marine_next104_bank',(A/'bank.lz').read_bytes()))
b=decode(linked('marine_next105_bank',(B/'bank.lz').read_bytes()))
assert len(b)<123200 and b[:71040]==(B/'far-high-candidate.bin').read_bytes()
assert np.array_equal(np.frombuffer(b[:71040],'u1').reshape(240,296)[32:,:280],np.frombuffer(a[:58240],'u1').reshape(208,280))
assert b[71040:]==a[58240:]
m=json.loads((B/'metrics.json').read_text());assert len(b)==m['raw'] and hashlib.sha256(b).hexdigest()==m['raw_sha256']
for i,z in enumerate(np.fromfile(B/'high-ledge-indexed.bin','u1').reshape(4,64,32)):
 tile=z.reshape(8,8,4,8).transpose(0,2,1,3).copy().tobytes();linked('marine_high105_tiles'+str(i),tile)
print('PASS: independently linked high source far bank and all earlier source indexed pixels exactly retained; four source ledge OBJ cels exact.')
