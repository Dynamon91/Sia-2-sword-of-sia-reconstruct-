#!/usr/bin/env python3
"""Verify and restore the packed build inputs and native QA fixtures."""
if not __debug__:
    raise SystemExit("Restore requires Python assertions enabled.")
from pathlib import Path
from io import BytesIO
import hashlib, zipfile
base=Path(__file__).resolve().parent

# This script materializes historical checkpoint data. The tracked current
# CI entrypoint is authoritative, and may be running while restoration occurs.
# Never overwrite it with an archived copy (Bash reads scripts incrementally).
current_ci_script=(base/'qa/ci_validate.sh').resolve()
def extract_checkpoint(z):
    z.extractall(base, members=(m for m in z.infolist()
                               if (base/m.filename).resolve()!=current_ci_script))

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
v35parts=sorted((base/'checkpoint').glob('v0.35-delta.part-*'))
assert len(v35parts)==5
v35delta=b''.join(p.read_bytes() for p in v35parts)
assert len(v35delta)==2572938
assert hashlib.sha256(v35delta).hexdigest()=='5f7357fa496eb4fe51c5a330a32883dbc26d8cbdfebf32514794437a4c299219'
for data in (packed,fixtures,delta,v31delta,v32delta,v33delta,v34delta,v35delta):
    with zipfile.ZipFile(BytesIO(data)) as z:
        assert z.testzip() is None
        for member in z.infolist():
            dest=(base/member.filename).resolve()
            assert dest.is_relative_to(base), member.filename
        extract_checkpoint(z)
# v0.35 archive intentionally stores only the 70 new camera phases.
# The chronological earlier archives have recreated the v0.34 prefix.
camera=base/'level2_data/scroll_camera_cache.bin'
old=camera.read_bytes()
assert hashlib.sha256(old).hexdigest()=='9a4fe91be5cb1eb91b68d38c27c600eebd76f9df020648c9b623e9aa17801a8c'
append=(base/'level2_data/v35-camera-append.bin').read_bytes()
assert len(append)==2688000
assert hashlib.sha256(append).hexdigest()=='4c1883a676fec9792a1f2d4f34bebb6ec085b6c2ed74c2267b43abc2182bcedf'
new=old+append
assert hashlib.sha256(new).hexdigest()=='cbb64ae4c6c962ff9013ceda85899819fc4973fd05684d2fe1a61aeb130c6501'
camera.write_bytes(new)
print('Verified and restored v0.29–v0.35 source assets and QA; appended 70 exact camera phases.')

# v0.36 preserves v0.35's fully reconstructed 305-page bank and adds
# a separate 103-page dictionary. Extract only after the v35 raw
# append has been applied.
v36parts=sorted((base/'checkpoint').glob('v0.36-delta.part-*'))
assert len(v36parts)==6
v36delta=b''.join(p.read_bytes() for p in v36parts)
assert len(v36delta)==2893449
assert hashlib.sha256(v36delta).hexdigest()=='6f33197f7d919ba9726936f9f05a42256bc99354d4206cdce9580d178bcf9f12'
with zipfile.ZipFile(BytesIO(v36delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
camera=base/'level2_data/scroll_camera_cache.bin'
old=camera.read_bytes()
assert hashlib.sha256(old).hexdigest()=='cbb64ae4c6c962ff9013ceda85899819fc4973fd05684d2fe1a61aeb130c6501'
append=(base/'level2_data/v36-camera-append.bin').read_bytes()
assert len(append)==3955200
assert hashlib.sha256(append).hexdigest()=='b38a9edb2841650506dd966e9d8c167525ab0db1059a407c005862d43e67bfd9'
new=old+append
assert hashlib.sha256(new).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
camera.write_bytes(new)
print('Verified and restored v0.36 separate dictionary and 103 source camera phases.')

# v0.37 introduces a compact local vertical atlas and actual upper
# guard while preserving all previous horizontal camera pages.
v37parts=sorted((base/'checkpoint').glob('v0.37-delta.part-*'))
assert len(v37parts)==2
v37delta=b''.join(p.read_bytes() for p in v37parts)
assert len(v37delta)==658005
assert hashlib.sha256(v37delta).hexdigest()=='2a65fbda575168b22801ffef00e2c54c914f5fc879684aa6a7393ce7d0f7e3f1'
with zipfile.ZipFile(BytesIO(v37delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.37 local vertical source atlas and actual ladder QA.')

# v0.38 extends the source-registered vertical corridor. Older
# tiles, horizontal pages, and save migration remain byte-for-byte.
v38parts=sorted((base/'checkpoint').glob('v0.38-delta.part-*'))
assert len(v38parts)==1
v38delta=b''.join(p.read_bytes() for p in v38parts)
assert len(v38delta)==183049
assert hashlib.sha256(v38delta).hexdigest()=='38c9a7b4fcb340d2b5341906d79909026f7f6259e484d314d46598550049810b'
with zipfile.ZipFile(BytesIO(v38delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.38 source rope, branch, and native QA.')

# v0.39 adds source charge cels, independent second rope extension and
# v4 save migration fixtures. Older horizontal pages remain unchanged.
v39parts=sorted((base/'checkpoint').glob('v0.39-delta.part-*'))
assert len(v39parts)==1
v39delta=b''.join(p.read_bytes() for p in v39parts)
assert len(v39delta)==206353
assert hashlib.sha256(v39delta).hexdigest()=='a73d83ebc1de608db96a10646b15c6d2826dbd5c35307d0f4858d03216492250'
with zipfile.ZipFile(BytesIO(v39delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.39 charged magic, source second rope, and native QA.')

# v0.40 losslessly crops unreachable prior v39 atlas prefixes and
# extends the actual source scene with slope, statue and ground route.
v40parts=sorted((base/'checkpoint').glob('v0.40-delta.part-*'))
assert len(v40parts)==1
v40delta=b''.join(p.read_bytes() for p in v40parts)
assert len(v40delta)==280674
assert hashlib.sha256(v40delta).hexdigest()=='da07df965b859011dd4bb916f6272ed71a14e77432f865bf7b46872cca6097e9'
with zipfile.ZipFile(BytesIO(v40delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.40 source statue, slope, lower perch and ground.')

# v0.41 compact source low-ground atlas, boat cels and v5 journals.
v41parts=sorted((base/'checkpoint').glob('v0.41-delta.part-*'))
assert len(v41parts)==1
v41delta=b''.join(p.read_bytes() for p in v41parts)
assert len(v41delta)==189156
assert hashlib.sha256(v41delta).hexdigest()=='8d9a0c858936147ca11143b0a1425ce317247907e0c48db2553249a6661f3b49'
with zipfile.ZipFile(BytesIO(v41delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.41 source ground, boat cels and v5 journal.')

# v0.42 source raft, lily, exact source retry portrait and native QA.
v42parts=sorted((base/'checkpoint').glob('v0.42-delta.part-*'))
assert len(v42parts)==2
v42delta=b''.join(p.read_bytes() for p in v42parts)
assert len(v42delta)==598970
assert hashlib.sha256(v42delta).hexdigest()=='35ccbccfc33c053fb824de9d9f36a71aed315a1f5575613b7b9e3f3b5479256c'
with zipfile.ZipFile(BytesIO(v42delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.42 source retry, moving raft, heart and lily.')

# v0.43 source plank/hut, fourth skull and second orb, full lifecycle QA.
v43parts=sorted((base/'checkpoint').glob('v0.43-delta.part-*'))
assert len(v43parts)==2
v43delta=b''.join(p.read_bytes() for p in v43parts)
assert len(v43delta)==920727
assert hashlib.sha256(v43delta).hexdigest()=='6638662d753ad0619a256b7c05a9c5a34c06ce026f5f1eb16377dab45bc12dc1'
with zipfile.ZipFile(BytesIO(v43delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.43 source plank, hut, skull, orb and native lifecycle QA.')

# v0.44 source lily chain, final source HUD digits and native QA.
v44parts=sorted((base/'checkpoint').glob('v0.44-delta.part-*'))
assert len(v44parts)==2
v44delta=b''.join(p.read_bytes() for p in v44parts)
assert len(v44delta)==806460
assert hashlib.sha256(v44delta).hexdigest()=='142eb795fcff4d028823996d5acad2e5ca49e242f744dc4b02ad0823080c9a2f'
with zipfile.ZipFile(BytesIO(v44delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.44 source lily chain, heart, HUD and native QA.')

# v0.45 source maps, finale and native QA
v45parts=sorted((base/'checkpoint').glob('v0.45-delta.part-*'))
assert len(v45parts)==7
v45delta=b''.join(p.read_bytes() for p in v45parts)
assert len(v45delta)==3302369
assert hashlib.sha256(v45delta).hexdigest()=='6d048876e06551e9b6147054d992c1560288ed034ae39fca610cb914b63117c6'
with zipfile.ZipFile(BytesIO(v45delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
assert hashlib.sha256((base/'level2_data/scroll_camera_cache.bin').read_bytes()).hexdigest()=='134175a494bac2f30a6f3ad9cf7d9b5f644c60509e8805b4b9edfed983eebd5e'
print('Verified and restored v0.45 source maps, finale, results, QA.')

# v0.47 source Mountain Tops opening, dialogues, native stage assets and QA.
v47parts=sorted((base/'checkpoint').glob('v0.47-delta.part-*'))
assert len(v47parts)==2
v47delta=b''.join(p.read_bytes() for p in v47parts)
assert len(v47delta)==673696
assert hashlib.sha256(v47delta).hexdigest()=='f01c482ca178c1bb10266ed311a1ff834c5274862dfb978061520152939c07d3'
with zipfile.ZipFile(BytesIO(v47delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.47 Mountain Tops opening and native QA.')

# v0.48: recovered airborne cels, clean cliff, map zoom and native QA
v48parts=sorted((base/'checkpoint').glob('v0.48-delta.part-*'))
assert len(v48parts)==2
v48delta=b''.join(p.read_bytes() for p in v48parts)
assert len(v48delta)==964597
assert hashlib.sha256(v48delta).hexdigest()=='ee3792c019769ee7b05c91f31a97d80d551d2ebb9f57252eb86bcb719176d028'
with zipfile.ZipFile(BytesIO(v48delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.48 source airborne encounter, clean map zoom and native QA.')

# v0.49 source lower cliff, guard, skull HUD, native QA and proof.
v49parts=sorted((base/'checkpoint').glob('v0.49-delta.part-*'))
assert len(v49parts)==2
v49delta=b''.join(p.read_bytes() for p in v49parts)
assert len(v49delta)==681175
assert hashlib.sha256(v49delta).hexdigest()=='2b4cac785c1e2b8148e30e93186a157602892a2461956db19394a3026886bab8'
with zipfile.ZipFile(BytesIO(v49delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.49 source lower cliff, guard, skull, native renderer and QA.')

# v0.50 source third ladder, floating islands, lower cave and native QA.
v50parts=sorted((base/'checkpoint').glob('v0.50-delta.part-*'))
assert len(v50parts)==1
v50delta=b''.join(p.read_bytes() for p in v50parts)
assert len(v50delta)==80517
assert hashlib.sha256(v50delta).hexdigest()=='818a4f744a77604ef05ef457544574179bb1f05220112112e506ffe4a9618c99'
with zipfile.ZipFile(BytesIO(v50delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.50 native ladder, floating platforms, lower guard and source QA.')

# v0.51 source rock arch, fourth ladder and lower skull route.
v51parts=sorted((base/'checkpoint').glob('v0.51-delta.part-*'))
assert len(v51parts)==1
v51delta=b''.join(p.read_bytes() for p in v51parts)
assert len(v51delta)==120550
assert hashlib.sha256(v51delta).hexdigest()=='f26b2443274736c922d8a270ca64a502ffc7900ca5c372409d27d4a2f3b00d71'
with zipfile.ZipFile(BytesIO(v51delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.51 source arch, fourth gem, lower guard/skull and native QA.')

# v0.52 registered optional heart, real suspended bridge, source archer and native QA.
v52parts=sorted((base/'checkpoint').glob('v0.52-delta.part-*'))
assert len(v52parts)==1
v52delta=b''.join(p.read_bytes() for p in v52parts)
assert len(v52delta)==138400
assert hashlib.sha256(v52delta).hexdigest()=='efb90daadf00c0a4727789ad746b657bc5b372c5a27def9066acb5ef9fb43ea9'
with zipfile.ZipFile(BytesIO(v52delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.52 source heart, suspended bridge, archer, and native QA.')

# v0.53 source right slope, mace, second archer, sign and native QA.
v53parts=sorted((base/'checkpoint').glob('v0.53-delta.part-*'))
assert len(v53parts)==1
v53delta=b''.join(p.read_bytes() for p in v53parts)
assert len(v53delta)==171468
assert hashlib.sha256(v53delta).hexdigest()=='e1277feea7811766b3ea8a80a6db42140538c8357de5e0ec11b31786bbf186c3'
with zipfile.ZipFile(BytesIO(v53delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.53 source slope, mace/archer, fine scroll and native QA.')

v54parts=sorted((base/'checkpoint').glob('v0.54-delta.part-*'))
assert len(v54parts)==1
v54delta=b''.join(p.read_bytes() for p in v54parts)
assert len(v54delta)==45472
assert hashlib.sha256(v54delta).hexdigest()=='e6ebe8ce7a3d6185271c833fc4150139bf3b4254be2455be901a56f5950601b9'
with zipfile.ZipFile(BytesIO(v54delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.54 source death, diagonal arrow and continuous far atlas.')

v55parts=sorted((base/'checkpoint').glob('v0.55-delta.part-*'))
assert len(v55parts)==1
v55delta=b''.join(p.read_bytes() for p in v55parts)
assert len(v55delta)==191688
assert hashlib.sha256(v55delta).hexdigest()=='9b9880c009f7839c49b95e9cbe0873f660531ca7e05c19dd1d30e2f4eef9f10b'
with zipfile.ZipFile(BytesIO(v55delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.55 cave, source bridge/ledge, enemies, and native QA.')

v56parts=sorted((base/'checkpoint').glob('v0.56-delta.part-*'))
assert len(v56parts)==1
v56delta=b''.join(p.read_bytes() for p in v56parts)
assert len(v56delta)==220295
assert hashlib.sha256(v56delta).hexdigest()=='a85a52bf0bcef1b318f03b9de4878dd64d2751a835fa7a5709ff3a1fe7d24f7f'
with zipfile.ZipFile(BytesIO(v56delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.56 upper source cave, new ladders, enemies and native QA.')

# v0.57 source exterior bridge, eighth ladder, checkpoint and native QA.
v57parts=sorted((base/'checkpoint').glob('v0.57-delta.part-*'))
assert len(v57parts)==1
v57delta=b''.join(p.read_bytes() for p in v57parts)
assert len(v57delta)==209016
assert hashlib.sha256(v57delta).hexdigest()=='60186b45030a18488fa2cd328f136b728f7230911a854c49cfc18c2aaf598f9a'
with zipfile.ZipFile(BytesIO(v57delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.57 exterior checkpoint, bridge, bird and native QA.')

# v0.58 actual source moving suspended board and QA.
v58parts=sorted((base/'checkpoint').glob('v0.58-delta.part-*'))
assert len(v58parts)==1
v58delta=b''.join(p.read_bytes() for p in v58parts)
assert len(v58delta)==215029
assert hashlib.sha256(v58delta).hexdigest()=='2dd0d7d6e0117c2d92e307f665d6fd9284600299216c0b349b2d3be9e6b373a9'
with zipfile.ZipFile(BytesIO(v58delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.58 moving cable platform, source scenery, pickups and native QA.')

# v0.59 actual source arch, guard and lower island route.
v59parts=sorted((base/'checkpoint').glob('v0.59-delta.part-*'))
assert len(v59parts)==1
v59delta=b''.join(p.read_bytes() for p in v59parts)
assert len(v59delta)==247887
assert hashlib.sha256(v59delta).hexdigest()=='686adda8a547ef39e2f4a8a55c3c0d9346206be3c766e8a226200afe9d64e98e'
with zipfile.ZipFile(BytesIO(v59delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.59 source arch, guard and lower island route.')

# v0.60 two independent source elevators, left wall and lower guard.
v60parts=sorted((base/'checkpoint').glob('v0.60-delta.part-*'))
assert len(v60parts)==1
v60delta=b''.join(p.read_bytes() for p in v60parts)
assert len(v60delta)==325107
assert hashlib.sha256(v60delta).hexdigest()=='cd27a428e0762c1b3c0d9a5da7f41d4ab32786d8a9cb488c0a6315dfd30d3ef5'
with zipfile.ZipFile(BytesIO(v60delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.60 source elevators, lower wall and sign ledge.')

# v0.62 source lower skull deck, rock island, and native QA.
v62parts=sorted((base/'checkpoint').glob('v0.62-delta.part-*'))
assert len(v62parts)==1
v62delta=b''.join(p.read_bytes() for p in v62parts)
assert len(v62delta)==255643
assert hashlib.sha256(v62delta).hexdigest()=='20c10a6c1d392373cff8b7692d0ac148c15f3484a256ccf9b5b4ef7cc604d9f6'
with zipfile.ZipFile(BytesIO(v62delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.62 source skull deck, lower island and native QA.')

# v0.63 source lower archer bridge and native QA.
v63parts=sorted((base/'checkpoint').glob('v0.63-delta.part-*'))
assert len(v63parts)==1
v63delta=b''.join(p.read_bytes() for p in v63parts)
assert len(v63delta)==262446
assert hashlib.sha256(v63delta).hexdigest()=='c6fda7e5a11345a1e0a8d404c0b570e09634332b460e3c3143df47f0002c683b'
with zipfile.ZipFile(BytesIO(v63delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.63 source archer bridge, source cels and native QA.')

# v0.64 source moving board, independent archer and native QA.
v64parts=sorted((base/'checkpoint').glob('v0.64-delta.part-*'))
assert len(v64parts)==1
v64delta=b''.join(p.read_bytes() for p in v64parts)
assert len(v64delta)==266931
assert hashlib.sha256(v64delta).hexdigest()=='2caa098f36fec9b73d4da1909f5dd06d5e7360345c5e473dff960d37ec7900d4'
with zipfile.ZipFile(BytesIO(v64delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.64 source moving board, diagonal archer, source cels and native QA.')

# v0.65 source upper island, spike rock, lossless strip and native QA.
v65parts=sorted((base/'checkpoint').glob('v0.65-delta.part-*'))
assert len(v65parts)==1
v65delta=b''.join(p.read_bytes() for p in v65parts)
assert len(v65delta)==343309
assert hashlib.sha256(v65delta).hexdigest()=='042fc4c5fe07a4dfef4d5dd10ec2cf584a46064f3485728c297db4cb2aea5015'
with zipfile.ZipFile(BytesIO(v65delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.65 source upper anchor, source cels, strip, and native QA.')

# v0.66 source second cable, source far pillar and independent board.
v66parts=sorted((base/'checkpoint').glob('v0.66-delta.part-*'))
assert len(v66parts)==1
v66delta=b''.join(p.read_bytes() for p in v66parts)
assert len(v66delta)==373114
assert hashlib.sha256(v66delta).hexdigest()=='a063b1cb1104fd42bd6c1dd495a5d6510e3f1f1e468c00fed06e047a5c531e05'
with zipfile.ZipFile(BytesIO(v66delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.66 source second cable, far pillar, moving board and native QA.')

# v0.67 source final cave entry, source upper wall and native QA.
v67parts=sorted((base/'checkpoint').glob('v0.67-delta.part-*'))
assert len(v67parts)==1
v67delta=b''.join(p.read_bytes() for p in v67parts)
assert len(v67delta)==403514
assert hashlib.sha256(v67delta).hexdigest()=='6ff22d891d2d6959d06c7fe5db2530d1062316c43dfe6631606ba0df3e3b8ba1'
with zipfile.ZipFile(BytesIO(v67delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.67 cave entry, source wall and native QA.')

# v0.68 source upper main ladder, shelf, right launch pole and spin cel.
v68parts=sorted((base/'checkpoint').glob('v0.68-delta.part-*'))
assert len(v68parts)==1
v68delta=b''.join(p.read_bytes() for p in v68parts)
assert len(v68delta)==417883
assert hashlib.sha256(v68delta).hexdigest()=='b3747b0d041222c71a5300dde0b29849a9951e9715bce72e21d768d875b55f08'
with zipfile.ZipFile(BytesIO(v68delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.68 actual upper shelf, source spin and native QA.')

# v0.69 source ending cables, native results and verified earned fixture.
v69parts=sorted((base/'checkpoint').glob('v0.69-delta.part-*'))
assert len(v69parts)==1
v69delta=b''.join(p.read_bytes() for p in v69parts)
assert len(v69delta)==463805
assert hashlib.sha256(v69delta).hexdigest()=='290bb142ba2dfc1195aa021b61bd7fda98418c3abb29cdc1bac6943ed8cb8823'
with zipfile.ZipFile(BytesIO(v69delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.69 source final cables, results and native QA.')

# v0.70 source early alternate bridge and actual original Continue? scene.
v70parts=sorted((base/'checkpoint').glob('v0.70-delta.part-*'))
assert len(v70parts)==1
v70delta=b''.join(p.read_bytes() for p in v70parts)
assert len(v70delta)==580017
assert hashlib.sha256(v70delta).hexdigest()=='a6b3687483bf3a3e1e75b4f42a8b0b91976d1c3b7160f1cb26c97a34ec6510d2'
with zipfile.ZipFile(BytesIO(v70delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.70 source alternate branch, Continue? art/audio, and native QA.')

# v0.71 lossless source terrain and actual lower cave route.
v71parts=sorted((base/'checkpoint').glob('v0.71-delta.part-*'))
assert len(v71parts)==1
v71delta=b''.join(p.read_bytes() for p in v71parts)
assert len(v71delta)==658385
assert hashlib.sha256(v71delta).hexdigest()=='dd56b48a696cd940b8132823942a4c75697dff21641a813b52a62e4ebad6dfe9'
with zipfile.ZipFile(BytesIO(v71delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.71 source lower cave, lossless base packing and native QA.')

# v0.72 source lower nest pursuit, source PCM passage and native QA.
v72parts=sorted((base/'checkpoint').glob('v0.72-delta.part-*'))
assert len(v72parts)==1
v72delta=b''.join(p.read_bytes() for p in v72parts)
assert len(v72delta)==140261
assert hashlib.sha256(v72delta).hexdigest()=='84c359eba212c0301dce9949f3ddff82637ba91340cd0a634470f9a36ec1e201'
with zipfile.ZipFile(BytesIO(v72delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.72 source lower nest pursuit and native sound.')

# v0.73 source-measured lower fog and verified native palette/scroll QA.
v73parts=sorted((base/'checkpoint').glob('v0.73-delta.part-*'))
assert len(v73parts)==1
v73delta=b''.join(p.read_bytes() for p in v73parts)
assert len(v73delta)==103203
assert hashlib.sha256(v73delta).hexdigest()=='a0a279d8b36e592f9a41d345d946ec71a85c04ea24ea58c538322d995e721200'
with zipfile.ZipFile(BytesIO(v73delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.73 source-measured foreground fog.')

# v0.74 source-observed cloud and distant rock correction.
v74parts=sorted((base/'checkpoint').glob('v0.74-delta.part-*'))
assert len(v74parts)==1
v74delta=b''.join(p.read_bytes() for p in v74parts)
assert len(v74delta)==55220
assert hashlib.sha256(v74delta).hexdigest()=='07af30c4ba913ad1106ba110223772c85170b0e85255044c09b34b21cac1309a'
with zipfile.ZipFile(BytesIO(v74delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.74 source-measured far bank.')

# v0.75: quiet continuous source PCM and repeated source sword cue.
v75parts=sorted((base/'checkpoint').glob('v0.75-delta.part-*'))
assert len(v75parts)==1
v75delta=b''.join(p.read_bytes() for p in v75parts)
assert len(v75delta)==72656
assert hashlib.sha256(v75delta).hexdigest()=='738cff3844a2cf2164efef4e1cef2b674f94fd569413c3bcbc3e2022cdaaae7c'
with zipfile.ZipFile(BytesIO(v75delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.75 source quiet PCM and sword cue.')

# v0.76: source-measured independently scrolling Mountain Tops sky.
v76parts=sorted((base/'checkpoint').glob('v0.76-delta.part-*'))
assert len(v76parts)==1
v76delta=b''.join(p.read_bytes() for p in v76parts)
assert len(v76delta)==78975
assert hashlib.sha256(v76delta).hexdigest()=='f12307e12c7afe29e38ccf9f351ea1a60c81f7640ab945f79e1cc4c1b8254f59'
with zipfile.ZipFile(BytesIO(v76delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.76 independent source sky.')

# v0.77: fitted source-supported inherited cast controls and native save-chain audit.
v77parts=sorted((base/'checkpoint').glob('v0.77-delta.part-*'))
assert len(v77parts)==1
v77delta=b''.join(p.read_bytes() for p in v77parts)
assert len(v77delta)==48518
assert hashlib.sha256(v77delta).hexdigest()=='ceae6da8631f48e6b176f99fe454d0e600ca590d8273e26d5e4198c1654b0b7b'
with zipfile.ZipFile(BytesIO(v77delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.77 inherited source magic and native handoff audit.')

# v0.78: native lossless packing for Marine Village cartridge headroom.
v78parts=sorted((base/'checkpoint').glob('v0.78-delta.part-*'))
assert len(v78parts)==4
v78delta=b''.join(p.read_bytes() for p in v78parts)
assert len(v78delta)==826569
assert hashlib.sha256(v78delta).hexdigest()=='bfeaa2123bd95e6503359a8734b7ebfbe5fef56be86ba50e8492fa3202cc0da9'
with zipfile.ZipFile(BytesIO(v78delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.78 lossless Marine Village cartridge preparation.')

# v0.79: native Marine Village source entry and first playable fixed-camera dock.
v79parts=sorted((base/'checkpoint').glob('v0.79-delta.part-*'))
assert len(v79parts)==3
v79delta=b''.join(p.read_bytes() for p in v79parts)
assert len(v79delta)==531828
assert hashlib.sha256(v79delta).hexdigest()=='14a000f64aa2ce12f67972bab6b8541d76ebc7150c230d25e2ce6b639fc40cac'
with zipfile.ZipFile(BytesIO(v79delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.79 source-supported Marine initial playable dock.')


# v0.80: independently scrolling native Marine dock and second guard.
v80parts=sorted((base/'checkpoint').glob('v0.80-delta.part-*'))
assert len(v80parts)==3
v80delta=b''.join(p.read_bytes() for p in v80parts)
assert len(v80delta)==576090
assert hashlib.sha256(v80delta).hexdigest()=='52f83a116aaea13e167d24c8902f59f0dc53d59fa37f8b72ac8a267b17236222'
with zipfile.ZipFile(BytesIO(v80delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        dest=(base/member.filename).resolve()
        assert dest.is_relative_to(base), member.filename
    extract_checkpoint(z)
print('Verified and restored v0.80 scrolling Marine dock and independent guard.')

# v0.81: visual-only cleanup across previous stages, title, intro and Marine.
# Preserve the old lossless check against the actual restored v0.80 baseline
# before applying the intentional visual-only intro fix.
import sys, subprocess
if "--audit-baseline" in sys.argv:
    subprocess.run([sys.executable,str(base/"qa/audit_lossless_v46.py")],check=True)
v81parts=sorted((base/'checkpoint').glob('v0.81-delta.part-*'))
assert len(v81parts)==10
v81delta=b''.join(p.read_bytes() for p in v81parts)
assert len(v81delta)==2193226 and hashlib.sha256(v81delta).hexdigest()=='85359fac4b90fc0b76ed5588a3a602c240b767635795483dfe952cf38e009995'
with zipfile.ZipFile(BytesIO(v81delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
import json
v81intro=json.loads((base/'visual_qa/intro-stream.json').read_text())
old=(base/'cinematic/frames.bin').read_bytes()
patch=(base/'visual_qa/intro-stream.patch').read_bytes()
assert hashlib.sha256(old).hexdigest()==v81intro['old_sha256']
assert hashlib.sha256(patch).hexdigest()==v81intro['patch_sha256']
new=old[:v81intro['start']]+patch+old[v81intro['old_end']:]
assert hashlib.sha256(new).hexdigest()==v81intro['new_sha256']
(base/'cinematic/frames.bin').write_bytes(new)
print('Verified and restored v0.81 cross-level visual cleanup, bounded intro stream patch, unchanged audio.')

# v0.82: full-speed dock-shadow registration and independent source guard cels.
v82parts=sorted((base/'checkpoint').glob('v0.82-delta.part-*'))
assert len(v82parts)==1
v82delta=b''.join(p.read_bytes() for p in v82parts)
assert len(v82delta)==31135 and hashlib.sha256(v82delta).hexdigest()=='2d2da52daa7ab08aae45bd9f0d1fa36f18bb9794aca9ca5fb6d689bf0c455a30'
with zipfile.ZipFile(BytesIO(v82delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.82 source water shadow registration and additional guard animations.')

# v0.83: bounded final Bayou forest repair and observed independent mist.
v83parts=sorted((base/'checkpoint').glob('v0.83-delta.part-*'))
assert len(v83parts)==1
v83delta=b''.join(p.read_bytes() for p in v83parts)
assert len(v83delta)==115653 and hashlib.sha256(v83delta).hexdigest()=='1201f2891a028bf47e30705ea391bcefba37c2ddbd824fbbc6694c06764fc03e'
with zipfile.ZipFile(BytesIO(v83delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.83 observed Bayou forest pixels and independent motion.')

# v0.84: bounded Mountain Tops pillar repair and source distant flock.
v84parts=sorted((base/'checkpoint').glob('v0.84-delta.part-*'))
assert len(v84parts)==1
v84delta=b''.join(p.read_bytes() for p in v84parts)
assert len(v84delta)==93097 and hashlib.sha256(v84delta).hexdigest()=='1224e9172c92c88ead73d83725170998592eb4184ce7f2803eeaebaf716b2bf8'
with zipfile.ZipFile(BytesIO(v84delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.84 bounded source Mountain Tops pillar and distant flock.')

# v0.85: exact native viewport packing and bounded Marine sky refinement.
v85parts=sorted((base/'checkpoint').glob('v0.85-delta.part-*'))
assert len(v85parts)==3
v85delta=b''.join(p.read_bytes() for p in v85parts)
assert len(v85delta)==466687 and hashlib.sha256(v85delta).hexdigest()=='dd6dfdb38f1cfcd30d40d365725a3c6a53535e898c8bcd74d8431cbf64f0f0ad'
with zipfile.ZipFile(BytesIO(v85delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.85 native viewport packing and bounded source sky refinement.')

# v0.86: lossless Level 1 UI runs and Marine dock extension.
v86parts=sorted((base/'checkpoint').glob('v0.86-delta.part-*'))
assert len(v86parts)==7
v86delta=b''.join(p.read_bytes() for p in v86parts)
assert len(v86delta)==1335657 and hashlib.sha256(v86delta).hexdigest()=='7d0c4d7be09b9b850033592ca3eb269c1f309897bc1923446c0ebf1acae71acd'
with zipfile.ZipFile(BytesIO(v86delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.86 lossless UI and source Marine dock extension.')

# v0.87: first native rowboat, green gem and bounded original intro compression.
v87parts=sorted((base/'checkpoint').glob('v0.87-delta.part-*'))
assert len(v87parts)==4
v87delta=b''.join(p.read_bytes() for p in v87parts)
assert len(v87delta)==709893 and hashlib.sha256(v87delta).hexdigest()=='f3f697b56a34d8ef2508139575bc86e46a79dd2c6df06ceff25b85a810733af3'
with zipfile.ZipFile(BytesIO(v87delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
import runpy
runpy.run_path(str(base/'cinematic/packed_v87/prepare.py'))
print('Verified and restored v0.87 source first boat/gem and exact bounded intro record packing.')

# v0.88: source-calibrated full boat berth, opposite dock, signed layered camera.
v88parts=sorted((base/'checkpoint').glob('v0.88-delta.part-*'))
assert len(v88parts)==1
v88delta=b''.join(p.read_bytes() for p in v88parts)
assert len(v88delta)==94969 and hashlib.sha256(v88delta).hexdigest()=='c8aebd772b2a20ca28d597c5f240da88ad819dcf908ac7ec3e1bb05f8278aca5'
with zipfile.ZipFile(BytesIO(v88delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.88 source opposite dock, signed crop layers, ladder, guards and second gem.')

# v0.89: actual source rope-cut tray, source next lower dock, true reversal.
v89parts=sorted((base/'checkpoint').glob('v0.89-delta.part-*'))
assert len(v89parts)==1
v89delta=b''.join(p.read_bytes() for p in v89parts)
assert len(v89delta)==118702 and hashlib.sha256(v89delta).hexdigest()=='30e890a8dc5067b5ba148e5b3c7adf972742be1b78046ec4fb5ab3b1b05f4326'
with zipfile.ZipFile(BytesIO(v89delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.89 source rope-cut tray, reversal, gems, heart and next dock.')

# v0.90: upper Marine ladder, crate, fifth gem, archer and lossless packed source layers.
v90parts=sorted((base/'checkpoint').glob('v0.90-delta.part-*'))
assert len(v90parts)==2
v90delta=b''.join(p.read_bytes() for p in v90parts)
assert len(v90delta)==435908 and hashlib.sha256(v90delta).hexdigest()=='95f61bca1cbefc8a1622d3eda6b36c92dbf0225b1efe3d45fec34c3188073748'
with zipfile.ZipFile(BytesIO(v90delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.90 upper source ladder and archer with exact sparse atlas/menu packing.')

# v0.91: source first switch tower, native ledge and conduit interaction.
v91parts=sorted((base/'checkpoint').glob('v0.91-delta.part-*'))
assert len(v91parts)==1
v91delta=b''.join(p.read_bytes() for p in v91parts)
assert len(v91delta)==181987 and hashlib.sha256(v91delta).hexdigest()=='ea6f380ec13fc89da882a0043a6d3d95eec004571d4c3d56b804065a7c20f35d'
with zipfile.ZipFile(BytesIO(v91delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.91 first Marine switch tower and native source ledge/pipe interaction.')

# v0.92 source second ladder, guard, conduit and sixth gem.
v92parts=sorted((base/'checkpoint').glob('v0.92-delta.part-*'))
assert len(v92parts)==2
v92delta=b''.join(p.read_bytes() for p in v92parts)
assert len(v92delta)==243351 and hashlib.sha256(v92delta).hexdigest()=='79ad1033e7409b0393053265e3140e161658586b56534ef427c0a424a72b06dc'
with zipfile.ZipFile(BytesIO(v92delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.92 second tower source ladder, guard, pipe and sixth gem.')


# Verified v0.93 third ledge and exact shared source bank checkpoint.
v93parts=['v0.93-delta.part-0000']
v93delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v93parts)
assert len(v93delta)==92969 and hashlib.sha256(v93delta).hexdigest()=='f263b1620996ef07c242cfe9490c77664a5246da6d8d7bf4fd1d119b4aa7baaa'
with zipfile.ZipFile(BytesIO(v93delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
import subprocess,sys,json
v93dir=base/'level4_data/safe-bank-v93'
subprocess.check_call([sys.executable,str(v93dir/'pack_safe_shared_banks.py')])
for name,h in json.loads((v93dir/'checksums.json').read_text()).items():
    assert hashlib.sha256((v93dir/name).read_bytes()).hexdigest()==h,name
print('Verified and restored v0.93 third ledge, source switch, seventh gem and exact shared source banks.')

# v0.94 actual source water-puzzle cutaway checkpoint.
v94parts=['v0.94-delta.part-0000']
v94delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v94parts)
assert len(v94delta)==139438 and hashlib.sha256(v94delta).hexdigest()=='f0be9ed7f09d74effac5ebb6ca9b961d3e93e5b968ff03233bd88f85f7b3b19b'
with zipfile.ZipFile(BytesIO(v94delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.94 water puzzle, source creature consequence and exact sparse source banks.')

# v0.95 fourth source ladder, upper gem and skull checkpoint.
v95parts=['v0.95-delta.part-0000']
v95delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v95parts)
assert len(v95delta)==84236 and hashlib.sha256(v95delta).hexdigest()=='88f236eb8afa0539e7affde2fe2d58ad64c312d397674a316412ed094c3d8039'
with zipfile.ZipFile(BytesIO(v95delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.95 fourth source ladder, upper gem and skull actor/HUD.')

# v0.96 actual source bridge and lower hut route.
v96parts=['v0.96-delta.part-0000', 'v0.96-delta.part-0001']
v96delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v96parts)
assert len(v96delta)==261688 and hashlib.sha256(v96delta).hexdigest()=='3ae21f36b533c11e59f92e8fd25036527e78f12eb8ed254dd68fbb739080b2a8'
with zipfile.ZipFile(BytesIO(v96delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.96 revealed source bridge, lower hut guard, heart, reverse route and native QA.')

# v0.97 native hanging ladder and exact Marine row banks.
v97parts=['v0.97-delta.part-0000', 'v0.97-delta.part-0001']
v97delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v97parts)
assert len(v97delta)==200852 and hashlib.sha256(v97delta).hexdigest()=='fc8f95ef38a70efc38d92eef315bcf283cea953d038cfc8aca88fffc4c072423'
with zipfile.ZipFile(BytesIO(v97delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.97 source hanging ladder, lossless native near compositing and Marine row banks.')

# v0.98 source upper-left board, real pickups, skull, lever and visual masks.
v98parts=['v0.98-delta.part-0000', 'v0.98-delta.part-0001']
v98delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v98parts)
assert len(v98delta)==214258 and hashlib.sha256(v98delta).hexdigest()=='165f403efa2c82874df75731ed0a44f148695624b9145d0fd12deedbd3c6c400'
with zipfile.ZipFile(BytesIO(v98delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.98 upper board, genuine source pickups/skull/switch and explicit visual source repair.')

# v0.99 native right dock, source energy and exact source high-camera repair.
v99parts=['v0.99-delta.part-0000', 'v0.99-delta.part-0001', 'v0.99-delta.part-0002', 'v0.99-delta.part-0003', 'v0.99-delta.part-0004', 'v0.99-delta.part-0005', 'v0.99-delta.part-0006', 'v0.99-delta.part-0007', 'v0.99-delta.part-0008']
v99delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v99parts)
assert len(v99delta)==1313543 and hashlib.sha256(v99delta).hexdigest()=='a4eaee05f49dcd0ffd2c7003148f221930cef724eac24ef33a9c30c030260769'
with zipfile.ZipFile(BytesIO(v99delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.99 native right dock, source blue energy, shared dictionaries and high sky correction.')

# v0.100 cargo, source creature consequence and actual lower dock.
v100parts=['v0.100-delta.part-0000', 'v0.100-delta.part-0001', 'v0.100-delta.part-0002']
v100delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v100parts)
assert len(v100delta)==309938 and hashlib.sha256(v100delta).hexdigest()=='32207f6ab792ef8a91c283130668f7ce37beabbeacf6795145d410b88b968b4a'
with zipfile.ZipFile(BytesIO(v100delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.100 cargo, native camera and creature sequence, lower dock and saved third skull.')

# v0.101 lossless exact Marine opening phase packing.
v101parts=['v0.101-delta.part-0000']
v101delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v101parts)
assert len(v101delta)==64522 and hashlib.sha256(v101delta).hexdigest()=='37f5380ece7d5b9be2b5cc6a359c7cf8b8bcd77f7ba17f8eb991151376c6e8e4'
with zipfile.ZipFile(BytesIO(v101delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.101 exact Marine opening page packing and native phase cadence regression.')

# v0.102 source lower dock, tenth gem and ambient birds.
v102parts=['v0.102-delta.part-0000']
v102delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v102parts)
assert len(v102delta)==121806 and hashlib.sha256(v102delta).hexdigest()=='4d9da5af8dfb0738175bc1a9cae0bfc6d67bd92a7229c128500b6f1bb38db350'
with zipfile.ZipFile(BytesIO(v102delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.102 source barrel walkway, tenth gem, birds and lower dock.')

# v0.103 exact independent Bayou index page encoding.
v103parts=['v0.103-delta.part-0000', 'v0.103-delta.part-0001']
v103delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v103parts)
assert len(v103delta)==272292 and hashlib.sha256(v103delta).hexdigest()=='0e9ef99926bd185df7c98dd15898fdf5f363283022042d46fc5b215d1c8c6874'
with zipfile.ZipFile(BytesIO(v103delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.103 lossless independently keyed Bayou camera pages.')

# v0.104 source crate, upper guard, fourth skull and eleventh green gem.
v104parts=['v0.104-delta.part-0000']
v104delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v104parts)
assert len(v104delta)==139889 and hashlib.sha256(v104delta).hexdigest()=='41287c19f50a635cbbef8f524e6d513b200a1356cbd750814da0ac26a0dfd43c'
with zipfile.ZipFile(BytesIO(v104delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.104 source crate and upper guard route.')

# v0.105 source high ledge and blue orb.
v105parts=['v0.105-delta.part-0000']
v105delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v105parts)
assert len(v105delta)==108774 and hashlib.sha256(v105delta).hexdigest()=='ee382302141eefd3135e99b28a5a2e0cf108c37cef10079bd50111916c00ee31'
with zipfile.ZipFile(BytesIO(v105delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.105 source high ledge and blue orb.')

# v0.106 source cargo dock and checkpoint.
v106parts=['v0.106-delta.part-0000']
v106delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v106parts)
assert len(v106delta)==120015 and hashlib.sha256(v106delta).hexdigest()=='9ab3be45de871fb81c79be18e845e0080588600d4b80333055beebc883a6bfa8'
with zipfile.ZipFile(BytesIO(v106delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.106 source cargo dock and checkpoint.')

# v0.107 authentic dialogue and first pursuit.
v107parts=['v0.107-delta.part-0000']
v107delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v107parts)
assert len(v107delta)==137609 and hashlib.sha256(v107delta).hexdigest()=='7eb9e47493a810fbdefc7aa370a606a86d701cc2643846028dcf6b962c954fe8'
with zipfile.ZipFile(BytesIO(v107delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.107 source dialogue and first pursuit.')

# v0.108 source next pursuit boards and middle island.
v108parts=['v0.108-delta.part-0000']
v108delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v108parts)
assert len(v108delta)==117583 and hashlib.sha256(v108delta).hexdigest()=='88ecf6bd38fc4de9415c069a27460c3b19739516994b29b01e537ed2a51ed9bb'
with zipfile.ZipFile(BytesIO(v108delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.108 source next pursuit boards and island.')

# v0.109 lossless reachable-area crop of original Mountain far banks.
v109parts=['v0.109-delta.part-0000']
v109delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v109parts)
assert len(v109delta)==103308 and hashlib.sha256(v109delta).hexdigest()=='fd6a3b249f8b96ba6a859d91026acf7d6d1a0bfecd0cc6f3327c4c2566a8878d'
with zipfile.ZipFile(BytesIO(v109delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.109 lossless Mountain far-bank crop.')

# v0.110 source fifth, raised and net pursuit; original orb and optional pickups.
v110parts=['v0.110-delta.part-0000', 'v0.110-delta.part-0001']
v110delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v110parts)
assert len(v110delta)==160514 and hashlib.sha256(v110delta).hexdigest()=='97fec7eb01f7300cfa055ee9ba13d32a700c44f336bf6e4e0e88c32a8ea5e45a'
with zipfile.ZipFile(BytesIO(v110delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.110 source original net pursuit.')

# v0.111 source cargo pursuit.
v111parts=['v0.111-delta.part-0000', 'v0.111-delta.part-0001']
v111delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v111parts)
assert len(v111delta)==165773 and hashlib.sha256(v111delta).hexdigest()=='32332cc9e19eeb65367f5a46e6fe70c5ce0ebae65401af6cde18350154f98e84'
with zipfile.ZipFile(BytesIO(v111delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.111 source cargo pursuit.')

# v0.112 source curved dock pursuit.
v112parts=['v0.112-delta.part-0000', 'v0.112-delta.part-0001']
v112delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v112parts)
assert len(v112delta)==160040 and hashlib.sha256(v112delta).hexdigest()=='f387aade3e50155e037408b7bf37ee82614516f429f706b914dc98203daa8ae5'
with zipfile.ZipFile(BytesIO(v112delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.112 source curved dock pursuit.')

# v0.113 source final pursuit boards and sky repair.
v113parts=['v0.113-delta.part-0000', 'v0.113-delta.part-0001']
v113delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v113parts)
assert len(v113delta)==158193 and hashlib.sha256(v113delta).hexdigest()=='aeaf391b1c98988fa4970ceaf699d4d453517177065f258e922bade51ee1d6a2'
with zipfile.ZipFile(BytesIO(v113delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.113 original final pursuit boards.')

# v0.114 source Marine Village finale and grounded death.
v114parts=['v0.114-delta.part-0000', 'v0.114-delta.part-0001', 'v0.114-delta.part-0002']
v114delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v114parts)
assert len(v114delta)==227702 and hashlib.sha256(v114delta).hexdigest()=='3dce47411f544b7853f014a345e871c53507b3adb2fbf83ea834de023a2fb203'
with zipfile.ZipFile(BytesIO(v114delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.114 original Marine Village finale.')

# v0.115 source-measured carrier foot-contact and native isolated mask audit.
v115parts=['v0.115-delta.part-0000', 'v0.115-delta.part-0001', 'v0.115-delta.part-0002', 'v0.115-delta.part-0003', 'v0.115-delta.part-0004', 'v0.115-delta.part-0005', 'v0.115-delta.part-0006', 'v0.115-delta.part-0007', 'v0.115-delta.part-0008', 'v0.115-delta.part-0009']
v115delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v115parts)
assert len(v115delta)==987621 and hashlib.sha256(v115delta).hexdigest()=='18f363e716834c12bd633ae8f9407ab17d37b33039a1fd3bb833e5e42cc886ce'
with zipfile.ZipFile(BytesIO(v115delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.115 source-measured visual carrier contact.')

# v0.116 source-supported ground-death matte cleanup.
v116parts=['v0.116-delta.part-0000']
v116delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v116parts)
assert len(v116delta)==19444 and hashlib.sha256(v116delta).hexdigest()=='3cd49a53c6ac927b44ad3cfa6f7049696746f3e1c4ce3fcb91136772c11d838b'
with zipfile.ZipFile(BytesIO(v116delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.116 source-backed sprite matte cleanup.')

# v0.117: exact bounded intro storage recovery; no graphics, audio or gameplay changes.
v117delta=(base/'checkpoint'/'v0.117-delta.part-0000').read_bytes()
assert len(v117delta)==9683 and hashlib.sha256(v117delta).hexdigest()=='fa5cf9974d092028304829854730c5870ed4bd0631613b44e5ec7577c947c8c2'
with zipfile.ZipFile(BytesIO(v117delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
runpy.run_path(str(base/'cinematic/packed_v117/prepare.py'))
print('Verified and restored v0.117 exact native intro cartridge storage recovery.')

# v0.118 native campaign handoff, source Village Chief entry and actual transform audio.
v118parts=['v0.118-delta.part-0000', 'v0.118-delta.part-0001', 'v0.118-delta.part-0002', 'v0.118-delta.part-0003', 'v0.118-delta.part-0004']
v118delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v118parts)
assert len(v118delta)==433730 and hashlib.sha256(v118delta).hexdigest()=='036415c2b9af5663eafa4f207fc110479c6a625462541f8f2f553417fb2ce52f'
with zipfile.ZipFile(BytesIO(v118delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.118 source World 1 boss entry.')

# v0.118 HUD refinement: source-bounded concealed ornament repair.
v118hud=(base/'checkpoint'/'v0.118-hud-delta.part-0000').read_bytes()
assert len(v118hud)==45489 and hashlib.sha256(v118hud).hexdigest()=='7e0e0100884f2beb69ec96affedabbff717344d366d9feefe2c561f43645eeb3'
with zipfile.ZipFile(BytesIO(v118hud)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.118 refined source-bounded HUD.')

# v0.119 first playable source-supported Village Chief combat.
v119parts=['v0.119-delta.part-0000', 'v0.119-delta.part-0001']
v119delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v119parts)
assert len(v119delta)==112881 and hashlib.sha256(v119delta).hexdigest()=='a1c99056f86a76516f3b45850079a8bb4ff8710483e1402b00b089f002c3f9c8'
with zipfile.ZipFile(BytesIO(v119delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.119 native Village Chief combat.')

# v0.120 genuine native boss defeat, reward and durable unlock; lossless storage recovery.
v120parts=['v0.120-delta.part-0000', 'v0.120-delta.part-0001', 'v0.120-delta.part-0002', 'v0.120-delta.part-0003']
v120delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v120parts)
assert len(v120delta)==311080 and hashlib.sha256(v120delta).hexdigest()=='397c9bd68e4d44864ce7499e6ac046ebc838f8f1b08e62d05323572900fcf61a'
with zipfile.ZipFile(BytesIO(v120delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
runpy.run_path(str(base/'cinematic/packed_v120/prepare.py'))
print('Verified and restored v0.120 native Village Chief reward and unlock.')

# v0.121 source-supported Chief low sweep/recovery and exact packed arena assets.
v121parts=['v0.121-delta.part-0000', 'v0.121-delta.part-0001', 'v0.121-delta.part-0002', 'v0.121-delta.part-0003', 'v0.121-delta.part-0004', 'v0.121-delta.part-0005', 'v0.121-delta.part-0006']
v121delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v121parts)
assert len(v121delta)==620030 and hashlib.sha256(v121delta).hexdigest()=='9f317ded4d742652596f46ef86adc655f31064bd330571044bb5e10197b0b15e'
with zipfile.ZipFile(BytesIO(v121delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.121 source Chief sweep and recovery cels.')

# v0.122 lossless packing of seven static original source cards.
v122parts=['v0.122-delta.part-0000', 'v0.122-delta.part-0001']
v122delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v122parts)
assert len(v122delta)==149337 and hashlib.sha256(v122delta).hexdigest()=='52e9611bba7a6668d03f873c67d879d58a334ea4bf909ab132dd4b90ee593015'
with zipfile.ZipFile(BytesIO(v122delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
runpy.run_path(str(base/'level4_data/static-v122/prepare.py'))
print('Verified and restored v0.122 lossless static source cards.')

# v0.123 direct user-provided boss audio interval, native loop and event cues.
v123parts=['v0.123-delta.part-0000', 'v0.123-delta.part-0001', 'v0.123-delta.part-0002']
v123delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v123parts)
assert len(v123delta)==264396 and hashlib.sha256(v123delta).hexdigest()=='528ddf4e53bfba583d26ddede08626f6d801aa91eaa4ff2e9e5b8163f3156434'
with zipfile.ZipFile(BytesIO(v123delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.123 source boss audio loop and native event mixer.')

# v0.124 actual source kick/spin and distinct Chief diagonal strike.
v124parts=['v0.124-delta.part-0000']
v124delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v124parts)
assert len(v124delta)==29287 and hashlib.sha256(v124delta).hexdigest()=='117e429509523d26796c6c865f5293893642af1d27e815f0843e4cf10a5044e7'
with zipfile.ZipFile(BytesIO(v124delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.124 original source combat sequence cels.')

# v0.125 source Chief rising kick and lossless menu/Continue bank.
v125parts=['v0.125-delta.part-0000', 'v0.125-delta.part-0001']
v125delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v125parts)
assert len(v125delta)==171765 and hashlib.sha256(v125delta).hexdigest()=='986a5220f599eacc9bda03e6b5d400c18d7a152a4ad5cf2c841a3a14a1b48f6b'
with zipfile.ZipFile(BytesIO(v125delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.125 source rising kick and menu bank.')

# v0.126 source Sia takeoff, landing, ready stance and sword sweep cels.
v126parts=['v0.126-delta.part-0000']
v126delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v126parts)
assert len(v126delta)==40868 and hashlib.sha256(v126delta).hexdigest()=='6da3a29e986f4afd911ddd320e6edc337f51841238b79f785f17959705daa80f'
with zipfile.ZipFile(BytesIO(v126delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.126 source Super Sia movement cels.')

# v0.127 source directional crouch, passing stride and planted recovery.
v127parts=['v0.127-delta.part-0000']
v127delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v127parts)
assert len(v127delta)==36981 and hashlib.sha256(v127delta).hexdigest()=='271b6558b8dfecc5943d14b391d135dca8adb5d4951748e697895f25d5c057bb'
with zipfile.ZipFile(BytesIO(v127delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.127 source running and recovery cels.')

# v0.128 source Chief approach cycle and Super Sia aerial sword sequence.
v128parts=['v0.128-delta.part-0000']
v128delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v128parts)
assert len(v128delta)==45272 and hashlib.sha256(v128delta).hexdigest()=='e9edb41eabf00943e702515aa8b797c5b673c3d9d329ce3fdc027f229f28d967'
with zipfile.ZipFile(BytesIO(v128delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.128 original Chief and Sia movement cels.')

# v0.129 source Super Sia side spin, falling finish, and airborne recoil.
v129parts=['v0.129-delta.part-0000']
v129delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v129parts)
assert len(v129delta)==42220 and hashlib.sha256(v129delta).hexdigest()=='6c5a01d4f3daf13b940a7abc593cb8a323ad709b50d8275dc2a9e87f1447bf63'
with zipfile.ZipFile(BytesIO(v129delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.129 original Super Sia reaction and finish cels.')

# v0.130 source Super Sia transition timing and late aerial attack contact.
v130parts=['v0.130-delta.part-0000']
v130delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v130parts)
assert len(v130delta)==11980 and hashlib.sha256(v130delta).hexdigest()=='107d7fb49442718f3e592b83e99bc2b64c6164a8a0fe572ffa2e4de8a444736a'
with zipfile.ZipFile(BytesIO(v130delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.130 Sia animation transition refinement.')

# v0.131 source Chief sweep retract, reposition and landing.
v131parts=['v0.131-delta.part-0000']
v131delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v131parts)
assert len(v131delta)==44567 and hashlib.sha256(v131delta).hexdigest()=='5b092216a107cb2ed5f932f567ec7ce59312a5edc1cc5ecc16ef27996efe2431'
with zipfile.ZipFile(BytesIO(v131delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.131 source Chief leap cels and behavior.')

# v0.132 source Chief damage recoil and aerial hit star.
v132parts=['v0.132-delta.part-0000']
v132delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v132parts)
assert len(v132delta)==36289 and hashlib.sha256(v132delta).hexdigest()=='d067e1ac3fd2fa138d6d71e68326b6d6b7b035db7511657aae15bc52779ac338'
with zipfile.ZipFile(BytesIO(v132delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.132 source Chief damage response.')

# v0.133 source-matched aerial attack contact.
v133parts=['v0.133-delta.part-0000']
v133delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v133parts)
assert len(v133delta)==26160 and hashlib.sha256(v133delta).hexdigest()=='be149835c8858f4753cd75ae70fbb0bd7bb1b2b087f7fec8895c47003945fba4'
with zipfile.ZipFile(BytesIO(v133delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.133 aerial strike contact.')

# v0.134 source-matched grounded attack contact.
v134parts=['v0.134-delta.part-0000']
v134delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v134parts)
assert len(v134delta)==35109 and hashlib.sha256(v134delta).hexdigest()=='dd98f0a10904eb3b65ca1613d8730aa62b9fd2e2f654797681bf447d59cee72b'
with zipfile.ZipFile(BytesIO(v134delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.134 grounded strike and guard contact.')

# v0.135 source Chief offensive cels and pose-specific contact.
v135parts=['v0.135-delta.part-0000', 'v0.135-delta.part-0001', 'v0.135-delta.part-0002', 'v0.135-delta.part-0003', 'v0.135-delta.part-0004', 'v0.135-delta.part-0005', 'v0.135-delta.part-0006', 'v0.135-delta.part-0007', 'v0.135-delta.part-0008', 'v0.135-delta.part-0009', 'v0.135-delta.part-0010', 'v0.135-delta.part-0011', 'v0.135-delta.part-0012', 'v0.135-delta.part-0013', 'v0.135-delta.part-0014', 'v0.135-delta.part-0015', 'v0.135-delta.part-0016', 'v0.135-delta.part-0017', 'v0.135-delta.part-0018', 'v0.135-delta.part-0019', 'v0.135-delta.part-0020', 'v0.135-delta.part-0021', 'v0.135-delta.part-0022', 'v0.135-delta.part-0023', 'v0.135-delta.part-0024']
v135delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v135parts)
assert len(v135delta)==2063055 and hashlib.sha256(v135delta).hexdigest()=='09ed2eab31a026883e5a83e8ffb12f4714a27e73ace59d30092b016053fd89db'
with zipfile.ZipFile(BytesIO(v135delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.135 Chief offensive contact and native proof.')

# v0.136 source Chief attack preparations and complete native encounter.
v136parts=['v0.136-delta.part-0000', 'v0.136-delta.part-0001', 'v0.136-delta.part-0002', 'v0.136-delta.part-0003']
v136delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v136parts)
assert len(v136delta)==312699 and hashlib.sha256(v136delta).hexdigest()=='9df1c8001da150cac8490d1ea101c7739cf5f325a94d3ec1d75a3976527a6b08'
with zipfile.ZipFile(BytesIO(v136delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.136 Chief preparation cels and final native encounter proof.')

# v0.137 Chief visible damage & recovery.
v137parts=['v0.137-delta.part-0000', 'v0.137-delta.part-0001', 'v0.137-delta.part-0002', 'v0.137-delta.part-0003', 'v0.137-delta.part-0004', 'v0.137-delta.part-0005', 'v0.137-delta.part-0006', 'v0.137-delta.part-0007', 'v0.137-delta.part-0008', 'v0.137-delta.part-0009', 'v0.137-delta.part-0010', 'v0.137-delta.part-0011', 'v0.137-delta.part-0012', 'v0.137-delta.part-0013', 'v0.137-delta.part-0014', 'v0.137-delta.part-0015', 'v0.137-delta.part-0016', 'v0.137-delta.part-0017', 'v0.137-delta.part-0018', 'v0.137-delta.part-0019', 'v0.137-delta.part-0020', 'v0.137-delta.part-0021', 'v0.137-delta.part-0022', 'v0.137-delta.part-0023', 'v0.137-delta.part-0024', 'v0.137-delta.part-0025', 'v0.137-delta.part-0026', 'v0.137-delta.part-0027', 'v0.137-delta.part-0028', 'v0.137-delta.part-0029', 'v0.137-delta.part-0030', 'v0.137-delta.part-0031', 'v0.137-delta.part-0032', 'v0.137-delta.part-0033', 'v0.137-delta.part-0034', 'v0.137-delta.part-0035', 'v0.137-delta.part-0036']
v137delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v137parts)
assert len(v137delta)==3077158 and hashlib.sha256(v137delta).hexdigest()=='80e642dbea7968962157ea747065fc3dbeecc184ccf70cf4c69ac17dd19fa886'
with zipfile.ZipFile(BytesIO(v137delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.137 visible Chief damage reaction and native proof.')

# v0.138 genuine source-ready stance versus actual damage.
v138parts=['v0.138-delta.part-0000', 'v0.138-delta.part-0001', 'v0.138-delta.part-0002', 'v0.138-delta.part-0003', 'v0.138-delta.part-0004', 'v0.138-delta.part-0005', 'v0.138-delta.part-0006', 'v0.138-delta.part-0007', 'v0.138-delta.part-0008', 'v0.138-delta.part-0009', 'v0.138-delta.part-0010']
v138delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v138parts)
assert len(v138delta)==892162 and hashlib.sha256(v138delta).hexdigest()=='02af8c619574cdd9514517f797a18882b767b1db222825e9d2124ced081d7420'
with zipfile.ZipFile(BytesIO(v138delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.138 exact source-ready stance and native proof.')

# v0.139 shared genuine Continue sequence and stage-specific retry.
v139parts=['v0.139-delta.part-0000', 'v0.139-delta.part-0001', 'v0.139-delta.part-0002', 'v0.139-delta.part-0003', 'v0.139-delta.part-0004', 'v0.139-delta.part-0005', 'v0.139-delta.part-0006', 'v0.139-delta.part-0007', 'v0.139-delta.part-0008', 'v0.139-delta.part-0009', 'v0.139-delta.part-0010', 'v0.139-delta.part-0011', 'v0.139-delta.part-0012']
v139delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v139parts)
assert len(v139delta)==1076219 and hashlib.sha256(v139delta).hexdigest()=='e68b2aae9dc548b9bb1e8643f2ec4974bf2e4fd75346c4130e2b75278640c345'
with zipfile.ZipFile(BytesIO(v139delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.139 source Continue across Bayou, Marine and Chief.')

# v0.140 Level 1 persistent lives and genuine source Continue.
v140parts=['v0.140-delta.part-0000', 'v0.140-delta.part-0001', 'v0.140-delta.part-0002', 'v0.140-delta.part-0003', 'v0.140-delta.part-0004']
v140delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v140parts)
assert len(v140delta)==379592 and hashlib.sha256(v140delta).hexdigest()=='61a92ee7089d91d2ad2f3766ba8b751556d8876f05b7bd3df06ac7dd37ad16ed'
with zipfile.ZipFile(BytesIO(v140delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.140 Level 1 lives and source Continue.')

# v0.141 retained source health cells and final damage animation.
v141parts=['v0.141-delta.part-0000', 'v0.141-delta.part-0001', 'v0.141-delta.part-0002', 'v0.141-delta.part-0003', 'v0.141-delta.part-0004', 'v0.141-delta.part-0005', 'v0.141-delta.part-0006', 'v0.141-delta.part-0007', 'v0.141-delta.part-0008', 'v0.141-delta.part-0009', 'v0.141-delta.part-0010', 'v0.141-delta.part-0011', 'v0.141-delta.part-0012', 'v0.141-delta.part-0013', 'v0.141-delta.part-0014', 'v0.141-delta.part-0015', 'v0.141-delta.part-0016', 'v0.141-delta.part-0017', 'v0.141-delta.part-0018', 'v0.141-delta.part-0019', 'v0.141-delta.part-0020', 'v0.141-delta.part-0021', 'v0.141-delta.part-0022']
v141delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v141parts)
assert len(v141delta)==1879498 and hashlib.sha256(v141delta).hexdigest()=='22a4526c803107fd0733cae879c23ea9cd46128da532b2a0e57f6706c5cf4108'
with zipfile.ZipFile(BytesIO(v141delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.141 source health fragments and native proof.')

# v0.142 source-supported same-facing airy kick follow-up.
v142parts=['v0.142-delta.part-0000', 'v0.142-delta.part-0001', 'v0.142-delta.part-0002', 'v0.142-delta.part-0003', 'v0.142-delta.part-0004', 'v0.142-delta.part-0005', 'v0.142-delta.part-0006']
v142delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v142parts)
assert len(v142delta)==531920 and hashlib.sha256(v142delta).hexdigest()=='02d2b4df130c1ce4f71484d137fe615e4694dcfb6e30a09a73187f8b6093fc80'
with zipfile.ZipFile(BytesIO(v142delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.142 source chronology and native proof.')

# v0.143 lossless hot/cold Bayou dictionary and stage-local decoder.
v143parts=['v0.143-delta.part-0000', 'v0.143-delta.part-0001', 'v0.143-delta.part-0002', 'v0.143-delta.part-0003', 'v0.143-delta.part-0004', 'v0.143-delta.part-0005', 'v0.143-delta.part-0006', 'v0.143-delta.part-0007', 'v0.143-delta.part-0008', 'v0.143-delta.part-0009', 'v0.143-delta.part-0010', 'v0.143-delta.part-0011', 'v0.143-delta.part-0012', 'v0.143-delta.part-0013', 'v0.143-delta.part-0014', 'v0.143-delta.part-0015', 'v0.143-delta.part-0016', 'v0.143-delta.part-0017', 'v0.143-delta.part-0018']
v143delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v143parts)
assert len(v143delta)==1569612 and hashlib.sha256(v143delta).hexdigest()=='db65d22dd7e9d329b560bf570b31e42de1ee15a9f6e3a5739d0888b2e2201cbc'
with zipfile.ZipFile(BytesIO(v143delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.143 lossless Bayou dictionary and warm native proof.')

# v0.144: source-backed independent vertical parallax, native controls and fresh proof.
v144parts=['v0.144-delta.part-0000', 'v0.144-delta.part-0001', 'v0.144-delta.part-0002', 'v0.144-delta.part-0003', 'v0.144-delta.part-0004', 'v0.144-delta.part-0005', 'v0.144-delta.part-0006', 'v0.144-delta.part-0007', 'v0.144-delta.part-0008', 'v0.144-delta.part-0009', 'v0.144-delta.part-0010', 'v0.144-delta.part-0011', 'v0.144-delta.part-0012', 'v0.144-delta.part-0013', 'v0.144-delta.part-0014', 'v0.144-delta.part-0015', 'v0.144-delta.part-0016', 'v0.144-delta.part-0017', 'v0.144-delta.part-0018', 'v0.144-delta.part-0019', 'v0.144-delta.part-0020', 'v0.144-delta.part-0021', 'v0.144-delta.part-0022', 'v0.144-delta.part-0023', 'v0.144-delta.part-0024', 'v0.144-delta.part-0025', 'v0.144-delta.part-0026', 'v0.144-delta.part-0027', 'v0.144-delta.part-0028', 'v0.144-delta.part-0029', 'v0.144-delta.part-0030', 'v0.144-delta.part-0031', 'v0.144-delta.part-0032', 'v0.144-delta.part-0033', 'v0.144-delta.part-0034', 'v0.144-delta.part-0035', 'v0.144-delta.part-0036', 'v0.144-delta.part-0037', 'v0.144-delta.part-0038', 'v0.144-delta.part-0039', 'v0.144-delta.part-0040', 'v0.144-delta.part-0041', 'v0.144-delta.part-0042', 'v0.144-delta.part-0043', 'v0.144-delta.part-0044', 'v0.144-delta.part-0045', 'v0.144-delta.part-0046', 'v0.144-delta.part-0047', 'v0.144-delta.part-0048', 'v0.144-delta.part-0049', 'v0.144-delta.part-0050', 'v0.144-delta.part-0051', 'v0.144-delta.part-0052', 'v0.144-delta.part-0053', 'v0.144-delta.part-0054', 'v0.144-delta.part-0055', 'v0.144-delta.part-0056', 'v0.144-delta.part-0057', 'v0.144-delta.part-0058', 'v0.144-delta.part-0059', 'v0.144-delta.part-0060', 'v0.144-delta.part-0061', 'v0.144-delta.part-0062', 'v0.144-delta.part-0063', 'v0.144-delta.part-0064', 'v0.144-delta.part-0065', 'v0.144-delta.part-0066', 'v0.144-delta.part-0067', 'v0.144-delta.part-0068', 'v0.144-delta.part-0069', 'v0.144-delta.part-0070', 'v0.144-delta.part-0071', 'v0.144-delta.part-0072', 'v0.144-delta.part-0073', 'v0.144-delta.part-0074', 'v0.144-delta.part-0075', 'v0.144-delta.part-0076', 'v0.144-delta.part-0077', 'v0.144-delta.part-0078', 'v0.144-delta.part-0079']
v144delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v144parts)
assert len(v144delta)==6665671 and hashlib.sha256(v144delta).hexdigest()=='e7602a2771cfe5738c8f621ccdc22e1e219ef4c335af74db6ec51e62080e26d9'
with zipfile.ZipFile(BytesIO(v144delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.144 source vertical camera and native combat proof.')

# v0.145: source-registered Sia stride, planted movement and full native proof.
v145parts=['v0.145-delta.part-0000', 'v0.145-delta.part-0001', 'v0.145-delta.part-0002', 'v0.145-delta.part-0003', 'v0.145-delta.part-0004', 'v0.145-delta.part-0005', 'v0.145-delta.part-0006', 'v0.145-delta.part-0007', 'v0.145-delta.part-0008', 'v0.145-delta.part-0009', 'v0.145-delta.part-0010', 'v0.145-delta.part-0011', 'v0.145-delta.part-0012', 'v0.145-delta.part-0013', 'v0.145-delta.part-0014', 'v0.145-delta.part-0015', 'v0.145-delta.part-0016', 'v0.145-delta.part-0017', 'v0.145-delta.part-0018', 'v0.145-delta.part-0019', 'v0.145-delta.part-0020', 'v0.145-delta.part-0021', 'v0.145-delta.part-0022', 'v0.145-delta.part-0023', 'v0.145-delta.part-0024', 'v0.145-delta.part-0025', 'v0.145-delta.part-0026', 'v0.145-delta.part-0027', 'v0.145-delta.part-0028', 'v0.145-delta.part-0029', 'v0.145-delta.part-0030', 'v0.145-delta.part-0031', 'v0.145-delta.part-0032', 'v0.145-delta.part-0033', 'v0.145-delta.part-0034', 'v0.145-delta.part-0035', 'v0.145-delta.part-0036', 'v0.145-delta.part-0037', 'v0.145-delta.part-0038', 'v0.145-delta.part-0039', 'v0.145-delta.part-0040', 'v0.145-delta.part-0041', 'v0.145-delta.part-0042', 'v0.145-delta.part-0043', 'v0.145-delta.part-0044', 'v0.145-delta.part-0045', 'v0.145-delta.part-0046', 'v0.145-delta.part-0047', 'v0.145-delta.part-0048', 'v0.145-delta.part-0049', 'v0.145-delta.part-0050', 'v0.145-delta.part-0051', 'v0.145-delta.part-0052', 'v0.145-delta.part-0053', 'v0.145-delta.part-0054', 'v0.145-delta.part-0055', 'v0.145-delta.part-0056', 'v0.145-delta.part-0057', 'v0.145-delta.part-0058', 'v0.145-delta.part-0059', 'v0.145-delta.part-0060', 'v0.145-delta.part-0061', 'v0.145-delta.part-0062', 'v0.145-delta.part-0063', 'v0.145-delta.part-0064', 'v0.145-delta.part-0065', 'v0.145-delta.part-0066', 'v0.145-delta.part-0067', 'v0.145-delta.part-0068', 'v0.145-delta.part-0069', 'v0.145-delta.part-0070', 'v0.145-delta.part-0071', 'v0.145-delta.part-0072', 'v0.145-delta.part-0073', 'v0.145-delta.part-0074', 'v0.145-delta.part-0075', 'v0.145-delta.part-0076', 'v0.145-delta.part-0077', 'v0.145-delta.part-0078', 'v0.145-delta.part-0079', 'v0.145-delta.part-0080', 'v0.145-delta.part-0081', 'v0.145-delta.part-0082', 'v0.145-delta.part-0083', 'v0.145-delta.part-0084', 'v0.145-delta.part-0085', 'v0.145-delta.part-0086', 'v0.145-delta.part-0087', 'v0.145-delta.part-0088', 'v0.145-delta.part-0089', 'v0.145-delta.part-0090', 'v0.145-delta.part-0091', 'v0.145-delta.part-0092', 'v0.145-delta.part-0093', 'v0.145-delta.part-0094', 'v0.145-delta.part-0095', 'v0.145-delta.part-0096', 'v0.145-delta.part-0097', 'v0.145-delta.part-0098', 'v0.145-delta.part-0099', 'v0.145-delta.part-0100', 'v0.145-delta.part-0101', 'v0.145-delta.part-0102', 'v0.145-delta.part-0103', 'v0.145-delta.part-0104', 'v0.145-delta.part-0105', 'v0.145-delta.part-0106', 'v0.145-delta.part-0107']
v145delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v145parts)
assert len(v145delta)==9043035 and hashlib.sha256(v145delta).hexdigest()=='a4ab734d299a2d277909a87409d9b3a45a2bf3257d7d52e833bbf3311ec0efc1'
with zipfile.ZipFile(BytesIO(v145delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.145 source Sia locomotion and native combat proof.')

# v0.146: literal source directional apex with native regression proof.
v146parts=['v0.146-delta.part-0000', 'v0.146-delta.part-0001', 'v0.146-delta.part-0002', 'v0.146-delta.part-0003', 'v0.146-delta.part-0004', 'v0.146-delta.part-0005', 'v0.146-delta.part-0006', 'v0.146-delta.part-0007', 'v0.146-delta.part-0008', 'v0.146-delta.part-0009', 'v0.146-delta.part-0010', 'v0.146-delta.part-0011', 'v0.146-delta.part-0012', 'v0.146-delta.part-0013', 'v0.146-delta.part-0014', 'v0.146-delta.part-0015', 'v0.146-delta.part-0016', 'v0.146-delta.part-0017', 'v0.146-delta.part-0018', 'v0.146-delta.part-0019', 'v0.146-delta.part-0020', 'v0.146-delta.part-0021', 'v0.146-delta.part-0022', 'v0.146-delta.part-0023', 'v0.146-delta.part-0024', 'v0.146-delta.part-0025', 'v0.146-delta.part-0026', 'v0.146-delta.part-0027', 'v0.146-delta.part-0028', 'v0.146-delta.part-0029', 'v0.146-delta.part-0030', 'v0.146-delta.part-0031', 'v0.146-delta.part-0032', 'v0.146-delta.part-0033', 'v0.146-delta.part-0034']
v146delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v146parts)
assert len(v146delta)==2861102 and hashlib.sha256(v146delta).hexdigest()=='ac40865148ca8823d984f1259e70a822479c7560b60276a5c7119a833f1fe785'
with zipfile.ZipFile(BytesIO(v146delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.146 original directional apex and native proof.')

# v0.147: fitted source airborne timing and exact native proof.
v147parts=['v0.147-delta.part-0000', 'v0.147-delta.part-0001', 'v0.147-delta.part-0002', 'v0.147-delta.part-0003', 'v0.147-delta.part-0004', 'v0.147-delta.part-0005', 'v0.147-delta.part-0006', 'v0.147-delta.part-0007', 'v0.147-delta.part-0008', 'v0.147-delta.part-0009', 'v0.147-delta.part-0010', 'v0.147-delta.part-0011', 'v0.147-delta.part-0012', 'v0.147-delta.part-0013', 'v0.147-delta.part-0014', 'v0.147-delta.part-0015', 'v0.147-delta.part-0016', 'v0.147-delta.part-0017', 'v0.147-delta.part-0018', 'v0.147-delta.part-0019', 'v0.147-delta.part-0020', 'v0.147-delta.part-0021', 'v0.147-delta.part-0022', 'v0.147-delta.part-0023', 'v0.147-delta.part-0024', 'v0.147-delta.part-0025', 'v0.147-delta.part-0026', 'v0.147-delta.part-0027', 'v0.147-delta.part-0028', 'v0.147-delta.part-0029', 'v0.147-delta.part-0030', 'v0.147-delta.part-0031', 'v0.147-delta.part-0032', 'v0.147-delta.part-0033', 'v0.147-delta.part-0034', 'v0.147-delta.part-0035', 'v0.147-delta.part-0036', 'v0.147-delta.part-0037', 'v0.147-delta.part-0038', 'v0.147-delta.part-0039', 'v0.147-delta.part-0040', 'v0.147-delta.part-0041', 'v0.147-delta.part-0042', 'v0.147-delta.part-0043', 'v0.147-delta.part-0044', 'v0.147-delta.part-0045', 'v0.147-delta.part-0046', 'v0.147-delta.part-0047', 'v0.147-delta.part-0048', 'v0.147-delta.part-0049', 'v0.147-delta.part-0050', 'v0.147-delta.part-0051', 'v0.147-delta.part-0052', 'v0.147-delta.part-0053', 'v0.147-delta.part-0054', 'v0.147-delta.part-0055', 'v0.147-delta.part-0056', 'v0.147-delta.part-0057', 'v0.147-delta.part-0058', 'v0.147-delta.part-0059', 'v0.147-delta.part-0060', 'v0.147-delta.part-0061', 'v0.147-delta.part-0062', 'v0.147-delta.part-0063', 'v0.147-delta.part-0064', 'v0.147-delta.part-0065', 'v0.147-delta.part-0066', 'v0.147-delta.part-0067', 'v0.147-delta.part-0068', 'v0.147-delta.part-0069', 'v0.147-delta.part-0070', 'v0.147-delta.part-0071', 'v0.147-delta.part-0072', 'v0.147-delta.part-0073', 'v0.147-delta.part-0074', 'v0.147-delta.part-0075', 'v0.147-delta.part-0076', 'v0.147-delta.part-0077', 'v0.147-delta.part-0078', 'v0.147-delta.part-0079', 'v0.147-delta.part-0080', 'v0.147-delta.part-0081', 'v0.147-delta.part-0082', 'v0.147-delta.part-0083', 'v0.147-delta.part-0084', 'v0.147-delta.part-0085', 'v0.147-delta.part-0086', 'v0.147-delta.part-0087', 'v0.147-delta.part-0088', 'v0.147-delta.part-0089', 'v0.147-delta.part-0090', 'v0.147-delta.part-0091', 'v0.147-delta.part-0092', 'v0.147-delta.part-0093']
v147delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v147parts)
assert len(v147delta)==7864032 and hashlib.sha256(v147delta).hexdigest()=='04418c82b2573aafb67f2c82b1334dc516dec81c58288e89866d294f5599492f'
with zipfile.ZipFile(BytesIO(v147delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.147 fitted source jump timing and native proof.')

# v0.148: original deck-relative attack origins and exact native proof.
v148parts=['v0.148-delta.part-0000', 'v0.148-delta.part-0001', 'v0.148-delta.part-0002', 'v0.148-delta.part-0003', 'v0.148-delta.part-0004', 'v0.148-delta.part-0005', 'v0.148-delta.part-0006', 'v0.148-delta.part-0007', 'v0.148-delta.part-0008', 'v0.148-delta.part-0009', 'v0.148-delta.part-0010', 'v0.148-delta.part-0011', 'v0.148-delta.part-0012', 'v0.148-delta.part-0013', 'v0.148-delta.part-0014', 'v0.148-delta.part-0015', 'v0.148-delta.part-0016', 'v0.148-delta.part-0017', 'v0.148-delta.part-0018', 'v0.148-delta.part-0019', 'v0.148-delta.part-0020', 'v0.148-delta.part-0021', 'v0.148-delta.part-0022', 'v0.148-delta.part-0023', 'v0.148-delta.part-0024', 'v0.148-delta.part-0025', 'v0.148-delta.part-0026', 'v0.148-delta.part-0027', 'v0.148-delta.part-0028', 'v0.148-delta.part-0029', 'v0.148-delta.part-0030']
v148delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v148parts)
assert len(v148delta)==2561463 and hashlib.sha256(v148delta).hexdigest()=='14c4b13d22f7cf97b1622ac65fb022423e4e533b3cc942130650df60adaeced5'
with zipfile.ZipFile(BytesIO(v148delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.148 source deck-relative combat roots and native proof.')

# v0.149: original source-fitted kick root shifts and exact native proof.
v149parts=['v0.149-delta.part-0000', 'v0.149-delta.part-0001', 'v0.149-delta.part-0002', 'v0.149-delta.part-0003', 'v0.149-delta.part-0004', 'v0.149-delta.part-0005', 'v0.149-delta.part-0006', 'v0.149-delta.part-0007', 'v0.149-delta.part-0008', 'v0.149-delta.part-0009', 'v0.149-delta.part-0010', 'v0.149-delta.part-0011', 'v0.149-delta.part-0012', 'v0.149-delta.part-0013', 'v0.149-delta.part-0014', 'v0.149-delta.part-0015', 'v0.149-delta.part-0016', 'v0.149-delta.part-0017', 'v0.149-delta.part-0018', 'v0.149-delta.part-0019', 'v0.149-delta.part-0020', 'v0.149-delta.part-0021', 'v0.149-delta.part-0022', 'v0.149-delta.part-0023', 'v0.149-delta.part-0024', 'v0.149-delta.part-0025', 'v0.149-delta.part-0026', 'v0.149-delta.part-0027']
v149delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v149parts)
assert len(v149delta)==2336676 and hashlib.sha256(v149delta).hexdigest()=='19490df5ecb0042ef1ab749244492f6187c6e23e913d581fe6c1f75fbb7769a8'
with zipfile.ZipFile(BytesIO(v149delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.149 original kick-root shifts and native proof.')

# v0.150: original sword windup/initial slash and source chronology.
v150parts=['v0.150-delta.part-0000', 'v0.150-delta.part-0001', 'v0.150-delta.part-0002', 'v0.150-delta.part-0003', 'v0.150-delta.part-0004', 'v0.150-delta.part-0005', 'v0.150-delta.part-0006', 'v0.150-delta.part-0007', 'v0.150-delta.part-0008', 'v0.150-delta.part-0009', 'v0.150-delta.part-0010', 'v0.150-delta.part-0011', 'v0.150-delta.part-0012', 'v0.150-delta.part-0013', 'v0.150-delta.part-0014', 'v0.150-delta.part-0015', 'v0.150-delta.part-0016', 'v0.150-delta.part-0017', 'v0.150-delta.part-0018', 'v0.150-delta.part-0019', 'v0.150-delta.part-0020', 'v0.150-delta.part-0021', 'v0.150-delta.part-0022', 'v0.150-delta.part-0023', 'v0.150-delta.part-0024', 'v0.150-delta.part-0025', 'v0.150-delta.part-0026', 'v0.150-delta.part-0027', 'v0.150-delta.part-0028', 'v0.150-delta.part-0029', 'v0.150-delta.part-0030', 'v0.150-delta.part-0031', 'v0.150-delta.part-0032', 'v0.150-delta.part-0033', 'v0.150-delta.part-0034', 'v0.150-delta.part-0035', 'v0.150-delta.part-0036', 'v0.150-delta.part-0037', 'v0.150-delta.part-0038', 'v0.150-delta.part-0039', 'v0.150-delta.part-0040', 'v0.150-delta.part-0041', 'v0.150-delta.part-0042', 'v0.150-delta.part-0043', 'v0.150-delta.part-0044', 'v0.150-delta.part-0045', 'v0.150-delta.part-0046', 'v0.150-delta.part-0047', 'v0.150-delta.part-0048', 'v0.150-delta.part-0049', 'v0.150-delta.part-0050', 'v0.150-delta.part-0051', 'v0.150-delta.part-0052', 'v0.150-delta.part-0053', 'v0.150-delta.part-0054', 'v0.150-delta.part-0055', 'v0.150-delta.part-0056', 'v0.150-delta.part-0057', 'v0.150-delta.part-0058', 'v0.150-delta.part-0059', 'v0.150-delta.part-0060', 'v0.150-delta.part-0061', 'v0.150-delta.part-0062', 'v0.150-delta.part-0063', 'v0.150-delta.part-0064', 'v0.150-delta.part-0065']
v150delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v150parts)
assert len(v150delta)==5539771 and hashlib.sha256(v150delta).hexdigest()=='21d68ce3b407f9d4ea676a585f513ecbe875b57db9c8ece7a155245f4757bc06'
with zipfile.ZipFile(BytesIO(v150delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.150 original source sword phases and native proof.')

# v0.151: source-registered horizontal sword roots and exact native proof.
v151parts=['v0.151-delta.part-0000', 'v0.151-delta.part-0001', 'v0.151-delta.part-0002', 'v0.151-delta.part-0003', 'v0.151-delta.part-0004', 'v0.151-delta.part-0005', 'v0.151-delta.part-0006', 'v0.151-delta.part-0007', 'v0.151-delta.part-0008', 'v0.151-delta.part-0009', 'v0.151-delta.part-0010', 'v0.151-delta.part-0011', 'v0.151-delta.part-0012', 'v0.151-delta.part-0013', 'v0.151-delta.part-0014', 'v0.151-delta.part-0015', 'v0.151-delta.part-0016', 'v0.151-delta.part-0017', 'v0.151-delta.part-0018', 'v0.151-delta.part-0019', 'v0.151-delta.part-0020', 'v0.151-delta.part-0021', 'v0.151-delta.part-0022', 'v0.151-delta.part-0023', 'v0.151-delta.part-0024', 'v0.151-delta.part-0025', 'v0.151-delta.part-0026', 'v0.151-delta.part-0027', 'v0.151-delta.part-0028', 'v0.151-delta.part-0029', 'v0.151-delta.part-0030', 'v0.151-delta.part-0031', 'v0.151-delta.part-0032', 'v0.151-delta.part-0033']
v151delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v151parts)
assert len(v151delta)==2799594 and hashlib.sha256(v151delta).hexdigest()=='6058608943c2931b80bde0d7614d211d528ac6a0ca34fdb6c885c02ce785bee1'
with zipfile.ZipFile(BytesIO(v151delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.151 original source sword root movement and native proof.')

# v0.152: ordinary Sia source stride and exact native proof.
v152parts=['v0.152-delta.part-0000', 'v0.152-delta.part-0001', 'v0.152-delta.part-0002', 'v0.152-delta.part-0003', 'v0.152-delta.part-0004', 'v0.152-delta.part-0005', 'v0.152-delta.part-0006', 'v0.152-delta.part-0007', 'v0.152-delta.part-0008', 'v0.152-delta.part-0009', 'v0.152-delta.part-0010', 'v0.152-delta.part-0011', 'v0.152-delta.part-0012', 'v0.152-delta.part-0013', 'v0.152-delta.part-0014', 'v0.152-delta.part-0015', 'v0.152-delta.part-0016', 'v0.152-delta.part-0017', 'v0.152-delta.part-0018', 'v0.152-delta.part-0019', 'v0.152-delta.part-0020', 'v0.152-delta.part-0021', 'v0.152-delta.part-0022', 'v0.152-delta.part-0023', 'v0.152-delta.part-0024', 'v0.152-delta.part-0025', 'v0.152-delta.part-0026', 'v0.152-delta.part-0027', 'v0.152-delta.part-0028', 'v0.152-delta.part-0029', 'v0.152-delta.part-0030', 'v0.152-delta.part-0031', 'v0.152-delta.part-0032', 'v0.152-delta.part-0033', 'v0.152-delta.part-0034', 'v0.152-delta.part-0035', 'v0.152-delta.part-0036', 'v0.152-delta.part-0037', 'v0.152-delta.part-0038', 'v0.152-delta.part-0039', 'v0.152-delta.part-0040', 'v0.152-delta.part-0041', 'v0.152-delta.part-0042', 'v0.152-delta.part-0043', 'v0.152-delta.part-0044', 'v0.152-delta.part-0045', 'v0.152-delta.part-0046', 'v0.152-delta.part-0047', 'v0.152-delta.part-0048', 'v0.152-delta.part-0049', 'v0.152-delta.part-0050']
v152delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v152parts)
assert len(v152delta)==4281179 and hashlib.sha256(v152delta).hexdigest()=='543949d8ee4863f61b5fe998c80efccf4d055a2f28fb90b1e436fbb7d249f095'
with zipfile.ZipFile(BytesIO(v152delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.152 ordinary Sia source stride and native proof.')

# v0.153: ordinary Sia source Bayou stride and exact native proof.
v153parts=['v0.153-delta.part-0000', 'v0.153-delta.part-0001', 'v0.153-delta.part-0002', 'v0.153-delta.part-0003', 'v0.153-delta.part-0004', 'v0.153-delta.part-0005', 'v0.153-delta.part-0006', 'v0.153-delta.part-0007', 'v0.153-delta.part-0008', 'v0.153-delta.part-0009', 'v0.153-delta.part-0010', 'v0.153-delta.part-0011', 'v0.153-delta.part-0012', 'v0.153-delta.part-0013', 'v0.153-delta.part-0014', 'v0.153-delta.part-0015', 'v0.153-delta.part-0016', 'v0.153-delta.part-0017', 'v0.153-delta.part-0018', 'v0.153-delta.part-0019', 'v0.153-delta.part-0020', 'v0.153-delta.part-0021', 'v0.153-delta.part-0022', 'v0.153-delta.part-0023', 'v0.153-delta.part-0024', 'v0.153-delta.part-0025', 'v0.153-delta.part-0026', 'v0.153-delta.part-0027']
v153delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v153parts)
assert len(v153delta)==2277399 and hashlib.sha256(v153delta).hexdigest()=='3200469b4d44a15a7c982d15d7ee3750d6ab4b921eb6f1dc30c23c8135fc7f3b'
with zipfile.ZipFile(BytesIO(v153delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.153 original Bayou stride and native proof.')

# v0.154: ordinary Sia source Mountain Tops stride and exact native proof.
v154parts=['v0.154-delta.part-0000', 'v0.154-delta.part-0001', 'v0.154-delta.part-0002', 'v0.154-delta.part-0003', 'v0.154-delta.part-0004', 'v0.154-delta.part-0005', 'v0.154-delta.part-0006', 'v0.154-delta.part-0007', 'v0.154-delta.part-0008', 'v0.154-delta.part-0009', 'v0.154-delta.part-0010', 'v0.154-delta.part-0011', 'v0.154-delta.part-0012', 'v0.154-delta.part-0013', 'v0.154-delta.part-0014', 'v0.154-delta.part-0015', 'v0.154-delta.part-0016', 'v0.154-delta.part-0017', 'v0.154-delta.part-0018', 'v0.154-delta.part-0019', 'v0.154-delta.part-0020', 'v0.154-delta.part-0021', 'v0.154-delta.part-0022', 'v0.154-delta.part-0023', 'v0.154-delta.part-0024', 'v0.154-delta.part-0025', 'v0.154-delta.part-0026', 'v0.154-delta.part-0027']
v154delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v154parts)
assert len(v154delta)==2279879 and hashlib.sha256(v154delta).hexdigest()=='644a7b682b1a51e6d9a49117cbd72fce1ffbe5645e6b78ccf3c7f16392ee4114'
with zipfile.ZipFile(BytesIO(v154delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.154 original Mountain Tops stride and native proof.')

# v0.155: original Level 1 ordinary Sia running and actual native proof.
v155parts=['v0.155-delta.part-0000', 'v0.155-delta.part-0001', 'v0.155-delta.part-0002', 'v0.155-delta.part-0003', 'v0.155-delta.part-0004', 'v0.155-delta.part-0005', 'v0.155-delta.part-0006', 'v0.155-delta.part-0007', 'v0.155-delta.part-0008', 'v0.155-delta.part-0009', 'v0.155-delta.part-0010', 'v0.155-delta.part-0011', 'v0.155-delta.part-0012', 'v0.155-delta.part-0013', 'v0.155-delta.part-0014', 'v0.155-delta.part-0015']
v155delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v155parts)
assert len(v155delta)==1317655 and hashlib.sha256(v155delta).hexdigest()=='84affff01a3a0f63b9b3c17ef29ce6bd6d7e4196ac27b3a3f62098f7d5b8357c'
with zipfile.ZipFile(BytesIO(v155delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.155 original Level 1 stride and native proof.')

# v0.156: independently confirmed ordinary Sia edge cleanup, native proof.
v156parts=['v0.156-delta.part-0000', 'v0.156-delta.part-0001', 'v0.156-delta.part-0002', 'v0.156-delta.part-0003', 'v0.156-delta.part-0004', 'v0.156-delta.part-0005', 'v0.156-delta.part-0006', 'v0.156-delta.part-0007', 'v0.156-delta.part-0008', 'v0.156-delta.part-0009', 'v0.156-delta.part-0010', 'v0.156-delta.part-0011', 'v0.156-delta.part-0012', 'v0.156-delta.part-0013', 'v0.156-delta.part-0014', 'v0.156-delta.part-0015', 'v0.156-delta.part-0016', 'v0.156-delta.part-0017', 'v0.156-delta.part-0018', 'v0.156-delta.part-0019', 'v0.156-delta.part-0020', 'v0.156-delta.part-0021', 'v0.156-delta.part-0022', 'v0.156-delta.part-0023', 'v0.156-delta.part-0024', 'v0.156-delta.part-0025', 'v0.156-delta.part-0026', 'v0.156-delta.part-0027', 'v0.156-delta.part-0028', 'v0.156-delta.part-0029', 'v0.156-delta.part-0030', 'v0.156-delta.part-0031', 'v0.156-delta.part-0032', 'v0.156-delta.part-0033', 'v0.156-delta.part-0034', 'v0.156-delta.part-0035', 'v0.156-delta.part-0036', 'v0.156-delta.part-0037', 'v0.156-delta.part-0038', 'v0.156-delta.part-0039', 'v0.156-delta.part-0040', 'v0.156-delta.part-0041', 'v0.156-delta.part-0042']
v156delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v156parts)
assert len(v156delta)==3594708 and hashlib.sha256(v156delta).hexdigest()=='fcdd6fdbf5b16e5b1f298eb76747a3baba9aee24648e09fba1bf2a50f488a34f'
with zipfile.ZipFile(BytesIO(v156delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.156 source-confirmed edge cleanup and native proof.')

# v0.157: additional source-confirmed ordinary Sia edge cleanup, exact native proof.
v157parts=['v0.157-delta.part-0000', 'v0.157-delta.part-0001', 'v0.157-delta.part-0002', 'v0.157-delta.part-0003', 'v0.157-delta.part-0004', 'v0.157-delta.part-0005', 'v0.157-delta.part-0006', 'v0.157-delta.part-0007', 'v0.157-delta.part-0008', 'v0.157-delta.part-0009', 'v0.157-delta.part-0010', 'v0.157-delta.part-0011', 'v0.157-delta.part-0012', 'v0.157-delta.part-0013', 'v0.157-delta.part-0014', 'v0.157-delta.part-0015', 'v0.157-delta.part-0016', 'v0.157-delta.part-0017', 'v0.157-delta.part-0018', 'v0.157-delta.part-0019', 'v0.157-delta.part-0020', 'v0.157-delta.part-0021', 'v0.157-delta.part-0022', 'v0.157-delta.part-0023', 'v0.157-delta.part-0024', 'v0.157-delta.part-0025', 'v0.157-delta.part-0026', 'v0.157-delta.part-0027', 'v0.157-delta.part-0028', 'v0.157-delta.part-0029', 'v0.157-delta.part-0030', 'v0.157-delta.part-0031', 'v0.157-delta.part-0032', 'v0.157-delta.part-0033', 'v0.157-delta.part-0034', 'v0.157-delta.part-0035', 'v0.157-delta.part-0036', 'v0.157-delta.part-0037', 'v0.157-delta.part-0038', 'v0.157-delta.part-0039', 'v0.157-delta.part-0040', 'v0.157-delta.part-0041', 'v0.157-delta.part-0042', 'v0.157-delta.part-0043', 'v0.157-delta.part-0044', 'v0.157-delta.part-0045', 'v0.157-delta.part-0046', 'v0.157-delta.part-0047', 'v0.157-delta.part-0048', 'v0.157-delta.part-0049', 'v0.157-delta.part-0050', 'v0.157-delta.part-0051', 'v0.157-delta.part-0052', 'v0.157-delta.part-0053', 'v0.157-delta.part-0054', 'v0.157-delta.part-0055', 'v0.157-delta.part-0056', 'v0.157-delta.part-0057', 'v0.157-delta.part-0058', 'v0.157-delta.part-0059', 'v0.157-delta.part-0060', 'v0.157-delta.part-0061', 'v0.157-delta.part-0062', 'v0.157-delta.part-0063', 'v0.157-delta.part-0064', 'v0.157-delta.part-0065', 'v0.157-delta.part-0066', 'v0.157-delta.part-0067']
v157delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v157parts)
assert len(v157delta)==5670294 and hashlib.sha256(v157delta).hexdigest()=='7da8fe4f41dabb98e3439de3c9604dd60727d7cddb397239080291f81713ba93'
with zipfile.ZipFile(BytesIO(v157delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.157 additional source-confirmed edge cleanup and native proof.')

# v0.158: source-confirmed ordinary airborne pose order in three levels.
v158parts=['v0.158-delta.part-0000', 'v0.158-delta.part-0001', 'v0.158-delta.part-0002', 'v0.158-delta.part-0003', 'v0.158-delta.part-0004', 'v0.158-delta.part-0005', 'v0.158-delta.part-0006', 'v0.158-delta.part-0007', 'v0.158-delta.part-0008', 'v0.158-delta.part-0009', 'v0.158-delta.part-0010', 'v0.158-delta.part-0011', 'v0.158-delta.part-0012', 'v0.158-delta.part-0013', 'v0.158-delta.part-0014', 'v0.158-delta.part-0015', 'v0.158-delta.part-0016', 'v0.158-delta.part-0017', 'v0.158-delta.part-0018', 'v0.158-delta.part-0019', 'v0.158-delta.part-0020', 'v0.158-delta.part-0021', 'v0.158-delta.part-0022', 'v0.158-delta.part-0023', 'v0.158-delta.part-0024', 'v0.158-delta.part-0025', 'v0.158-delta.part-0026', 'v0.158-delta.part-0027', 'v0.158-delta.part-0028', 'v0.158-delta.part-0029', 'v0.158-delta.part-0030', 'v0.158-delta.part-0031', 'v0.158-delta.part-0032', 'v0.158-delta.part-0033', 'v0.158-delta.part-0034', 'v0.158-delta.part-0035', 'v0.158-delta.part-0036', 'v0.158-delta.part-0037', 'v0.158-delta.part-0038', 'v0.158-delta.part-0039', 'v0.158-delta.part-0040', 'v0.158-delta.part-0041', 'v0.158-delta.part-0042', 'v0.158-delta.part-0043', 'v0.158-delta.part-0044', 'v0.158-delta.part-0045', 'v0.158-delta.part-0046', 'v0.158-delta.part-0047', 'v0.158-delta.part-0048', 'v0.158-delta.part-0049', 'v0.158-delta.part-0050', 'v0.158-delta.part-0051', 'v0.158-delta.part-0052', 'v0.158-delta.part-0053', 'v0.158-delta.part-0054', 'v0.158-delta.part-0055', 'v0.158-delta.part-0056', 'v0.158-delta.part-0057', 'v0.158-delta.part-0058', 'v0.158-delta.part-0059', 'v0.158-delta.part-0060', 'v0.158-delta.part-0061', 'v0.158-delta.part-0062', 'v0.158-delta.part-0063', 'v0.158-delta.part-0064', 'v0.158-delta.part-0065', 'v0.158-delta.part-0066', 'v0.158-delta.part-0067', 'v0.158-delta.part-0068', 'v0.158-delta.part-0069', 'v0.158-delta.part-0070', 'v0.158-delta.part-0071', 'v0.158-delta.part-0072', 'v0.158-delta.part-0073', 'v0.158-delta.part-0074', 'v0.158-delta.part-0075', 'v0.158-delta.part-0076']
v158delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v158parts)
assert len(v158delta)==6385171 and hashlib.sha256(v158delta).hexdigest()=='9a67f070b17ed38002801136602be3df73d195b7c295b68b947ead14437b9334'
with zipfile.ZipFile(BytesIO(v158delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.158 original ordinary airborne pose order and native proof.')

# v0.159: original ground landing timing and compact native Marine placement.
v159parts=['v0.159-delta.part-0000', 'v0.159-delta.part-0001', 'v0.159-delta.part-0002', 'v0.159-delta.part-0003', 'v0.159-delta.part-0004', 'v0.159-delta.part-0005', 'v0.159-delta.part-0006', 'v0.159-delta.part-0007', 'v0.159-delta.part-0008', 'v0.159-delta.part-0009', 'v0.159-delta.part-0010', 'v0.159-delta.part-0011', 'v0.159-delta.part-0012', 'v0.159-delta.part-0013', 'v0.159-delta.part-0014', 'v0.159-delta.part-0015', 'v0.159-delta.part-0016', 'v0.159-delta.part-0017', 'v0.159-delta.part-0018', 'v0.159-delta.part-0019', 'v0.159-delta.part-0020', 'v0.159-delta.part-0021', 'v0.159-delta.part-0022', 'v0.159-delta.part-0023', 'v0.159-delta.part-0024', 'v0.159-delta.part-0025', 'v0.159-delta.part-0026', 'v0.159-delta.part-0027', 'v0.159-delta.part-0028', 'v0.159-delta.part-0029', 'v0.159-delta.part-0030', 'v0.159-delta.part-0031', 'v0.159-delta.part-0032', 'v0.159-delta.part-0033', 'v0.159-delta.part-0034', 'v0.159-delta.part-0035', 'v0.159-delta.part-0036', 'v0.159-delta.part-0037', 'v0.159-delta.part-0038', 'v0.159-delta.part-0039', 'v0.159-delta.part-0040', 'v0.159-delta.part-0041', 'v0.159-delta.part-0042', 'v0.159-delta.part-0043', 'v0.159-delta.part-0044', 'v0.159-delta.part-0045', 'v0.159-delta.part-0046', 'v0.159-delta.part-0047', 'v0.159-delta.part-0048', 'v0.159-delta.part-0049', 'v0.159-delta.part-0050', 'v0.159-delta.part-0051', 'v0.159-delta.part-0052', 'v0.159-delta.part-0053', 'v0.159-delta.part-0054', 'v0.159-delta.part-0055', 'v0.159-delta.part-0056', 'v0.159-delta.part-0057', 'v0.159-delta.part-0058', 'v0.159-delta.part-0059', 'v0.159-delta.part-0060', 'v0.159-delta.part-0061', 'v0.159-delta.part-0062', 'v0.159-delta.part-0063', 'v0.159-delta.part-0064', 'v0.159-delta.part-0065', 'v0.159-delta.part-0066', 'v0.159-delta.part-0067', 'v0.159-delta.part-0068', 'v0.159-delta.part-0069', 'v0.159-delta.part-0070', 'v0.159-delta.part-0071', 'v0.159-delta.part-0072', 'v0.159-delta.part-0073', 'v0.159-delta.part-0074', 'v0.159-delta.part-0075', 'v0.159-delta.part-0076', 'v0.159-delta.part-0077', 'v0.159-delta.part-0078', 'v0.159-delta.part-0079', 'v0.159-delta.part-0080', 'v0.159-delta.part-0081', 'v0.159-delta.part-0082', 'v0.159-delta.part-0083', 'v0.159-delta.part-0084', 'v0.159-delta.part-0085', 'v0.159-delta.part-0086', 'v0.159-delta.part-0087', 'v0.159-delta.part-0088', 'v0.159-delta.part-0089', 'v0.159-delta.part-0090', 'v0.159-delta.part-0091', 'v0.159-delta.part-0092', 'v0.159-delta.part-0093', 'v0.159-delta.part-0094', 'v0.159-delta.part-0095', 'v0.159-delta.part-0096', 'v0.159-delta.part-0097', 'v0.159-delta.part-0098', 'v0.159-delta.part-0099', 'v0.159-delta.part-0100', 'v0.159-delta.part-0101', 'v0.159-delta.part-0102', 'v0.159-delta.part-0103', 'v0.159-delta.part-0104', 'v0.159-delta.part-0105', 'v0.159-delta.part-0106', 'v0.159-delta.part-0107', 'v0.159-delta.part-0108', 'v0.159-delta.part-0109', 'v0.159-delta.part-0110', 'v0.159-delta.part-0111', 'v0.159-delta.part-0112', 'v0.159-delta.part-0113', 'v0.159-delta.part-0114', 'v0.159-delta.part-0115', 'v0.159-delta.part-0116', 'v0.159-delta.part-0117', 'v0.159-delta.part-0118', 'v0.159-delta.part-0119', 'v0.159-delta.part-0120', 'v0.159-delta.part-0121', 'v0.159-delta.part-0122', 'v0.159-delta.part-0123', 'v0.159-delta.part-0124', 'v0.159-delta.part-0125', 'v0.159-delta.part-0126', 'v0.159-delta.part-0127', 'v0.159-delta.part-0128', 'v0.159-delta.part-0129', 'v0.159-delta.part-0130', 'v0.159-delta.part-0131', 'v0.159-delta.part-0132', 'v0.159-delta.part-0133', 'v0.159-delta.part-0134', 'v0.159-delta.part-0135']
v159delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v159parts)
assert len(v159delta)==11358218 and hashlib.sha256(v159delta).hexdigest()=='8dc79fbab5638cf3bf7a2541513114d35fea2d27b48ca7cec01b043bca8f6824'
with zipfile.ZipFile(BytesIO(v159delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.159 original ground landing timing and actual native proof.')

# v0.160 original missing Marine wreck stairway and native proof.
v160parts=['v0.160-delta.part-0000', 'v0.160-delta.part-0001', 'v0.160-delta.part-0002', 'v0.160-delta.part-0003', 'v0.160-delta.part-0004', 'v0.160-delta.part-0005', 'v0.160-delta.part-0006', 'v0.160-delta.part-0007', 'v0.160-delta.part-0008', 'v0.160-delta.part-0009', 'v0.160-delta.part-0010', 'v0.160-delta.part-0011', 'v0.160-delta.part-0012', 'v0.160-delta.part-0013', 'v0.160-delta.part-0014', 'v0.160-delta.part-0015', 'v0.160-delta.part-0016', 'v0.160-delta.part-0017', 'v0.160-delta.part-0018', 'v0.160-delta.part-0019', 'v0.160-delta.part-0020']
v160delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v160parts)
assert len(v160delta)==1716403 and hashlib.sha256(v160delta).hexdigest()=='69fde3691a9d2607a3d3cd647ad79bf195d7a7a4c3eb03a8e3f5a1795428045e'
with zipfile.ZipFile(BytesIO(v160delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.160 original Marine wreck stairway and native proof.')

# v0.161 authentic source Marine pursuit movement and native proof.
v161parts=['v0.161-delta.part-0000', 'v0.161-delta.part-0001', 'v0.161-delta.part-0002', 'v0.161-delta.part-0003', 'v0.161-delta.part-0004', 'v0.161-delta.part-0005', 'v0.161-delta.part-0006', 'v0.161-delta.part-0007', 'v0.161-delta.part-0008', 'v0.161-delta.part-0009', 'v0.161-delta.part-0010', 'v0.161-delta.part-0011', 'v0.161-delta.part-0012', 'v0.161-delta.part-0013', 'v0.161-delta.part-0014', 'v0.161-delta.part-0015', 'v0.161-delta.part-0016', 'v0.161-delta.part-0017', 'v0.161-delta.part-0018', 'v0.161-delta.part-0019', 'v0.161-delta.part-0020', 'v0.161-delta.part-0021', 'v0.161-delta.part-0022', 'v0.161-delta.part-0023', 'v0.161-delta.part-0024', 'v0.161-delta.part-0025', 'v0.161-delta.part-0026', 'v0.161-delta.part-0027', 'v0.161-delta.part-0028', 'v0.161-delta.part-0029', 'v0.161-delta.part-0030', 'v0.161-delta.part-0031', 'v0.161-delta.part-0032', 'v0.161-delta.part-0033', 'v0.161-delta.part-0034', 'v0.161-delta.part-0035', 'v0.161-delta.part-0036', 'v0.161-delta.part-0037', 'v0.161-delta.part-0038', 'v0.161-delta.part-0039', 'v0.161-delta.part-0040', 'v0.161-delta.part-0041', 'v0.161-delta.part-0042', 'v0.161-delta.part-0043', 'v0.161-delta.part-0044', 'v0.161-delta.part-0045', 'v0.161-delta.part-0046', 'v0.161-delta.part-0047', 'v0.161-delta.part-0048', 'v0.161-delta.part-0049', 'v0.161-delta.part-0050', 'v0.161-delta.part-0051', 'v0.161-delta.part-0052', 'v0.161-delta.part-0053', 'v0.161-delta.part-0054', 'v0.161-delta.part-0055', 'v0.161-delta.part-0056', 'v0.161-delta.part-0057', 'v0.161-delta.part-0058', 'v0.161-delta.part-0059', 'v0.161-delta.part-0060', 'v0.161-delta.part-0061', 'v0.161-delta.part-0062', 'v0.161-delta.part-0063', 'v0.161-delta.part-0064', 'v0.161-delta.part-0065', 'v0.161-delta.part-0066', 'v0.161-delta.part-0067', 'v0.161-delta.part-0068', 'v0.161-delta.part-0069', 'v0.161-delta.part-0070', 'v0.161-delta.part-0071', 'v0.161-delta.part-0072', 'v0.161-delta.part-0073', 'v0.161-delta.part-0074', 'v0.161-delta.part-0075', 'v0.161-delta.part-0076', 'v0.161-delta.part-0077', 'v0.161-delta.part-0078', 'v0.161-delta.part-0079', 'v0.161-delta.part-0080']
v161delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v161parts)
assert len(v161delta)==6762966 and hashlib.sha256(v161delta).hexdigest()=='8468bcd34bc978fb21f4fdac7e5a8944e0733b78934b2e9159c40a754e76c201'
with zipfile.ZipFile(BytesIO(v161delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.161 authentic source Marine pursuit movement and native proof.')

# v0.162 corrected source Marine companion, complete exact native overlay.
v162parts=['v0.162-delta.part-0000', 'v0.162-delta.part-0001', 'v0.162-delta.part-0002', 'v0.162-delta.part-0003', 'v0.162-delta.part-0004', 'v0.162-delta.part-0005', 'v0.162-delta.part-0006', 'v0.162-delta.part-0007', 'v0.162-delta.part-0008', 'v0.162-delta.part-0009', 'v0.162-delta.part-0010', 'v0.162-delta.part-0011', 'v0.162-delta.part-0012', 'v0.162-delta.part-0013', 'v0.162-delta.part-0014', 'v0.162-delta.part-0015', 'v0.162-delta.part-0016', 'v0.162-delta.part-0017', 'v0.162-delta.part-0018', 'v0.162-delta.part-0019', 'v0.162-delta.part-0020', 'v0.162-delta.part-0021', 'v0.162-delta.part-0022', 'v0.162-delta.part-0023', 'v0.162-delta.part-0024', 'v0.162-delta.part-0025', 'v0.162-delta.part-0026', 'v0.162-delta.part-0027', 'v0.162-delta.part-0028', 'v0.162-delta.part-0029', 'v0.162-delta.part-0030', 'v0.162-delta.part-0031', 'v0.162-delta.part-0032', 'v0.162-delta.part-0033', 'v0.162-delta.part-0034', 'v0.162-delta.part-0035', 'v0.162-delta.part-0036', 'v0.162-delta.part-0037', 'v0.162-delta.part-0038', 'v0.162-delta.part-0039', 'v0.162-delta.part-0040', 'v0.162-delta.part-0041', 'v0.162-delta.part-0042', 'v0.162-delta.part-0043', 'v0.162-delta.part-0044', 'v0.162-delta.part-0045', 'v0.162-delta.part-0046', 'v0.162-delta.part-0047', 'v0.162-delta.part-0048', 'v0.162-delta.part-0049', 'v0.162-delta.part-0050', 'v0.162-delta.part-0051', 'v0.162-delta.part-0052', 'v0.162-delta.part-0053', 'v0.162-delta.part-0054', 'v0.162-delta.part-0055', 'v0.162-delta.part-0056', 'v0.162-delta.part-0057', 'v0.162-delta.part-0058', 'v0.162-delta.part-0059', 'v0.162-delta.part-0060', 'v0.162-delta.part-0061', 'v0.162-delta.part-0062', 'v0.162-delta.part-0063', 'v0.162-delta.part-0064', 'v0.162-delta.part-0065', 'v0.162-delta.part-0066', 'v0.162-delta.part-0067', 'v0.162-delta.part-0068', 'v0.162-delta.part-0069', 'v0.162-delta.part-0070', 'v0.162-delta.part-0071', 'v0.162-delta.part-0072', 'v0.162-delta.part-0073', 'v0.162-delta.part-0074', 'v0.162-delta.part-0075', 'v0.162-delta.part-0076', 'v0.162-delta.part-0077', 'v0.162-delta.part-0078', 'v0.162-delta.part-0079', 'v0.162-delta.part-0080', 'v0.162-delta.part-0081', 'v0.162-delta.part-0082', 'v0.162-delta.part-0083', 'v0.162-delta.part-0084', 'v0.162-delta.part-0085', 'v0.162-delta.part-0086', 'v0.162-delta.part-0087', 'v0.162-delta.part-0088', 'v0.162-delta.part-0089', 'v0.162-delta.part-0090', 'v0.162-delta.part-0091', 'v0.162-delta.part-0092', 'v0.162-delta.part-0093', 'v0.162-delta.part-0094', 'v0.162-delta.part-0095', 'v0.162-delta.part-0096', 'v0.162-delta.part-0097', 'v0.162-delta.part-0098', 'v0.162-delta.part-0099', 'v0.162-delta.part-0100', 'v0.162-delta.part-0101', 'v0.162-delta.part-0102', 'v0.162-delta.part-0103', 'v0.162-delta.part-0104', 'v0.162-delta.part-0105', 'v0.162-delta.part-0106', 'v0.162-delta.part-0107', 'v0.162-delta.part-0108', 'v0.162-delta.part-0109', 'v0.162-delta.part-0110', 'v0.162-delta.part-0111', 'v0.162-delta.part-0112', 'v0.162-delta.part-0113', 'v0.162-delta.part-0114', 'v0.162-delta.part-0115', 'v0.162-delta.part-0116', 'v0.162-delta.part-0117', 'v0.162-delta.part-0118', 'v0.162-delta.part-0119', 'v0.162-delta.part-0120', 'v0.162-delta.part-0121', 'v0.162-delta.part-0122', 'v0.162-delta.part-0123', 'v0.162-delta.part-0124', 'v0.162-delta.part-0125', 'v0.162-delta.part-0126', 'v0.162-delta.part-0127', 'v0.162-delta.part-0128', 'v0.162-delta.part-0129', 'v0.162-delta.part-0130', 'v0.162-delta.part-0131', 'v0.162-delta.part-0132', 'v0.162-delta.part-0133', 'v0.162-delta.part-0134', 'v0.162-delta.part-0135', 'v0.162-delta.part-0136', 'v0.162-delta.part-0137', 'v0.162-delta.part-0138', 'v0.162-delta.part-0139', 'v0.162-delta.part-0140', 'v0.162-delta.part-0141', 'v0.162-delta.part-0142', 'v0.162-delta.part-0143', 'v0.162-delta.part-0144', 'v0.162-delta.part-0145', 'v0.162-delta.part-0146', 'v0.162-delta.part-0147', 'v0.162-delta.part-0148', 'v0.162-delta.part-0149', 'v0.162-delta.part-0150', 'v0.162-delta.part-0151', 'v0.162-delta.part-0152', 'v0.162-delta.part-0153', 'v0.162-delta.part-0154', 'v0.162-delta.part-0155', 'v0.162-delta.part-0156', 'v0.162-delta.part-0157', 'v0.162-delta.part-0158', 'v0.162-delta.part-0159', 'v0.162-delta.part-0160', 'v0.162-delta.part-0161', 'v0.162-delta.part-0162', 'v0.162-delta.part-0163', 'v0.162-delta.part-0164', 'v0.162-delta.part-0165', 'v0.162-delta.part-0166', 'v0.162-delta.part-0167', 'v0.162-delta.part-0168', 'v0.162-delta.part-0169', 'v0.162-delta.part-0170', 'v0.162-delta.part-0171', 'v0.162-delta.part-0172', 'v0.162-delta.part-0173', 'v0.162-delta.part-0174', 'v0.162-delta.part-0175', 'v0.162-delta.part-0176', 'v0.162-delta.part-0177', 'v0.162-delta.part-0178', 'v0.162-delta.part-0179', 'v0.162-delta.part-0180', 'v0.162-delta.part-0181', 'v0.162-delta.part-0182', 'v0.162-delta.part-0183', 'v0.162-delta.part-0184', 'v0.162-delta.part-0185', 'v0.162-delta.part-0186', 'v0.162-delta.part-0187', 'v0.162-delta.part-0188', 'v0.162-delta.part-0189', 'v0.162-delta.part-0190', 'v0.162-delta.part-0191', 'v0.162-delta.part-0192', 'v0.162-delta.part-0193', 'v0.162-delta.part-0194', 'v0.162-delta.part-0195', 'v0.162-delta.part-0196', 'v0.162-delta.part-0197', 'v0.162-delta.part-0198', 'v0.162-delta.part-0199', 'v0.162-delta.part-0200', 'v0.162-delta.part-0201', 'v0.162-delta.part-0202', 'v0.162-delta.part-0203', 'v0.162-delta.part-0204', 'v0.162-delta.part-0205', 'v0.162-delta.part-0206']
v162delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v162parts)
assert len(v162delta)==17328606 and hashlib.sha256(v162delta).hexdigest()=='397dee4356358e463ae84cfaa52575662a7d4fe2f455d44c9caae0bfc04b39dc'
with zipfile.ZipFile(BytesIO(v162delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.162 original eight-phase Marine companion and exact native proof.')

# v0.162 strict source audit routing over final published v0.161.
v162audit=(base/'checkpoint'/'v0.162-source-audit.part-0000').read_bytes()
assert len(v162audit)==11693 and hashlib.sha256(v162audit).hexdigest()=='43f99456d312b2bdbc349b2b6bb752fc6e7e0b297c232f5f2d8e958b1c88e3e3'
with zipfile.ZipFile(BytesIO(v162audit)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.162 exact historical source audit routing.')

# v0.162 warm overlay exact source-mask regression, no gameplay changes.
v162warmparts=['v0.162-warm-overlay.part-0000', 'v0.162-warm-overlay.part-0001', 'v0.162-warm-overlay.part-0002']
v162warm=b''.join((base/'checkpoint'/name).read_bytes() for name in v162warmparts)
assert len(v162warm)==223467 and hashlib.sha256(v162warm).hexdigest()=='3fc08ce6eb045c0c12e719ce449036f74caa3fe8b3de8edbeaeda763ab5a0b95'
with zipfile.ZipFile(BytesIO(v162warm)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.162 two exact warm Marine companion overlays.')

# v0.162 retained legacy cloud and Continue audits, exact companion overlay routing.
v162legacy=(base/'checkpoint'/'v0.162-legacy-audit.part-0000').read_bytes()
assert len(v162legacy)==2412 and hashlib.sha256(v162legacy).hexdigest()=='3849b89a792ae32c73855e970b94d777899896729ff5c40d3c35caaf4601b5fc'
with zipfile.ZipFile(BytesIO(v162legacy)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.162 exact historical cloud/Continue source-mask routing.')


# v0.163 source Marine distant ridge, verified exact original bank separation.
v163parts=['v0.163-delta.part-0000', 'v0.163-delta.part-0001', 'v0.163-delta.part-0002', 'v0.163-delta.part-0003', 'v0.163-delta.part-0004', 'v0.163-delta.part-0005', 'v0.163-delta.part-0006', 'v0.163-delta.part-0007', 'v0.163-delta.part-0008', 'v0.163-delta.part-0009', 'v0.163-delta.part-0010', 'v0.163-delta.part-0011', 'v0.163-delta.part-0012', 'v0.163-delta.part-0013', 'v0.163-delta.part-0014', 'v0.163-delta.part-0015', 'v0.163-delta.part-0016', 'v0.163-delta.part-0017', 'v0.163-delta.part-0018', 'v0.163-delta.part-0019', 'v0.163-delta.part-0020', 'v0.163-delta.part-0021', 'v0.163-delta.part-0022', 'v0.163-delta.part-0023', 'v0.163-delta.part-0024', 'v0.163-delta.part-0025', 'v0.163-delta.part-0026', 'v0.163-delta.part-0027', 'v0.163-delta.part-0028', 'v0.163-delta.part-0029', 'v0.163-delta.part-0030', 'v0.163-delta.part-0031', 'v0.163-delta.part-0032', 'v0.163-delta.part-0033', 'v0.163-delta.part-0034', 'v0.163-delta.part-0035', 'v0.163-delta.part-0036', 'v0.163-delta.part-0037', 'v0.163-delta.part-0038', 'v0.163-delta.part-0039', 'v0.163-delta.part-0040', 'v0.163-delta.part-0041', 'v0.163-delta.part-0042', 'v0.163-delta.part-0043', 'v0.163-delta.part-0044', 'v0.163-delta.part-0045', 'v0.163-delta.part-0046', 'v0.163-delta.part-0047', 'v0.163-delta.part-0048', 'v0.163-delta.part-0049', 'v0.163-delta.part-0050', 'v0.163-delta.part-0051', 'v0.163-delta.part-0052', 'v0.163-delta.part-0053', 'v0.163-delta.part-0054', 'v0.163-delta.part-0055', 'v0.163-delta.part-0056', 'v0.163-delta.part-0057', 'v0.163-delta.part-0058', 'v0.163-delta.part-0059', 'v0.163-delta.part-0060', 'v0.163-delta.part-0061', 'v0.163-delta.part-0062', 'v0.163-delta.part-0063', 'v0.163-delta.part-0064', 'v0.163-delta.part-0065', 'v0.163-delta.part-0066', 'v0.163-delta.part-0067', 'v0.163-delta.part-0068', 'v0.163-delta.part-0069', 'v0.163-delta.part-0070', 'v0.163-delta.part-0071', 'v0.163-delta.part-0072', 'v0.163-delta.part-0073', 'v0.163-delta.part-0074', 'v0.163-delta.part-0075', 'v0.163-delta.part-0076', 'v0.163-delta.part-0077', 'v0.163-delta.part-0078', 'v0.163-delta.part-0079', 'v0.163-delta.part-0080', 'v0.163-delta.part-0081', 'v0.163-delta.part-0082', 'v0.163-delta.part-0083', 'v0.163-delta.part-0084', 'v0.163-delta.part-0085', 'v0.163-delta.part-0086', 'v0.163-delta.part-0087', 'v0.163-delta.part-0088', 'v0.163-delta.part-0089', 'v0.163-delta.part-0090', 'v0.163-delta.part-0091', 'v0.163-delta.part-0092', 'v0.163-delta.part-0093', 'v0.163-delta.part-0094', 'v0.163-delta.part-0095', 'v0.163-delta.part-0096', 'v0.163-delta.part-0097', 'v0.163-delta.part-0098', 'v0.163-delta.part-0099', 'v0.163-delta.part-0100', 'v0.163-delta.part-0101', 'v0.163-delta.part-0102', 'v0.163-delta.part-0103', 'v0.163-delta.part-0104', 'v0.163-delta.part-0105', 'v0.163-delta.part-0106', 'v0.163-delta.part-0107', 'v0.163-delta.part-0108', 'v0.163-delta.part-0109', 'v0.163-delta.part-0110', 'v0.163-delta.part-0111', 'v0.163-delta.part-0112', 'v0.163-delta.part-0113', 'v0.163-delta.part-0114', 'v0.163-delta.part-0115', 'v0.163-delta.part-0116', 'v0.163-delta.part-0117', 'v0.163-delta.part-0118', 'v0.163-delta.part-0119', 'v0.163-delta.part-0120', 'v0.163-delta.part-0121', 'v0.163-delta.part-0122', 'v0.163-delta.part-0123', 'v0.163-delta.part-0124', 'v0.163-delta.part-0125', 'v0.163-delta.part-0126', 'v0.163-delta.part-0127', 'v0.163-delta.part-0128', 'v0.163-delta.part-0129', 'v0.163-delta.part-0130', 'v0.163-delta.part-0131', 'v0.163-delta.part-0132', 'v0.163-delta.part-0133', 'v0.163-delta.part-0134', 'v0.163-delta.part-0135', 'v0.163-delta.part-0136', 'v0.163-delta.part-0137', 'v0.163-delta.part-0138', 'v0.163-delta.part-0139', 'v0.163-delta.part-0140', 'v0.163-delta.part-0141', 'v0.163-delta.part-0142', 'v0.163-delta.part-0143', 'v0.163-delta.part-0144', 'v0.163-delta.part-0145', 'v0.163-delta.part-0146', 'v0.163-delta.part-0147', 'v0.163-delta.part-0148', 'v0.163-delta.part-0149', 'v0.163-delta.part-0150', 'v0.163-delta.part-0151', 'v0.163-delta.part-0152']
v163delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v163parts)
assert len(v163delta)==12798205 and hashlib.sha256(v163delta).hexdigest()=='5377c600e231663c94848dadc2b0e5aecd1fc71e87a89b94f36cc787b2cbfabf'
with zipfile.ZipFile(BytesIO(v163delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.163 original Marine distant ridge and exact native proof.')

# v0.164 original source companion flight across all four levels.
v164parts=['v0.164-delta.part-0000', 'v0.164-delta.part-0001', 'v0.164-delta.part-0002', 'v0.164-delta.part-0003', 'v0.164-delta.part-0004', 'v0.164-delta.part-0005', 'v0.164-delta.part-0006', 'v0.164-delta.part-0007', 'v0.164-delta.part-0008', 'v0.164-delta.part-0009', 'v0.164-delta.part-0010', 'v0.164-delta.part-0011', 'v0.164-delta.part-0012', 'v0.164-delta.part-0013', 'v0.164-delta.part-0014', 'v0.164-delta.part-0015', 'v0.164-delta.part-0016', 'v0.164-delta.part-0017', 'v0.164-delta.part-0018', 'v0.164-delta.part-0019', 'v0.164-delta.part-0020', 'v0.164-delta.part-0021', 'v0.164-delta.part-0022', 'v0.164-delta.part-0023', 'v0.164-delta.part-0024', 'v0.164-delta.part-0025', 'v0.164-delta.part-0026', 'v0.164-delta.part-0027', 'v0.164-delta.part-0028', 'v0.164-delta.part-0029', 'v0.164-delta.part-0030', 'v0.164-delta.part-0031', 'v0.164-delta.part-0032', 'v0.164-delta.part-0033', 'v0.164-delta.part-0034', 'v0.164-delta.part-0035', 'v0.164-delta.part-0036', 'v0.164-delta.part-0037', 'v0.164-delta.part-0038']
v164delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v164parts)
assert len(v164delta)==39072704 and hashlib.sha256(v164delta).hexdigest()=='ed6131b21842e282d50149ee8bc4486f89332272588979044bb296a64c900f51'
with zipfile.ZipFile(BytesIO(v164delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.164 source companion motion across all four World 1 levels.')

# v0.164 final native timing optimization and fresh-chain QA provenance.
v164qa=(base/'checkpoint'/'v0.164-qa-final.zip').read_bytes()
assert len(v164qa)==52819 and hashlib.sha256(v164qa).hexdigest()=='04a05dbbb6ddb4d262569528c92d05ce1eb9d3a242a9151f20b0b0e85a57dd7a'
with zipfile.ZipFile(BytesIO(v164qa)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.164 unlocked-only companion timing and fresh isolated-chain QA provenance.')

# v0.165 verified Marine scenery, exact native source ship and tower duplicate correction.
v165parts=['v0.165-delta.part-0000', 'v0.165-delta.part-0001', 'v0.165-delta.part-0002', 'v0.165-delta.part-0003', 'v0.165-delta.part-0004', 'v0.165-delta.part-0005', 'v0.165-delta.part-0006', 'v0.165-delta.part-0007', 'v0.165-delta.part-0008', 'v0.165-delta.part-0009', 'v0.165-delta.part-0010', 'v0.165-delta.part-0011']
v165delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v165parts)
assert len(v165delta)==11308471 and hashlib.sha256(v165delta).hexdigest()=='8081b868d51fd4371fd2730310920e90e3a87f517eacaac707c8be9ae6588506'
with zipfile.ZipFile(BytesIO(v165delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.165 source Marine ship and tower-adjacent scenery.')

# v0.165 exact historical v164 Summit provenance routing.
v165qa=(base/'checkpoint'/'v0.165-qa-final.zip').read_bytes()
assert len(v165qa)==1911 and hashlib.sha256(v165qa).hexdigest()=='2504242355a2ad28d7c65042df731bfb4d80128273c771ca95ab46d57d46ffe6'
with zipfile.ZipFile(BytesIO(v165qa)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.165 exact prior optimized Summit timing audit routing.')

# v0.166 source Pirate Ships native opening and exact historical proof routing.
v166parts=['v0.166-delta.part-0000', 'v0.166-delta.part-0001', 'v0.166-delta.part-0002', 'v0.166-delta.part-0003']
v166delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v166parts)
assert len(v166delta)==3324547 and hashlib.sha256(v166delta).hexdigest()=='de7c27ab01644ea9d2964560aa923f8ce6efafa2e203a5b5efd6b9e1117fdbe4'
with zipfile.ZipFile(BytesIO(v166delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.166 source Pirate Ships native opening.')

# v0.166 source-fitted far camera correction and final native proof.
v166qa=(base/'checkpoint'/'v0.166-qa-final.zip').read_bytes()
assert len(v166qa)==600962 and hashlib.sha256(v166qa).hexdigest()=='cece808487d80fc1bad6a3b6373f981cbb7ec64017605bdfea85ab5416893e36'
with zipfile.ZipFile(BytesIO(v166qa)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.166 source-fitted parallax and exact final native proof.')

# v0.167 source galleon route; exact direct-addressed near span storage.
v167parts=['v0.167-route-delta.part-0000']
v167delta=b''.join((base/'checkpoint'/name).read_bytes() for name in v167parts)
assert len(v167delta)==906139 and hashlib.sha256(v167delta).hexdigest()=='6861825638603f4f91c0e74c113e19527790452f1fce828cf06bda2a6714d3d6'
with zipfile.ZipFile(BytesIO(v167delta)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.167 source galleon route and original near span packing.')

# v0.167 current independent controller proof hashes.
v167qa=(base/'checkpoint'/'v0.167-route-proof.zip').read_bytes()
assert len(v167qa)==4332 and hashlib.sha256(v167qa).hexdigest()=='be42d64a8aed5d1a92412dc10fa163baaa97c798cd289708c560c3207c97c952'
with zipfile.ZipFile(BytesIO(v167qa)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)

# v0.167 preserve original Boss non-inlined code and IWRAM BSS layout.
v167fix=(base/'checkpoint'/'v0.167-route-bossfix.zip').read_bytes()
assert len(v167fix)==31192 and hashlib.sha256(v167fix).hexdigest()=='2d8b0e27b2c0402a1573c47c957ef456db95a441e94d441fc534ebb83ef741b1'
with zipfile.ZipFile(BytesIO(v167fix)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)

# v0.168 lossless source intro word dictionary; original audio untouched.
v168=(base/'checkpoint'/'v0.168-intro-dictionary.zip').read_bytes()
assert len(v168)==15724 and hashlib.sha256(v168).hexdigest()=='30bd54b865f5b0b8c232818e7c7fea09e3913742c2fe97161a8d4ff44ab4b507'
with zipfile.ZipFile(BytesIO(v168)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
subprocess.run([sys.executable,str(base/'pack_intro_v168.py'),str(base)],cwd=base,check=True)
for name,h in [('frames-16384.bin','f4925cc44a4808a2f0129a0d24765612b39024fea5f8b104a4193b6e60f4cd21'),('offsets-16384.bin','32041bd43b6c5fb79941cff7c3877605fecf300568f9a700367fbe229c987ded'),('dict-16384.bin','7537cdf5893ceafaca3410bd7bec1fb398ffe2bc9cc125c210faa60c73bd49a9')]:
    assert hashlib.sha256((base/'cinematic/packed_v168'/name).read_bytes()).hexdigest()==h
print('Verified and restored v0.168 exact source intro dictionary; all 3226 visual records retained, audio unchanged.')

# v0.169 continuously scrollable Pirate Ships source crossing; source-only
# art, real sword hook/pull and fixed checkpoint; no audio changes.
v169parts=['v0.169-crossing-delta.part-0000']
v169=b''.join((base/'checkpoint'/name).read_bytes() for name in v169parts)
assert len(v169)==671268 and hashlib.sha256(v169).hexdigest()=='523ad6ee1058291d0e704e92ad895c9086b4b423280d50296854c89ef370ef0a'
with zipfile.ZipFile(BytesIO(v169)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.169 source crossing, 10 native hook/pull cells, and expanded sky.')

# v0.170 source long raft, actual lid/contact black pirate, fourth hull,
# fixed save and original source pickups; no audio changes.
v170parts=['v0.170-long-raft-delta.part-0000']
v170=b''.join((base/'checkpoint'/name).read_bytes() for name in v170parts)
assert len(v170)==571924 and hashlib.sha256(v170).hexdigest()=='4091a37e33ea17c783e51fa3989e30bde936565591643a10b45821672b12c9c8'
with zipfile.ZipFile(BytesIO(v170)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.170 source long raft, fourth hull and original sky extension.')

# v0.171 source fifth hull and five actual transient blue energy HUD cels.
v171parts=['v0.171-fifth-hull-delta.part-0000']
v171=b''.join((base/'checkpoint'/name).read_bytes() for name in v171parts)
assert len(v171)==242140 and hashlib.sha256(v171).hexdigest()=='3e41ee4b6c105c8876ca472291b521957b5f88f9b307b5f9ad5b8f67dbbb6a51'
with zipfile.ZipFile(BytesIO(v171)) as z:
    assert z.testzip() is None
    for member in z.infolist():
        assert (base/member.filename).resolve().is_relative_to(base),member.filename
    extract_checkpoint(z)
print('Verified and restored v0.171 source fifth hull, original blue energy HUD and exact sky extension.')
