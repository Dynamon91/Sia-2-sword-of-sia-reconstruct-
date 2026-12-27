from PIL import Image,ImageDraw
from pathlib import Path
import zipfile,hashlib
p=Path('qa')
names=[('intro-prologue','Actual supplied intro'),('finish-tan-boar-1','Final terrace / defeated tan boars'),('finish-tree-clear-1','Independently animated source tree'),('finish-gem22','Gem 22 on the lower route'),('finish-sign','Original source exit sign'),('finish-final-guard-live','Last floating island encounter'),('finish-victory','Source victory pose'),('finish-results','Calculated result: 22 gems / score 48'),('variant-results','Alternate route: 21 gems / own rating'),('finish-chain-results','Linked New Game campaign: clear')]
out=Image.new('RGB',(960,5*348),'#182c3f');d=ImageDraw.Draw(out)
for i,(n,title) in enumerate(names):
 im=Image.open(p/(n+'.png')).convert('RGB').resize((480,320),0);x=i%2*480;y=i//2*348;out.paste(im,(x,y));d.text((x+10,y+325),title,fill='white')
out.save('Lady-Sia-2-v0.14-Level1-screens.png')
with zipfile.ZipFile('Lady-Sia-2-v0.14-Level1-ROM.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for src,dst in [
 ('lady-sia-2-pilot.gba','Lady-Sia-2-v0.14.gba'),
 ('qa/level1-chain-cleared.srm','Lady-Sia-2-v0.14.srm'),
 ('qa/level1-cleared.srm','Saves/Source-like-22-gems.srm'),
 ('qa/level1-skipped-gem.srm','Saves/Optional-gem-skipped.srm'),
 ('qa/fixtures/finalcliff-21-gems.srm','Saves/Before-final-route.srm'),
 ('README.md','README.md'),('qa/v14-release-summary.txt','QA-summary.txt')]:
  z.write(src,dst)
with zipfile.ZipFile('Lady-Sia-2-GBA-v0.14-Level1.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(Path('.').rglob('*')):
  if not f.is_file() or any(x in {'build','__pycache__','chain-evidence-preopt'} for x in f.parts) or f.suffix in {'.zip','.mp4','.pcm','.raw'} or f.name in {'frames.npy','allframes.npy'}:continue
  if (f.name.startswith('source-') or f.name.startswith('guard-')) and f.suffix=='.png' and any(x.endswith('-frames') for x in f.parts):continue
  z.write(f,f.as_posix())
for n in ['Lady-Sia-2-v0.14-Level1-ROM.zip','Lady-Sia-2-GBA-v0.14-Level1.zip']:
 p=Path(n);z=zipfile.ZipFile(p);assert z.testzip() is None
 print(n,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
