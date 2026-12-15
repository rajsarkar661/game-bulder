import os,re,xml.etree.ElementTree as ET
from pathlib import Path
temp=Path(os.environ['RUNNER_TEMP'])
app=temp/'wrapper/android/app'
f=app/'build.gradle'
s=f.read_text()
for key,val in [('versionCode',(temp/'version-code').read_text()),('versionName','"'+(temp/'version-name').read_text()+'"')]:
    s,n=re.subn(r'(?m)^(\s*'+key+r'\s+)(?:=\s*)?.+$',lambda m:m[1]+val,s)
    if n!=1: raise SystemExit('Cannot set '+key)
f.write_text(s)
f=app/'src/main/res/values/strings.xml'
tree=ET.parse(f)
title=(temp/'title').read_text().replace(chr(92),chr(92)*2).replace('"',chr(92)+'"')
for node in tree.findall('string'):
    if node.get('name') in ('app_name','title_activity_main'):
        node.set('formatted','false')
        node.text='"'+title+'"'
tree.write(f,encoding='utf-8',xml_declaration=True)

import json
bg=json.loads(Path('app.json').read_text(encoding='utf-8-sig'))['backgroundColor']
(f.parent/'game_icon_bg.xml').write_text(f'<resources><color name="game_icon_bg">{bg}</color></resources>')
from pathlib import Path
import os
files=[Path('icon.png')] if Path('icon.png').is_file() else []
if not files:
    print('No PNG uploaded. Keeping default icon.')
    raise SystemExit(0)
from PIL import Image,ImageOps,ImageDraw,ImageChops
if len(files)!=1: raise SystemExit('Keep one PNG in the selected icon folder')
with Image.open(files[0],formats=['PNG']) as source:
    im=ImageOps.pad(source.convert('RGBA'),(1024,1024),color=bg)
res=Path(os.environ['RUNNER_TEMP'])/'wrapper/android/app/src/main/res'
for density,size in zip(['mdpi','hdpi','xhdpi','xxhdpi','xxxhdpi'],[48,72,96,144,192]):
    folder=res/('mipmap-'+density)
    folder.mkdir(exist_ok=True,parents=True)
    for old in folder.glob('ic_launcher*.webp'): old.unlink()
    icon=im.resize((size,size),Image.Resampling.LANCZOS)
    icon.save(folder/'ic_launcher.png')
    mask=Image.new('L',icon.size)
    ImageDraw.Draw(mask).ellipse((0,0,size-1,size-1),fill=255)
    icon.putalpha(ImageChops.multiply(icon.getchannel("A"),mask))
    icon.save(folder/'ic_launcher_round.png')
    canvas=Image.new('RGBA',(size*9//4,)*2)
    w=size*11//8
    canvas.paste(im.resize((w,w),Image.Resampling.LANCZOS),((canvas.width-w)//2,)*2)
    canvas.save(folder/'ic_launcher_foreground.png')
adaptive=res/'mipmap-anydpi-v26'
adaptive.mkdir(exist_ok=True)
for n in ('ic_launcher','ic_launcher_round'):
    (adaptive/(n+'.xml')).write_text('<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/game_icon_bg"/><foreground android:drawable="@mipmap/ic_launcher_foreground"/></adaptive-icon>')
