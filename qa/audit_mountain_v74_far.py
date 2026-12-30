"""Verify the independently sampled far-bank correction, including linked native bytes."""
from pathlib import Path
import numpy as np,json,hashlib,os,subprocess
P=Path(__file__).resolve().parents[1];D=P/'level3_data';S=D/'source-v74'
m=json.loads((S/'metrics.json').read_text())
old=np.fromfile(D/'mountain69_far.bin','u1');new=np.fromfile(D/'mountain74_far.bin','u1')
assert old.size==new.size==384*2560
assert hashlib.sha256(old.tobytes()).hexdigest()==m['before_sha256']
assert hashlib.sha256(new.tobytes()).hexdigest()==m['after_sha256']
mask=np.unpackbits(np.fromfile(S/'changed-mask.bin','u1')).astype(bool)
assert np.array_equal(old!=new,mask)
assert mask.sum()==m['changed_pixels']==23363
assert m['accepted_pixels']==92215
assert m['weighted_after']<m['weighted_before']*.8
assert all(v[3]<=v[2] for v in m['heldout'])
assert len(m['heldout'])==53
nm=Path(os.environ.get('ARM_TOOLCHAIN','/usr/bin'))/'arm-none-eabi-nm'
syms={a[2]:int(a[0],16) for l in subprocess.check_output([nm,str(P/'build/rom.elf')],text=True).splitlines() if len(a:=l.split())==3}
off=syms['mountain69_far']-0x08000000
crop=(P/'level4_data/safe-bank-v93/mountain74_far-crop.bin').read_bytes();assert len(crop)==348*2560 and crop==new.tobytes()[:len(crop)]
from verify_mountain_far109_crop import verify_mountain_far109_crop
assert verify_mountain_far109_crop(P,(P/'build/rom-unpadded.gba').read_bytes(),syms,'mountain69_far')==crop
print(f"PASS: source far bank 23,363 corrected indexed pixels; 53 held-out frames, weighted RGB MAE {m['weighted_before']:.3f} -> {m['weighted_after']:.3f}; exact linked bytes and unchanged unmeasured pixels")
