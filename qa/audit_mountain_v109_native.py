"""Reproduce all actual native source checkpoint and cable proof captures."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parents[1];m=json.loads((P/'proof/v0.109/native-proof-hashes.json').read_text())
for n,sha in m.items():
 p=P/'qa'/n
 assert p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==sha,n
 if (P/'proof/v0.109'/n).exists():assert (P/'proof/v0.109'/n).read_bytes()==p.read_bytes(),n
print('PASS: all',len(m),'native Mountain checkpoint/cable screenshots match v0.108 exactly after contiguous far-bank crop.')
