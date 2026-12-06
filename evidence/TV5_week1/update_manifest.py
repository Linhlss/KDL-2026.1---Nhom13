"""Refresh hashes for the committed TV5 package after verification/snapshot refresh."""
import csv
import hashlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
MANIFEST=ROOT/'evidence/TV5_week1/release_manifest.csv'
paths=set()
if MANIFEST.is_file():
    with MANIFEST.open() as stream:
        paths.update(row['path'] for row in csv.DictReader(stream) if not row['path'].startswith('outputs/') and (ROOT/row['path']).is_file())
for folder in ('evidence/TV5_week1','dashboard_tv5'):
    paths.update(str(p.relative_to(ROOT)) for p in (ROOT/folder).rglob('*') if p.is_file() and not any(part in p.parts for part in ('.git','.openai','__pycache__','node_modules')) and p.suffix!='.pyc')
paths.add('README.md')
paths.add('reports/TV5_week1_technical_review.md')
paths.discard(str(MANIFEST.relative_to(ROOT)))
paths={name for name in paths if not any(part in Path(name).parts for part in ('.git','.openai','__pycache__','node_modules'))}
rows=[]
for name in sorted(paths):
    file=ROOT/name
    rows.append(dict(path=name,size_bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
with MANIFEST.open('w',newline='',encoding='utf-8') as stream:
    writer=csv.DictWriter(stream,fieldnames=['path','size_bytes','sha256'],lineterminator='\n')
    writer.writeheader();writer.writerows(rows)
print(f'Manifest: {len(rows)} files; raw, temporary exports and self-hash excluded.')
