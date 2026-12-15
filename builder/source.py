import os, re, zipfile, json
from pathlib import Path
root=Path.cwd()/'game'
config=json.loads(Path('app.json').read_text(encoding='utf-8-sig'))
name,pkg,raw,version,bg=[config[k] for k in ('appName','packageId','versionCode','versionName','backgroundColor')]
if type(raw) is not int: raise SystemExit('versionCode must be an integer')
raw=str(raw)
temp=Path(os.environ['RUNNER_TEMP'])
if not re.fullmatch(r'[0-9]+(?:[.][0-9]+){0,3}(?:[-+][A-Za-z0-9.-]+)?',version): raise SystemExit('Invalid versionName')
if not re.fullmatch(r'#[a-fA-F0-9]{6}',bg): raise SystemExit('backgroundColor must be #RRGGBB')
def check(ok, msg):
    if not ok: raise SystemExit(msg)
check(name and name.isprintable(), 'Check appName')
check(re.fullmatch(r'[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+',pkg), 'Check packageId')
check(re.fullmatch(r'[1-9][0-9]{0,9}',raw) and int(raw)<=2100000000,'Use an integer from 1 to 2100000000 in versionCode')
code=int(raw)
(temp/'title').write_text(name)
(temp/'version-name').write_text(version)
archives = [p for p in root.iterdir() if p.is_file() and p.suffix.lower()=='.zip']
check(len(archives)<=1, 'Keep only one ZIP in game/')
if archives:
    root = temp/'source'
    with zipfile.ZipFile(archives[0]) as z:
        check(sum(i.file_size for i in z.infolist()) < 2000000000,'ZIP too large')
        z.extractall(root)
for file in ('package.json','index.html'):
    hits = [p.parent for p in root.rglob(file) if not set(p.relative_to(root).parts) & {'.git','.github','node_modules','__MACOSX','android'}]
    if hits: break
check(hits, 'Missing package.json or index.html')
src = min(hits,key=lambda p:len(p.parts))
if not archives:
    import shutil
    shutil.copytree(src,temp/'source',ignore=shutil.ignore_patterns('node_modules','.git'))
    src=temp/'source'
check('\n' not in str(src) and '\r' not in str(src),'Invalid path')
(temp/'project-path').write_text(str(src))
wrapper = temp/'wrapper'
wrapper.mkdir()
(wrapper/'capacitor.config.json').write_text(json.dumps(dict(appId=pkg,appName='GameApp',webDir='www',backgroundColor=bg,android=dict(backgroundColor=bg))))
(temp/'version-code').write_text(str(code))
