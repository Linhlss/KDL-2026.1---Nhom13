"""Validate the published TV3 section; never turn pending human acceptance into PASS."""
import argparse
import csv
import hashlib
import json
import re
import zipfile
from pathlib import Path
from urllib.parse import unquote
from datetime import datetime
from zoneinfo import ZoneInfo
from lxml import etree as ET
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'handoff/TV3_G5_SLIDES'
EVIDENCE_REPORT = ROOT / 'reports/TV3_G5_20261216'
REPORT = ROOT / 'reports/TV3_review_20261217'
REPORT.mkdir(parents=True, exist_ok=True)
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main'}
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: json.loads(p.read_text())
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--write-manifest', action='store_true', help='Explicitly create/update release checksums')
args = parser.parse_args()
data = read(OUT / 'slide_content.json')
evidence = read(EVIDENCE_REPORT / 'technical_evidence.json')
old = read(ROOT / 'evidence/TV3_week5/run_20261213/technical_manifest.json')
final_data = read(ROOT / 'reports/week5/final_data.json')
assert [s['id'] for s in data['slides']] == list(range(45, 70))
assert sum(s['seconds'] for s in data['slides']) == 480
assert [s['id'] for s in data['slides'] if s['primary']] == [45, 48, 50, 55, 59, 63, 66]
assert evidence['status'] == 'PASS'
assert evidence['live_business'] == evidence['restored_current_g5']
assert len(evidence['live_business']) == 8
assert evidence['current_g5_dump_sha256'] == sha(ROOT / 'handoff/G5_REPORT/workforce_g5_extensions.dump')
assert evidence['tv3_dump_sha256'] == sha(ROOT / 'handoff/TV3_WEEK5/workforce_g5_aggregate.dump')
assert len(evidence['source_files']) == 15
assert sum(x['row_count'] for x in evidence['source_files']) == 11436134
assert sum(x['rows'] for x in evidence['ods_pay_states']) == 2271969
assert evidence['agency_af_april']['headcount'] == 170447
assert evidence['employment_sample']['source_row_ordinal'] == 26
assert evidence['event_sample']['effective_month_key'] == 202307
for layer in evidence['april_layers']:
    assert len({layer[k] for k in ('source_rows', 'staging_rows', 'ods_rows', 'fact_rows')}) == 1
for path, digest in old['code_sha256'].items():
    assert sha(ROOT / path) == digest, f'Historical ETL/SQL evidence invalidated: {path}'
assert final_data['sql_reference_status_counts'] == {'PENDING_TV4': 329, 'SQL_ONLY': 3}
assert evidence['demo_machine'] == 'PENDING_GROUP_SELECTION'
assert evidence['independent_tv5'] == 'PENDING_TV5'
assert evidence['powerbi_live_refresh'] == 'PENDING_TV4'

pptx = OUT / 'TV3_G5_C06_C07_P1_45_69.pptx'
native_tables = 0
source_links = 0
with zipfile.ZipFile(pptx) as z:
    slide_paths = sorted((n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml', n)),
                         key=lambda n: int(re.search(r'slide(\d+)', n)[1]))
    assert len(slide_paths) == 25
    size = ET.fromstring(z.read('ppt/presentation.xml')).find('p:sldSz', NS)
    assert (size.get('cx'), size.get('cy')) == ('12192000', '6858000')
    for index, (s, path) in enumerate(zip(data['slides'], slide_paths), 1):
        xml = ET.fromstring(z.read(path))
        texts = xml.xpath('//a:t/text()', namespaces=NS)
        assert s['title'] in texts, f'Missing title {s["id"]}'
        assert any(t.startswith(str(s['id'])) for t in texts)
        assert not xml.xpath('//p:pic', namespaces=NS), 'Technical deck must remain editable'
        tables = xml.xpath('//a:tbl', namespaces=NS)
        native_tables += len(tables)
        if s['kind'] in ('table', 'reconcile', 'receipts', 'benchmark', 'sql', 'restore'):
            assert tables, f'Expected native table {s["id"]}'
        if s['kind'] in ('flow', 'lineage', 'trace', 'architecture', 'bi_route', 'jobs', 'restore', 'physical'):
            assert len(xml.xpath('//p:cxnSp', namespaces=NS)) >= 2
        flat = '\n'.join(texts)
        if s['id'] == 45:
            for expected in ('dw.fact_employment_snapshot', 'mart.workforce_monthly', '170.447', 'Mart tổng hợp theo tháng và cơ quan'):
                assert expected in flat, expected
            assert 'đi xuyên các tầng' not in flat
        if s['id'] == 51:
            for expected in ('dw.dim_month', 'dw.dim_agency', 'dw.dim_action_category',
                             'dw.fact_employment_snapshot', 'dw.fact_accessions', 'dw.fact_separations'):
                assert expected in flat, expected
            relation_names = xml.xpath('//p:cxnSp/p:nvCxnSpPr/p:cNvPr/@name', namespaces=NS)
            assert len([n for n in relation_names if n.startswith('FK relationship ')]) == 8
        if s['id'] == 59:
            name_by_id = dict(zip(xml.xpath('//p:cNvPr/@id', namespaces=NS), xml.xpath('//p:cNvPr/@name', namespaces=NS)))
            endpoints = []
            for cx in xml.xpath('//p:cxnSp', namespaces=NS):
                st = cx.xpath('.//a:stCxn/@id', namespaces=NS)
                end = cx.xpath('.//a:endCxn/@id', namespaces=NS)
                if st and end: endpoints.append((name_by_id.get(st[0]), name_by_id.get(end[0])))
            assert ('Job J02', 'Job J03') in endpoints and ('Job J05', 'Job J06') in endpoints
            assert 'J03–J05' in flat and 'trước commit' in flat
        if s['id'] == 63:
            assert "count='1'" in flat and 'count_value=1' in flat and 'snapshot_month_key=202504' in flat
            assert all(n in flat for n in ('120', '94', '410', 'Số nhóm Mart'))
        if s['id'] == 66:
            rels = ET.fromstring(z.read(f'ppt/slides/_rels/slide{index}.xml.rels'))
            targets = {r.get('Id'):r.get('Target') for r in rels}
            clicks = xml.xpath('//a:hlinkClick/@r:id', namespaces={**NS, 'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'})
            active_links = [targets[rid] for rid in clicks]
            for receipt in s['receipts']:
                actual = read(ROOT / receipt['path'])
                assert actual['status'] == receipt['status']
                assert any(link.endswith(receipt['path']) for link in active_links), 'Receipt is not clickable'
                local = datetime.fromisoformat(actual['started_at']).astimezone(ZoneInfo('Asia/Ho_Chi_Minh'))
                assert local.strftime('%d/%m/%Y, %H:%M:%S') in flat
            assert 'APPLIED' in flat and 'NO_NEW_MONTH' in flat and '2.224.444 người' in flat
        if s['id'] == 69:
            assert all(value in flat for value in ('07/2025', '07/2023', '132 lượt', 'Chờ TV4', 'SQL'))
        note = ET.fromstring(z.read(f'ppt/notesSlides/notesSlide{index}.xml'))
        note_text = '\n'.join(note.xpath('//a:t/text()', namespaces=NS))
        assert 'Notes' in note_text and 'Sources' in note_text and s['cue'] in note_text
        for source in s['sources']:
            assert (ROOT / source).is_file(), f'Missing source {source}'
            assert source in note_text, f'Missing source link in notes {s["id"]}'
            source_links += 1
        if s['issue']:
            assert s['issue'] in texts
    assert native_tables == 18

pdf = OUT / 'TV3_G5_C06_C07_P1_45_69.pdf'
reader = PdfReader(pdf)
assert len(reader.pages) == 25
for s, page in zip(data['slides'], reader.pages):
    extracted = ''.join(page.extract_text().split())
    assert ''.join(s['title'].split()) in extracted, f'PDF title missing {s["id"]}'
    if s['id'] == 66:
        urls = [a.get_object().get('/A', {}).get('/URI', '') for a in page.get('/Annots', [])]
        assert all(any(url.endswith(r['path']) for url in urls) for r in s['receipts']), 'PDF receipt links missing'
docx = OUT / 'TV3_C06_C07_G5_20261216.docx'
with zipfile.ZipFile(docx) as z:
    text = ''.join(ET.fromstring(z.read('word/document.xml')).itertext())
    for expected in ('00c4c6e', '25 slide', '480', 'CREATE SCHEMA', 'PENDING', '2.254.844'):
        assert expected in text, f'Word content missing {expected}'
    relations = z.read('word/_rels/document.xml.rels').decode()
    assert 'tv3/week5-delivery' not in relations

coverage = list(csv.DictReader((OUT / 'slide_coverage.csv').open(encoding='utf-8-sig')))
assert [int(x['slide_id']) for x in coverage] == list(range(45, 70))
gates = list(csv.DictReader((OUT / 'recipient_acceptance.csv').open(encoding='utf-8-sig')))
assert len(gates) == 11 and all(x['status'] == 'PENDING' and not x['actual'] for x in gates)
rehearsals = list(csv.DictReader((OUT / 'rehearsal_actuals.csv').open(encoding='utf-8-sig')))
assert len(rehearsals) == 14 and all(x['status'] == 'NOT_RUN' and not x['actual_seconds'] for x in rehearsals)
for document in [OUT / 'README.md', OUT / 'speaker_script_8min.md', ROOT / 'docs/TV3_g5_demo_runbook.md']:
    for link in re.findall(r'\]\(([^)]+)\)', document.read_text()):
        if not link.startswith(('http:', 'https:', '#')):
            target = document.parent / unquote(link.split('#')[0])
            generating = args.write_manifest and target in (OUT/'release_manifest.json', OUT/'SHA256SUMS')
            assert target.exists() or generating, f'Broken link {link}'
runbook = (ROOT / 'docs/TV3_g5_demo_runbook.md').read_text()
assert 'CREATE SCHEMA dw; CREATE SCHEMA mart;' in runbook
assert '55413' in runbook and '5432' in runbook

validation = dict(status='PASS_TV3_DELIVERY_PACKAGE', slide_count=25, native_table_count=native_tables,
    editable_diagrams=True, notes_and_sources_slides=25, checked_source_links=source_links,
    pdf_pages=25, pptx_sha256=sha(pptx), pdf_sha256=sha(pdf), docx_sha256=sha(docx),
    speech_target_seconds=480, rehearsals_completed=0, old_etl_sql_hashes_unchanged=len(old['code_sha256']),
    current_g5_business_tables_restored_and_equal=8, independent_tv5='PENDING', live_powerbi_refresh='PENDING',
    demo_machine='PENDING', common_integration='PENDING', freeze='PENDING',
    claim_boundary='Package/data checks; not native Windows PowerPoint/Power BI execution or independent acceptance')
validation_path = REPORT / 'delivery_validation.json'
content = json.dumps(validation, ensure_ascii=False, indent=2)+'\n'
if args.write_manifest:
    validation_path.write_text(content)
else:
    assert validation_path.read_text() == content, 'Validation changed; review before --write-manifest'

paths = [p for directory in (OUT, REPORT, EVIDENCE_REPORT, ROOT/'evidence/TV3_g5_slides') for p in directory.rglob('*')
         if p.is_file() and '__pycache__' not in p.parts and p.name not in ('release_manifest.json', 'SHA256SUMS')]
paths += [ROOT/'docs/TV3_g5_demo_runbook.md', ROOT/'handoff/G5_REPORT/README.md', ROOT/'handoff/G5_SLIDES/README.md',
          ROOT/'handoff/G5_SLIDES/Template_A_Nhom13.pptx', ROOT/'handoff/G5_SLIDES/Ke_hoach_110_slide.md',
          ROOT/'handoff/G5_REPORT/workforce_g5_extensions.dump', ROOT/'reports/week5/final_data.json',
          ROOT/'bi/powerbi/g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip']
paths += list((ROOT/'bi/powerbi/g5/postgresql/workforce_mvp_g3_d1.SemanticModel/definition/tables').glob('*.tmdl'))
inventory = {str(p.relative_to(ROOT)): sha(p) for p in sorted(set(paths))}
manifest = dict(version='20261217', base_main_commit=data['main_commit'], reviewed_commit='7de9272fae5a42e57a9635cb550954d7d696f090',
    review_url='https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/76#issuecomment-7800348527',status='TV3_CONTENT_READY_EXTERNAL_ACCEPTANCE_PENDING',
    slide_ids=[45, 69], template='handoff/G5_SLIDES/Template_A_Nhom13.pptx',
    template_usage='Edited exact 25-slide reviewed PPTX, retaining Template A masters/layouts',
    model='bi/powerbi/g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip',
    model_server='127.0.0.1:55413', model_database='workforce_g5_extensions',
    historical_full_replay_date='13/12/2026', current_g5_restore_date='16/12/2026',
    speech_target_seconds=480, actual_rehearsals=0, external_acceptance='PENDING', files_sha256=inventory)
manifest_path = OUT/'release_manifest.json'
checksum_path = OUT/'SHA256SUMS'
manifest_text = json.dumps(manifest, ensure_ascii=False, indent=2)+'\n'
if args.write_manifest:
    manifest_path.write_text(manifest_text)
else:
    assert manifest_path.read_text() == manifest_text, 'Release files changed; review before --write-manifest'
checksums = dict(inventory)
checksums[str(manifest_path.relative_to(ROOT))] = sha(manifest_path)
checksum_text = ''.join(f'{digest}  {path}\n' for path, digest in sorted(checksums.items()))
if args.write_manifest:
    checksum_path.write_text(checksum_text)
else:
    assert checksum_path.read_text() == checksum_text
print(json.dumps(validation, ensure_ascii=False))
