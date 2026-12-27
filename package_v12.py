from PIL import Image,ImageDraw
from pathlib import Path
import zipfile,hashlib
p=Path('qa');names=[('cliffhigh-branch','Down to the skull shelf'),('cliffhigh-skull3','Third skull'),('cliffhigh-gem19','Gem 19 / bird island'),('cliffhigh-return-ladder','Return to the bridge'),('cliffhigh-upper','Tall ladder / upper plateau'),('cliffhigh-guard','Mace opponent defeated'),('cliffhigh-water','Alternative Water cast'),('cliffhigh-gem20','Gem 20 / cliff lip')]
out=Image.new('RGB',(960,4*348),'#182c3f');d=ImageDraw.Draw(out)
for i,(n,title) in enumerate(names):
 im=Image.open(p/(n+'.png')).convert('RGB').resize((480,320),0);x=i%2*480;y=i//2*348;out.paste(im,(x,y));d.text((x+10,y+325),title,fill='white')
out.save('Lady-Sia-2-v0.12-native-screens.png')
with zipfile.ZipFile('Lady-Sia-2-v0.12-ROM.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for src,dst in [('lady-sia-2-pilot.gba','Lady-Sia-2-v0.12.gba'),('qa/cliffhigh-20-gems.srm','Lady-Sia-2-v0.12.srm'),('README.md','README.md'),('qa/v12-release-summary.txt','QA-summary.txt')]:z.write(src,dst)
with zipfile.ZipFile('Lady-Sia-2-GBA-v0.12.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(Path('.').rglob('*')):
  if not f.is_file() or any(x in {'build','__pycache__'} for x in f.parts) or f.suffix in {'.zip','.mp4','.pcm'} or f.name=='frames.npy':continue
  if f.name.startswith('source-') and f.suffix=='.png' and 'cliffhigh-frames' in f.parts:continue
  z.write(f,f.as_posix())
for n in ['Lady-Sia-2-v0.12-ROM.zip','Lady-Sia-2-GBA-v0.12.zip']:
 p=Path(n);z=zipfile.ZipFile(p);assert z.testzip() is None
 print(n,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
