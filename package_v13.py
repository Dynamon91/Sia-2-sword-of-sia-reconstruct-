from PIL import Image,ImageDraw
from pathlib import Path
import zipfile,hashlib
p=Path('qa');names=[('finalcliff-live-wallguard','Right ledge guard + source white particle'),('finalcliff-left-lip','Upper left cliff lip'),('finalcliff-gem21','Gem 21 / upper platform'),('finalcliff-sack-phase-55','Actual source hanging weights'),('finalcliff-sack-pass-2','Timed bridge crossing'),('finalcliff-sack-contact','Deliberate contact / damage test'),('finalcliff-slope','Slope and fleeing birds'),('finalcliff-cold','Cold reload: 21 gems, four skulls')]
out=Image.new('RGB',(960,4*348),'#182c3f');d=ImageDraw.Draw(out)
for i,(n,title) in enumerate(names):
 im=Image.open(p/(n+'.png')).convert('RGB').resize((480,320),0);x=i%2*480;y=i//2*348;out.paste(im,(x,y));d.text((x+10,y+325),title,fill='white')
out.save('Lady-Sia-2-v0.13-native-screens.png')
with zipfile.ZipFile('Lady-Sia-2-v0.13-ROM.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for src,dst in [('lady-sia-2-pilot.gba','Lady-Sia-2-v0.13.gba'),('qa/finalcliff-21-gems.srm','Lady-Sia-2-v0.13.srm'),('README.md','README.md'),('qa/v13-release-summary.txt','QA-summary.txt')]:z.write(src,dst)
with zipfile.ZipFile('Lady-Sia-2-GBA-v0.13.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(Path('.').rglob('*')):
  if not f.is_file() or any(x in {'build','__pycache__'} for x in f.parts) or f.suffix in {'.zip','.mp4','.pcm'} or f.name=='frames.npy':continue
  if (f.name.startswith('source-') or f.name.startswith('guard-')) and f.suffix=='.png' and ('cliffhigh-frames' in f.parts or 'finalcliff-frames' in f.parts):continue
  z.write(f,f.as_posix())
for n in ['Lady-Sia-2-v0.13-ROM.zip','Lady-Sia-2-GBA-v0.13.zip']:
 p=Path(n);z=zipfile.ZipFile(p);assert z.testzip() is None
 print(n,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
