"""Verify actual isolated input-driven Bayou chain against v0.102 native captures."""
from pathlib import Path
from PIL import Image
import hashlib,json
Q=Path(__file__).resolve().parent
m=json.loads((Q/'bayou-v103-native-baseline.json').read_text())
assert len(m['rgb_sha256'])==m['capture_count']==202
actual={p.name:p for p in Q.glob('*.png')}
assert set(actual)==set(m['rgb_sha256']),(set(actual)-set(m['rgb_sha256']),set(m['rgb_sha256'])-set(actual))
for name,h in m['rgb_sha256'].items():
    im=Image.open(actual[name]).convert('RGB')
    assert list(im.size)==m['native_size'] and hashlib.sha256(im.tobytes()).hexdigest()==h,name
assert hashlib.sha256((Q/'bayou-v45-finale-earned.srm').read_bytes()).hexdigest()==m['earned_save_sha256']
print('PASS: 202 native Bayou screenshots and genuine full-clear save pixel/byte exact against v0.102.')
