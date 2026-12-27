from pathlib import Path
import zipfile,hashlib
# Lightweight actual ROM, earned clear and optional practice saves.
compact='Lady-Sia-2-v0.27-Level-1-ROM.zip'
with zipfile.ZipFile(compact,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for src,dst in [
 ('lady-sia-2-pilot.gba','Lady-Sia-2-v0.27.gba'),
 ('qa/level1-chain-cleared.srm','Lady-Sia-2-v0.27.srm'),
 ('qa/level1-cleared.srm','Saves/Source-like-22-gems.srm'),
 ('qa/level1-skipped-gem.srm','Saves/Optional-gem-skipped.srm'),
 ('qa/fixtures/finalcliff-21-gems.srm','Saves/Before-final-route.srm'),
 ('README.md','README.md'),('qa/v27-release-summary.txt','QA-summary.txt'),
 ('LADY-SIA-2-ROADMAP.md','LADY-SIA-2-ROADMAP.md'),('LEVEL-1-FINAL-AUDIT.md','LEVEL-1-FINAL-AUDIT.md')]:
  z.write(src,dst)
source='Lady-Sia-2-GBA-v0.27-Level-1-Complete.zip'
with zipfile.ZipFile(source,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(Path('.').rglob('*')):
  if not f.is_file() or any(x in {'build','__pycache__','chain-evidence-preopt'} for x in f.parts) or f.suffix in {'.zip','.mp4','.pcm','.raw'} or f.name in {'frames.npy','allframes.npy'}:continue
  if (f.name.startswith('source-') or f.name.startswith('guard-')) and f.suffix=='.png' and any(x.endswith('-frames') for x in f.parts):continue
  if f.parent.name=='qa' and (f.name.startswith(('edge-sheet-','detail-edge-','v17-edge-review-','v17-dialog-','source-hud','v17-after-detail','detail-ui-and-sia')) or f.name=='source-tutorial-check.png' or f.name.startswith(('guard-source-study','guard-ready-source','source-skull-study'))):continue
  if f.parent.name=='qa' and (f.name in {'terrain-source-audit-v16.png','terrain-top-source-v16.png','terrain-top-mask-test.png','terrain-root-mask-test.png','terrain-source-comparison-v16.png','animation-source-v16.png','animation-detail-v16.png','v16-land-detail.png'} or f.name.startswith('v16-hit-')):continue
  if f.parent.name=="letters" and not (f.name.endswith("-before.png") or f.name=="report.json"):continue
  z.write(f,f.as_posix())
for n in [compact,source]:
 p=Path(n);z=zipfile.ZipFile(p);assert z.testzip() is None
 print(n,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
