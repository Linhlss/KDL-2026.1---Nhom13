"""Check the actual handoff artifacts, cross-version evidence and local links."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote
import zipfile
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
TEXT_SUFFIXES={'.csv','.dax','.drawio','.json','.log','.md','.mjs','.py','.sha256','.sql','.svg','.txt'}

def read(path):
    return json.loads((ROOT/path).read_text(encoding='utf-8'))

def sha(path):
    data=path.read_bytes()
    # The published text receipts use LF, including on Git checkouts that use CRLF.
    if path.suffix.lower() in TEXT_SUFFIXES:
        data=data.replace(b'\r\n',b'\n')
    return hashlib.sha256(data).hexdigest()

def main():
    if not __debug__:
        raise SystemExit('Run the release verifier without Python optimization.')
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--write-checksums',action='store_true');p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    d=read('reports/week5/final_data.json');ev=d['evidence_directory'];package=ROOT/'handoff/TV3_WEEK5'
    assert d['status']=='TV3_TECHNICAL_REVIEW' and not d['runtime_dax_rerun']
    assert all(v.startswith('PENDING') for v in d['external_gates'].values())
    replay=read(ev+'/replay_manifest.json');tech=read(ev+'/technical_manifest.json')
    assert replay['status']=='PASS_TV3_CLEAN_REPLAY' and len(replay['steps'])==4 and not any(s['exit_code'] for s in replay['steps'])
    assert tech['status']=='PASS_TECHNICAL_DELIVERY' and not tech.get('resumed_from')
    assert len(tech['steps'])==10 and not any(s['exit_code'] for s in tech['steps'])
    for item in read(ev+'/publication_receipt.json')['files']:
        assert sha(ROOT/item['published'])==item['published_sha256'],item['published']
    for path,expected in read(ev+'/baseline/baseline_manifest.json')['code_sha256'].items():assert sha(ROOT/path)==expected,path
    assert sha(package/'workforce_g5_aggregate.dump')==d['dump_sha256']
    assert sha(package/'workforce_g5_schema.sql')==d['schema_sha256']
    for key in ('aggregate_restore','schema_restore'):assert read(ev+'/handoff_check.json')[key].startswith('EXACT')
    assert read(ev+'/p1_regression.json')['checks']==10 and read(ev+'/p1_regression.json')['status']=='PASS'
    ref=read('reports/week5/sql_dax_manifest.json');assert ref['status_counts']=={'PENDING_TV4':329,'SQL_ONLY':3}
    with (ROOT/'reports/week5/sql_dax_reference.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
    assert len(rows)==332 and {r['data_version'] for r in rows}=={'G5:'+d['dump_sha256']}
    reused=read('reports/week5/v18_comparison.json');assert reused['matched']==34 and not reused['runtime_dax_rerun']
    assert reused['actual_operator']=='NOT_RECORDED_IN_SOURCE_JSON' and reused['independent_tv5_acceptance']=='PENDING_TV5'
    with (ROOT/'reports/week5/sql_dax_final.csv').open(encoding='utf-8',newline='') as f:reused_rows=list(csv.DictReader(f))
    assert Counter(r['status'] for r in reused_rows)=={'SQL_MATCHES_RECORDED_V18':34}
    query=read('reports/week5/dax_queries/manifest.json');assert query['status']=='GENERATED_NOT_EXECUTED'
    assert sorted(r['cases'] for r in query['files'])==[109,220]
    for row in query['files']:assert sha(ROOT/'reports/week5/dax_queries'/row['file'])==row['sha256']
    b=read(d['benchmark_directory']+'/benchmark_manifest.json');assert b['status']=='PASS' and not b['remaining_benchmark_indexes']
    assert d['benchmark']==b['summary'] and b['b1_equal'] and b['B2-SEP_equal'] and b['B2-EMP_equal']
    diagrams=read('diagrams/TV3_week5_render_manifest.json');assert len(diagrams['diagrams'])==3
    for row in diagrams['diagrams']:
        assert not row['text_overflow'] and row['png_density']==200
        for ext in ('drawio','svg','png'):assert sha(ROOT/'diagrams'/(row['name']+'.'+ext))==row[ext+'_sha256']
    assert diagrams['diagrams'][-1]['foreign_key_edges']==35
    ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
    with zipfile.ZipFile(package/'TV3_ETL_DW_week5.pptx') as z:
        slides=sorted(n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n));assert len(slides)==8
        tables=[]
        for n in slides:
            xml=ET.fromstring(z.read(n));tables.append(len(xml.findall('.//a:tbl',ns)))
        assert tables==[0,0,1,1,1,1,1,1]
        for i in range(1,9):
            xml=ET.fromstring(z.read(f'ppt/notesSlides/notesSlide{i}.xml'));texts=[t.text for t in xml.findall('.//a:t',ns)]
            assert 'Notes' in texts and 'Sources' in texts and xml.findall('.//a:buChar',ns),i
    with zipfile.ZipFile(package/'TV3_C06_C07_week5.docx') as z:
        xml=z.read('word/document.xml');assert 'C06'.encode() in xml and 'C07'.encode() in xml
        assert b'w:hyperlink' in xml and b'w:tbl' in xml
    paths=[]
    for directory in ['evidence/TV3_week5','reports/week5','handoff/TV3_WEEK5']:
        paths.extend(f for f in (ROOT/directory).rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.name!='SHA256SUMS.txt')
    paths.extend((ROOT/'diagrams').glob('TV3_week5*'))
    paths.extend(ROOT/x for x in ['docs/TV3_week5_runbook.md','reports/TV3_week5_benchmark.md','tests/tv3_week5_checks.py','sql/tests/13_tv3_week5_g5.sql'])
    paths=sorted(set(paths),key=lambda f:f.relative_to(ROOT).as_posix());assert all(f.is_file() for f in paths)
    bad=[]
    for f in paths:
        if f.suffix in ('.md','.py','.mjs','.json','.csv','.log','.sql','.dax','.txt'):
            text=f.read_text(encoding='utf-8')
            assert str(Path.home())+'/' not in text,str(f.relative_to(ROOT))
            if f.suffix=='.md':
                for target in re.findall(r'\]\(([^)]+)\)',text):
                    target=target.strip('<>').split('#')[0]
                    if not target or ':' in target or target.startswith('$'):continue
                    resolved=(f.parent/unquote(target)).resolve()
                    bootstrap=a.write_checksums and resolved==package/'SHA256SUMS.txt'
                    if not resolved.exists() and not bootstrap:bad.append((str(f.relative_to(ROOT)),target))
    assert not bad,bad
    checkfile=package/'SHA256SUMS.txt'
    expected=''.join(sha(f)+'  '+f.relative_to(ROOT).as_posix()+'\n' for f in paths)
    if a.write_checksums:checkfile.write_text(expected,encoding='utf-8',newline='\n')
    else:assert checkfile.read_text(encoding='utf-8')==expected,'Release file changed after checksums'
    result=dict(status='PASS',files=len(paths),clean_replay=True,office_slides=8,native_tables=6,notes_with_sources=8,
        schema_tables=23,schema_views=1,foreign_keys=35,dump_sha256=d['dump_sha256'],external_gates=d['external_gates'],checksums_sha256=sha(checkfile))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2)+'\n');print(result)

if __name__=='__main__':main()
