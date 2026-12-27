#!/usr/bin/env python3
"""Verify and restore the packed build inputs and native QA fixtures."""
from pathlib import Path
from io import BytesIO
import hashlib, zipfile
base=Path(__file__).resolve().parent
parts=sorted((base/'checkpoint').glob('assets-v0.29.part-*'))
assert len(parts)==42, f'Expected 42 parts, found {len(parts)}'
packed=b''.join(p.read_bytes() for p in parts)
assert len(packed)==21776402
assert hashlib.sha256(packed).hexdigest()=='dff0e517efc520f96166e2e86da4849c62f92aa7dee528acb3ec9335039ff0b2'
fixtures=(base/'checkpoint'/'qa-fixtures-v0.29.zip').read_bytes()
assert hashlib.sha256(fixtures).hexdigest()=='90d3a7a3ef7bb39e702dd9fa2b36f2254d082c9555a5b6a86e519d87524a6cd7'
delta=(base/'checkpoint'/'v0.30-delta.zip').read_bytes()
assert hashlib.sha256(delta).hexdigest()=='1e7457e9b27cdc19014d91b8c7fa6f9a01df024cbd6290f718a78ffef07023f2'
v31parts=sorted((base/'checkpoint').glob('v0.31-delta.part-*'))
assert len(v31parts)==6
v31delta=b''.join(p.read_bytes() for p in v31parts)
assert len(v31delta)==2718971
assert hashlib.sha256(v31delta).hexdigest()=='bfca3c996d096f2fac557e76f620d6b37cf627524dd8e3bec1cad44e7138e645'
v32parts=sorted((base/'checkpoint').glob('v0.32-delta.part-*'))
assert len(v32parts)==8
v32delta=b''.join(p.read_bytes() for p in v32parts)
assert len(v32delta)==3905763
assert hashlib.sha256(v32delta).hexdigest()=='54940f9374e84e831b821baeff8de272c43d1e3930206e70dd12934276b14e2c'
v33delta=(base/'checkpoint'/'v0.33-delta.zip').read_bytes()
assert len(v33delta)==28589
assert hashlib.sha256(v33delta).hexdigest()=='cb5313536ca630b9e20652b373d4beb7abfc4b4d3991ec8b45832e1634522f64'
v34parts=sorted((base/'checkpoint').glob('v0.34-delta.part-*'))
assert len(v34parts)==12
v34delta=b''.join(p.read_bytes() for p in v34parts)
assert len(v34delta)==5782749
assert hashlib.sha256(v34delta).hexdigest()=='435533ba30112a373188ff3a088cf9156c70accaf963c6285e0288a6d8861b88'
for data in (packed,fixtures,delta,v31delta,v32delta,v33delta,v34delta):
    with zipfile.ZipFile(BytesIO(data)) as z:
        assert z.testzip() is None
        for member in z.infolist():
            dest=(base/member.filename).resolve()
            assert dest.is_relative_to(base), member.filename
        z.extractall(base)
print('Verified and restored v0.29 base, v0.30 storage, v0.31 bridge, v0.32 lily/raft, v0.33 damage/lifecycle, v0.34 grass island/third lily and QA.')
