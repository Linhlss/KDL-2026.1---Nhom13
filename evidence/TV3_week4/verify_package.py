"""Write/check hashes for the curated TV3 delivery, without staging local duplicates.

Checks artifact identity, local documentation links, SQL/QA boundaries and the
measured benchmark files. Does not confer independent reviewer acceptance.
"""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import unquote, urlparse
from zipfile import ZipFile
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
MANIFEST=ROOT/'handoff/TV3_FINAL/artifact_manifest.json'
ROOTS=('evidence/TV3_week4','reports/week4','handoff/TV3_FINAL')
FIXED=('README.md','docs/07_runbook.md','tests/README.md','tests/tv3_week4_checks.py',
       'reports/TV3_week4_summary.md','reports/TV3_week4_benchmark.md','reports/TV3_week4_TV4_model_review.md',
       'sql/08_dashboard_reference.sql','diagrams/TV3_week4_render_manifest.json')
EXTENSIONS={'.py','.mjs','.md','.json','.csv','.txt','.log','.sql','.patch','.drawio','.svg','.png','.pptx','.docx'}


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def require(ok,message):
    if not ok:raise ValueError(message)


def selected():
    files={ROOT/p for p in FIXED}
    files.add(ROOT/'handoff/TV3_FINAL/.gitattributes')
    for folder in ROOTS:
        files.update(p for p in (ROOT/folder).rglob('*') if p.is_file() and p.suffix in EXTENSIONS and '__pycache__' not in p.parts)
    for name in ('06_architecture_components','06_etl_data_flow','09_dw_physical_overall'):
        files.update(ROOT/'diagrams'/(name+ext) for ext in ('.drawio','.svg','.png'))
    files.discard(MANIFEST)
    require(all(' 2.' not in p.name and '.qa' not in p.parts and not p.name.startswith('.env') for p in files),'Unexpected local/private file')
    return sorted(files)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-manifest',action='store_true')
    parser.add_argument('--stage-list',type=Path,help='write a NUL-delimited exact path list; does not run git add')
    args=parser.parse_args()
    if args.write_manifest:
        artifacts=[dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha(p)) for p in selected()]
        meta=dict(schema='tv3.week4.delivery.v1',prepared_at=datetime.now(UTC).isoformat(),
                  state='TV3_TECHNICAL_DELIVERY_REVIEW',artifacts=artifacts,
                  pending=['TV4 actual DAX on current D1-D3','TV5 independent SQL-DAX and benchmark','Recipient full Parquet replay','TV1 demo/freeze'])
        MANIFEST.write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    meta=json.loads(MANIFEST.read_text())
    paths=[ROOT/a['path'] for a in meta['artifacts']]
    for a,p in zip(meta['artifacts'],paths):
        require(p.is_file() and p.stat().st_size==a['bytes'] and sha(p)==a['sha256'],'Artifact changed/missing: '+a['path'])
        require(a['bytes']<50_000_000,'Unexpected large file: '+a['path'])
        if p.suffix=='.md':
            for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
                target=target.strip('<>').split('#',1)[0]
                if target and not urlparse(target).scheme:
                    require((p.parent/unquote(target)).exists(),'Broken local link in '+a['path']+': '+target)
    ref=read_csv(ROOT/'reports/week4/sql_dax_reference.csv')
    require(len(ref)==283 and Counter(r['status'] for r in ref)=={'PENDING_TV4':280,'SQL_ONLY':3},'Current report acceptance was changed')
    observed=read_csv(ROOT/'reports/week4/historical_tv4_mvp/comparison.csv')
    require(len(observed)==30 and all(r['status']=='PASS' for r in observed),'Historical MVP evidence differs')
    bench=ROOT/'reports/week4/benchmark_runs/TV3_20261206_delivery'
    receipt=json.loads((bench/'benchmark_manifest.json').read_text())
    require(receipt['status']=='PASS' and not receipt['remaining_benchmark_indexes'],'Benchmark not finished/clean')
    require(all(receipt[k] for k in ('b1_equal','B2-SEP_equal','B2-EMP_equal')),'Benchmark results differ')
    measured=read_csv(bench/'benchmark_results.csv')
    require(len(measured)==18,'Benchmark needs eighteen measured executions')
    for r in measured:
        plan=json.loads((bench/r['explain_file']).read_text())['plan']
        require(float(r['execution_ms'])==plan['Execution Time'],'CSV/EXPLAIN time differs')
    drawings=json.loads((ROOT/'diagrams/TV3_week4_render_manifest.json').read_text())
    for r in drawings['diagrams']:
        require(not r['text_overflow'] and r['png_density']==200,'Diagram quality failed')
        for ext in ('drawio','svg','png'):
            require(sha(ROOT/'diagrams'/(r['name']+'.'+ext))==r[ext+'_sha256'],'Diagram export differs')
    with ZipFile(ROOT/'handoff/TV3_FINAL/TV3_ETL_DW_week4.pptx') as z:
        slides=[n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)]
        require(len(slides)==8,'Expected eight slides')
        for n in range(1,9):
            text=' '.join(ET.fromstring(z.read(f'ppt/notesSlides/notesSlide{n}.xml')).itertext())
            require('Notes' in text and 'Sources' in text,'Missing speaker notes/sources')
    if args.stage_list:
        args.stage_list.parent.mkdir(parents=True,exist_ok=True)
        args.stage_list.write_bytes(b'\0'.join(str(p.relative_to(ROOT)).encode() for p in paths+[MANIFEST])+b'\0')
    print('PASS',len(paths),'artifact hashes, local links, SQL states, benchmark plans, drawing exports and eight slide notes')


if __name__=='__main__':main()
