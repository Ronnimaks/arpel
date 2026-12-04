"""Import approved MP4 scene files. Missing files keep the still-image fallback."""
from pathlib import Path
from datetime import datetime
import json, shutil

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / 'ВИДЕО_ОТ_МАКСИМА'
dest = ROOT / 'site/assets/video'
manifest_file = ROOT / 'site/assets/media-manifest.js'
keys = ('hero','installation','warehouse','automation')
incoming = []
for key in keys:
    for suffix in ('','-desktop'):
        path = source / (key + suffix + '.mp4')
        if path.is_file():
            with path.open('rb') as f: header = f.read(64)
            if b'ftyp' not in header: raise SystemExit(f'Not an MP4 container: {path.name}')
            incoming.append(path)
if not incoming:
    print('No MP4 files supplied. Still-image fallback remains active.')
    raise SystemExit(0)
backup = ROOT / 'BACKUPS' / ('media-' + datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
backup.mkdir(parents=True)
shutil.copy2(manifest_file, backup / manifest_file.name)
dest.mkdir(parents=True,exist_ok=True)
for path in incoming:
    target = dest / path.name
    if target.exists(): shutil.copy2(target,backup / target.name)
    shutil.copy2(path,target)
manifest = {}
for key in keys:
    if (dest / (key+'.mp4')).is_file():
        item={'mobile':'assets/video/'+key+'.mp4'}
        if (dest/(key+'-desktop.mp4')).is_file(): item['desktop']='assets/video/'+key+'-desktop.mp4'
        manifest[key]=item
manifest_file.write_text('window.ARPEL_MEDIA = '+json.dumps(manifest,indent=2)+';\n',encoding='utf-8')
print('Imported:', ', '.join(p.name for p in incoming))
print('Active scenes:', ', '.join(manifest))
print('Backup:',backup)
