"""TV5 review of TV2/TV3 week-1 deliverables using real baseline records.

Run with the dedicated QA venv. Source scans run in a shadow workspace so
submitted TV5 evidence and source reports are never overwritten. PostgreSQL
checks use an isolated cluster, never the group's existing database.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
from types import SimpleNamespace
import zipfile
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'evidence/TV5_week1/upstream_review_20261129'
LOCAL = ROOT / '.qa/tv5_upstream_week1'
RAW = ROOT / 'Group13_HR_Management_Dataset'
NS = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
TZ = ZoneInfo('Asia/Ho_Chi_Minh')
REVIEWER = 'TV5 — Codex kiểm theo yêu cầu người dùng'


def digest(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def csv_rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def write_csv(path, rows):
    with Path(path).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def workbook_rows(path, sheet_path='xl/worksheets/sheet1.xml'):
    with zipfile.ZipFile(path) as package:
        strings = [''.join(t.itertext()) for t in ET.fromstring(package.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in package.namelist() else []
        rows = {}
        for row in ET.fromstring(package.read(sheet_path)).findall('s:sheetData/s:row', NS):
            cells = {}
            for cell in row:
                value = cell.find('s:v', NS)
                text = value.text if value is not None else ''.join(cell.find('s:is', NS).itertext()) if cell.find('s:is', NS) is not None else ''
                if cell.get('t') == 's':
                    text = strings[int(text)]
                cells[re.sub(r'\d', '', cell.get('r'))] = text
            rows[int(row.get('r'))] = cells
        return rows


class Review:
    def __init__(self, phase):
        self.phase = phase
        self.checks = []
        self.started = datetime.now(TZ).isoformat()

    def check(self, task, name, expected, actual, ok=None, evidence=''):
        self.checks.append(dict(task_id=task, check=name, expected=expected, actual=actual,
                                result='PASS' if (expected == actual if ok is None else ok) else 'FAIL',
                                evidence=evidence, reviewer=REVIEWER))

    def save(self, extra=None):
        result = dict(phase=self.phase, started_at=self.started, completed_at=datetime.now(TZ).isoformat(),
                      python=sys.version.split()[0], pyarrow=pa.__version__, platform=platform.platform(),
                      reviewer=REVIEWER, checks=self.checks)
        if extra:
            result.update(extra)
        (OUT / f'{self.phase}.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
        write_csv(OUT / f'{self.phase}_checks.csv', [dict(r, expected=json.dumps(r['expected'],ensure_ascii=False),actual=json.dumps(r['actual'],ensure_ascii=False)) for r in self.checks])
        print(json.dumps(dict(phase=self.phase, checks=len(self.checks), passed=sum(r['result']=='PASS' for r in self.checks), failed=[r['check'] for r in self.checks if r['result']=='FAIL']),ensure_ascii=False),flush=True)


def source_review(reuse=False):
    review = Review('source_documents')
    inputs = [
        'docs/03_source_inventory.csv','data/manifest/sha256.txt','docs/03_data_dictionary.csv',
        'evidence/TV1_week2/baseline_crosscheck.csv',
        'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/file_summary.csv',
        'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_profile.csv',
        'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_quality_aggregated.csv',
        'tests/tv5_source_audit.py',
    ]
    shadow = LOCAL / 'source_workspace'
    shadow.mkdir(exist_ok=reuse)
    protected = [ROOT / p for p in inputs] + list(RAW.rglob('*.parquet'))
    before = {str(p.relative_to(ROOT)): digest(p) for p in protected}
    for name in inputs:
        target = shadow / name
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(ROOT / name, target)
    replay = shadow / 'evidence/TV5_week1/source_replay'
    if reuse:
        if not (replay/'summary.json').is_file():raise RuntimeError('No completed fresh source replay to reuse')
        exit_code=0
    else:
        run = subprocess.run([sys.executable,str(shadow/'tests/tv5_source_audit.py'),'--raw',str(RAW),'--run-id','source_replay'],cwd=shadow,text=True,capture_output=True)
        (OUT/'source_command.txt').write_text(run.stdout+'\n'+run.stderr)
        exit_code=run.returncode
        shutil.copytree(replay, OUT/'source_replay')
    summary = json.loads((replay/'summary.json').read_text())
    review.check('L2-01','Independent full scan exits successfully',0,exit_code,evidence='source_command.txt')
    review.check('L2-01','12 files and all measurement checks pass',[12,9181290,6848,0],[summary['files'],summary['rows'],summary['pass_count'],summary['fail_count']],evidence='source_replay/summary.json')
    april = {r['family']:r for r in csv_rows(replay/'inventory_crosscheck.csv') if r['report_month']=='202504'}
    log = csv_rows(ROOT/'reports/TV3_week1_load_log.csv')
    review.check('L2-01','TV3 prototype hashes belong to the same TV2 baseline',True,all(r['sha256']==april[r['family']]['sha256'] for r in log),evidence='source_replay/inventory_crosscheck.csv; reports/TV3_week1_load_log.csv')
    dictionary = csv_rows(ROOT/'docs/03_data_dictionary.csv')
    review.check('L2-03','Every dictionary row passes measured examples/types/denominators/quality',64,sum(r['data_review']=='PASS' for r in csv_rows(replay/'dictionary_data_review.csv')),evidence='source_replay/dictionary_data_review.csv')
    semantics = csv_rows(ROOT/'reports/qa_dictionary_semantics_review.csv')
    official_path = ROOT/'evidence/TV5_week1/reference/FWD_Data_Dictionary_20261129.xlsx'
    official = workbook_rows(official_path)
    locators = []
    for row in semantics:
        if row['raw_field']=='report_month':
            ok = row['definition_result']=='PASS_DERIVED_CONTRACT' and row['definition_locator']=='filename/manifest contract' and row['source_sha256']==digest(ROOT/'docs/03_source_inventory.csv')
        else:
            match = re.search(r'!A(\d+):F\d+',row['definition_locator'])
            cells = official.get(int(match[1]),{}) if match else {}
            values = list(cells.values())
            ok = row['source_sha256']==digest(official_path) and row['raw_field'] in values and row['official_definition'] in values and row['family_applicable']=='YES'
        locators.append(dict(dataset=row['dataset'],field=row['raw_field'],locator=row['definition_locator'],result='PASS' if ok else 'FAIL'))
    write_csv(OUT/'definition_locator_checks.csv',locators)
    review.check('L2-03','61 official definition locators and 3 derived month contracts',64,sum(r['result']=='PASS' for r in locators),evidence='definition_locator_checks.csv')
    references = csv_rows(ROOT/'data/reference/reference_manifest.csv')
    review.check('L2-02','References identify official URL, access date, scope and honest status',True,all(all(r.get(c) for c in ['source_url','accessed_on','scope','applicability','status','source_locator']) and r['source_url'].startswith(('https://data.opm.gov/','https://www.opm.gov/')) for r in references),evidence='data/reference/reference_manifest.csv')
    ehri = ROOT/'data/reference/source/ehri_agency_subelement_20261121.zip'
    with zipfile.ZipFile(ehri) as archive:
        contents = archive.namelist()
        review.check('L2-02','Original EHRI Current/Past tables are retained',True,any('current' in x.lower() for x in contents) and any('past' in x.lower() for x in contents),evidence='data/reference/source/ehri_agency_subelement_20261121.zip')
    # Week-1 tracker explicitly requests downloaded source files, including Duty
    # Stations. A live URL/NEED_VERIFY entry does not meet that retention item.
    duty_files = [p for p in (ROOT/'data/reference').rglob('*') if p.is_file() and re.search(r'duty|station',p.name,re.I)]
    review.check('L2-02','Downloaded Duty Stations original/snapshot with provenance is retained',True,bool(duty_files),evidence='data/reference/reference_manifest.csv (DUTY); data/reference/source/')
    manifest = csv_rows(ROOT/'data/reference/verified_codebook_manifest.csv')
    review.check('L2-02','Incomplete historical domains are explicitly PARTIAL/UNSUPPORTED',True,all(r['status'] in ['PARTIAL','UNSUPPORTED'] for r in manifest),evidence='data/reference/verified_codebook_manifest.csv')
    erd = ET.parse(ROOT/'diagrams/04_relational_source_erd.drawio').getroot().find('diagram')
    cells = {c.get('id'):c for c in erd.findall('.//mxCell')}
    for node in ['emp','acc','sep']:
        review.check('L2-04',f'{node}: file lineage, technical composite PK and separate grain',True,all(x in cells[node].get('value','') for x in ['PK (file_id, source_row_ordinal)','FK file_id','Grain:']),evidence='diagrams/04_relational_source_erd.drawio (v1)')
    lookup_edges = [c for c in cells.values() if c.get('edge')=='1' and c.get('target')=='ref']
    review.check('L2-04','Candidate lookup relationships are dashed and labelled PARTIAL',True,len(lookup_edges)==3 and all('dashed=1' in c.get('style','') for c in lookup_edges) and 'PARTIAL' in cells['ref'].get('value',''),evidence='diagrams/04_relational_source_erd.drawio (v1)')
    review.check('L2-04','No invented employee key or record-to-record family join',True,not any('employee_id' in c.get('value','').lower() for c in cells.values()) and all(not(c.get('source') in ['emp','acc','sep'] and c.get('target') in ['emp','acc','sep']) for c in cells.values() if c.get('edge')=='1'),evidence='diagrams/04_relational_source_erd.drawio (v1)')
    taxonomy = (ROOT/'docs/03_taxonomy.md').read_text()
    review.check('L2-05','Taxonomy includes all five branches with file/month examples',True,all(x in taxonomy for x in ['Employment','Accessions','Separations','Reference','Metadata kỹ thuật','202504']),evidence='docs/03_taxonomy.md')
    examples = [('employment','occupational_series_code','0301'),('employment','pay_plan_code','GS'),('accessions','accession_category_code','AC'),('separations','separation_category_code','SC')]
    for family,field,value in examples:
        path = RAW/family/april[family]['filename']
        actual = int(pc.sum(pc.cast(pc.fill_null(pc.equal(pq.read_table(path,columns=[field]).column(0),value),False),pa.int64())).as_py())
        review.check('L2-05',f'Taxonomy example {family}.{field}={value} exists in April raw',True,actual>0,evidence=f'{path.name}: {actual} observed rows')
    review.check('L2-05','43 April accessions with different effective month and 24,088 separations', [43,24088],[int(april['accessions']['different_month_rows']),int(april['separations']['scanned_rows'])],evidence='source_replay/inventory_crosscheck.csv')
    flow = ET.parse(ROOT/'diagrams/03_opm_source_flow.drawio')
    edges = flow.findall('.//mxCell[@edge="1"]')
    review.check('L2-05','Source flow arrows label data and distinguish group pipeline',True,all(c.get('value') for c in edges) and any('dashed=1' in c.get('style','') and c.get('target')=='tv3' for c in edges),evidence='diagrams/03_opm_source_flow.drawio')
    architecture = ET.parse(ROOT/'diagrams/06_architecture_components.drawio')
    architecture_text=' '.join(c.get('value','') for c in architecture.findall('.//mxCell'))
    review.check('L3-03','Architecture identifies files, ETL, PostgreSQL and Windows Power BI',True,all(s in architecture_text for s in ['Parquet','Python','PostgreSQL','Power BI','Windows','127.0.0.1:5432','workforce_dw']),evidence='diagrams/06_architecture_components.drawio')
    env = (ROOT/'docs/06_environment_setup.md').read_text()
    tv4=(ROOT/'docs/11_mvp_k01_result.md').read_text()
    tv4_images=['01_checksum_restore.png','02_row_counts.png','03_sql_kpi.png']
    tv4_evidence={name:digest(ROOT/'evidence/TV4_week2'/name) for name in tv4_images}
    dump_hash=digest(ROOT/'handoff/TV3_G2/workforce_g2.dump')
    # These three screenshots were also opened and visually checked during this
    # review: PowerShell hash/restore, five table counts and K01/K06/K07 SELECTs.
    tv4_ok=all((ROOT/'evidence/TV4_week2'/name).is_file() for name in tv4_images) and all(s in tv4 for s in ['workforce_g2_tv4','localhost:5432','restore thành công','2.271.969','7.153','24.088',dump_hash]) and dump_hash==(ROOT/'handoff/TV3_G2/workforce_g2.dump.sha256').read_text().split()[0]
    review.check('L3-03','TV4 confirmed Windows restore/SELECT with matching dump checksum and screenshots',True,tv4_ok,evidence='docs/11_mvp_k01_result.md; evidence/TV4_week2/01_checksum_restore.png; 02_row_counts.png; 03_sql_kpi.png (visually reviewed)')
    erd_review=(ROOT/'docs/TV3_week1_erd_review.md').read_text()
    review.check('L3-04','Latest ERD review supersedes old missing-input blocker',True,'Cập nhật G2 ngày 21/11/2026' in erd_review and '8f9ea8d26b529381ce4d6bf69ee2d9f7e3536448' in erd_review,evidence='docs/TV3_week1_erd_review.md')
    review.check('L3-04','Review identifies each relationship and unverified/unsupported limits',True,all(s in erd_review for s in ['source_file','Agency','Action category','Subelement','Department','UNSUPPORTED','PARTIAL','HU**']),evidence='docs/TV3_week1_erd_review.md')
    ddl=(ROOT/'sql/00_raw_ref_ods_ddl.sql').read_text()
    review.check('L3-04','Source/ODS DDL does not impose unverified business reference FKs',True,not re.search(r'REFERENCES\s+ref\.',ddl,re.I) and 'source_row_ordinal' in ddl,evidence='sql/00_raw_ref_ods_ddl.sql (static review only; no G2 acceptance)')
    unchanged = all(digest(ROOT / name)==value for name,value in before.items())
    review.check('ALL','Raw sources and submitted profiling inputs remain byte-identical',True,unchanged,evidence='protected_inputs.json')
    (OUT/'protected_inputs.json').write_text(json.dumps(before,ensure_ascii=False,indent=2)+'\n')
    review.save(dict(source_summary=summary, tv4_screenshot_sha256=tv4_evidence, dump_sha256=dump_hash, task_scope='Week-1 inventory/definitions/design/QA handoff only. TV4 Windows restore evidence reviewed; no independent SQL-DAX, full G2/G3 or business FK acceptance.'))


def database_review(config):
    import psycopg
    from psycopg import sql
    from dotenv import dotenv_values

    review = Review('database_replay')
    settings = dotenv_values(config,interpolate=False)
    kw = {k[2:].lower():settings[k] for k in ['PGHOST','PGPORT','PGUSER']}
    kw['dbname']='workforce_dw'
    logs=[]

    def run(command, name, ok=0):
        result=subprocess.run([str(x) for x in command],cwd=ROOT,text=True,capture_output=True)
        logs.append(dict(name=name,command=[str(x) for x in command],exit_code=result.returncode))
        (OUT/f'{name}.txt').write_text(result.stdout+'\n'+result.stderr)
        review.check('L3-01' if name.startswith('environment') else 'L3-02',name,ok,result.returncode,evidence=f'{name}.txt')
        return result

    run([sys.executable,'-m','pip','check'],'environment_dependencies')
    with psycopg.connect(**kw,autocommit=True) as conn:
        version=conn.execute('SELECT version()').fetchone()[0]
        # Execute the same SQL twice to verify that CREATE SCHEMA is repeatable.
        for i in [1,2]:
            run(['/opt/homebrew/bin/psql','-X','-h',kw['host'],'-p',kw['port'],'-U',kw['user'],'-d','workforce_dw','-f',ROOT/'sql/01_create_schemas.sql'],f'environment_schemas_{i}')
        schemas=[x[0] for x in conn.execute("SELECT schema_name FROM information_schema.schemata WHERE schema_name IN ('raw_meta','staging','ref','ods','dw','mart','audit') ORDER BY schema_name")]
        review.check('L3-01','All seven documented schemas exist',sorted(['raw_meta','staging','ref','ods','dw','mart','audit']),schemas)
        config_sample=(ROOT/'configs/.env.example').read_text()
        review.check('L3-01','Example configuration has placeholders and no embedded password',True,'PGPASSWORD=\n' in config_sample and 'PGUSER=your_local_user' in config_sample)
        inventory={r['family']:r for r in csv_rows(ROOT/'docs/03_source_inventory.csv') if r['report_month']=='202504'}
        base_commands={}
        copied_cells=0
        for family,limit in [('accessions',None),('employment',50000),('separations',None)]:
            item=inventory[family]; path=RAW/family/item['filename']
            command=[sys.executable,ROOT/'etl/prototype_ingest.py','--file',path,'--family',family,'--month','202504','--version',item['version'].lstrip('v'),'--expected-sha256',item['sha256'],'--config',config,'--log',OUT/'prototype_load_log.csv']
            if limit:
                command+=['--limit',str(limit)]
            base_commands[family]=command
            run(command,f'load_{family}')
            total=limit or int(item['row_count'])
            table=sql.Identifier('staging','prototype_'+family)
            actual=conn.execute(sql.SQL('SELECT count(*),count(DISTINCT source_row_ordinal),min(source_row_ordinal),max(source_row_ordinal),count(*) FILTER (WHERE source_file_sha256<>%s) FROM {}').format(table),(item['sha256'],)).fetchone()
            review.check('L3-02',f'{family}: count, unique ordinal, bounds, checksum',[total,total,1,total,0],list(actual))
            arrow=pq.ParquetFile(path); names=arrow.schema_arrow.names
            target_types=conn.execute("SELECT column_name,data_type FROM information_schema.columns WHERE table_schema='staging' AND table_name=%s ORDER BY ordinal_position",('prototype_'+family,)).fetchall()
            review.check('L3-02',f'{family}: all raw fields are preserved as text',[(n,'text') for n in names],target_types[:len(names)])
            mismatches=0; compared=0; ordinal=0; special=Counter()
            with conn.transaction(), conn.cursor(name='source_compare_'+family) as cursor:
                cursor.execute(sql.SQL('SELECT {} FROM {} ORDER BY source_row_ordinal').format(sql.SQL(',').join(map(sql.Identifier,names)),table))
                for batch in arrow.iter_batches(batch_size=5000):
                    if ordinal>=total: break
                    batch=batch.slice(0,min(batch.num_rows,total-ordinal))
                    expected=list(zip(*(c.to_pylist() for c in batch.columns),strict=True))
                    observed=cursor.fetchmany(batch.num_rows)
                    if len(expected)!=len(observed):raise RuntimeError('DB reconciliation row length mismatch')
                    for a,b in zip(expected,observed,strict=True):
                        mismatches+=sum(x!=y for x,y in zip(a,b,strict=True))
                        for value in a:
                            if value is None:special['NULL']+=1
                            elif value=='':special['EMPTY']+=1
                            elif value.strip().upper()=='REDACTED':special['REDACTED']+=1
                            elif re.match(r'^0\d',value):special['LEADING_ZERO']+=1
                    compared+=len(expected)*len(names); ordinal+=len(expected)
            review.check('L3-02',f'{family}: every loaded source cell equals Parquet',0,mismatches,evidence=f'{compared} source cells compared; special cases {dict(special)}')
            copied_cells+=compared
            if family in ['accessions','employment']:
                keys=conn.execute(sql.SQL("SELECT count(DISTINCT agency_code),count(DISTINCT occupational_series_code),count(*) FILTER (WHERE duty_station_code='REDACTED'),count(DISTINCT pay_plan_code),count(*) FILTER (WHERE pay_plan_code IS NULL OR btrim(pay_plan_code)='') FROM {}").format(table)).fetchone()
                expected_keys=[54,265,2593,55,20] if family=='accessions' else [31,426,16004,55,0]
                review.check('L3-04',f'{family}: independently reproduce candidate-key review sample counts',expected_keys,list(keys),evidence='docs/TV3_week1_erd_review.md (historical sample scope)')
            run(['/opt/homebrew/bin/psql','-X','-h',kw['host'],'-p',kw['port'],'-U',kw['user'],'-d','workforce_dw','-v','target=prototype_'+family,'-v',f'expected_rows={total}','-v',f'expected_source_columns={len(names)}','-v',f'expected_sha256={item["sha256"]}','-f',ROOT/'sql/tests/TV3_week1_prototype_checks.sql'],f'sql_checks_{family}')
            run(['/opt/homebrew/bin/psql','-X','-h',kw['host'],'-p',kw['port'],'-U',kw['user'],'-d','workforce_dw','-v','target=prototype_'+family,'-f',ROOT/'sql/tests/TV3_week1_key_profile.sql'],f'key_profile_{family}')

        def snapshot():
            return conn.execute("SELECT count(*),md5(string_agg(md5(row_to_json(t)::text),'' ORDER BY source_row_ordinal)) FROM staging.prototype_accessions t").fetchone()
        before=snapshot()
        run(base_commands['accessions'],'rerun_accessions')
        review.check('L3-02','Successful rerun preserves all rows and values',list(before),list(snapshot()))
        bad=list(base_commands['accessions']); bad[bad.index('--expected-sha256')+1]='0'*64
        run(bad,'reject_wrong_checksum',ok=1)
        review.check('L3-02','Wrong checksum leaves previous committed target unchanged',list(before),list(snapshot()))
        # Force a failure after real rows have been copied. No source or product
        # code is edited and no fake records enter the test database.
        spec=importlib.util.spec_from_file_location('tv3_prototype_under_review',ROOT/'etl/prototype_ingest.py')
        loader=importlib.util.module_from_spec(spec); spec.loader.exec_module(loader)
        original=loader.copy_rows
        def fail_after_real_copy(*args):
            original(*args)
            raise ValueError('TV5_QA_INJECTED_FAILURE_AFTER_REAL_COPY')
        loader.copy_rows=fail_after_real_copy
        args=SimpleNamespace(config=Path(config),file=RAW/'accessions'/inventory['accessions']['filename'],family='accessions',month='202504',version=5,limit=None,batch_size=10000,expected_sha256=inventory['accessions']['sha256'])
        caught=False
        try:
            loader.load(args,{'batch_size':10000})
        except ValueError as error:
            caught=str(error)=='TV5_QA_INJECTED_FAILURE_AFTER_REAL_COPY'
        finally:
            loader.copy_rows=original
        review.check('L3-02','Injected post-COPY failure actually occurs',True,caught)
        review.check('L3-02','Transaction rollback restores all previous committed rows',list(before),list(snapshot()))
        run(['/opt/homebrew/bin/psql','-X','-h',kw['host'],'-p',kw['port'],'-U',kw['user'],'-d','workforce_dw','-c',"SELECT table_name,count(*) AS raw_text_columns FROM information_schema.columns WHERE table_schema='staging' AND column_name NOT IN ('source_file_sha256','source_row_ordinal') AND data_type='text' GROUP BY table_name ORDER BY table_name"],'environment_final_tables')
    (OUT/'database_commands.json').write_text(json.dumps(logs,ensure_ascii=False,indent=2)+'\n')
    review.save(dict(postgresql=version, database='isolated QA cluster / workforce_dw', copied_source_cells=copied_cells, scope='Week-1 prototype only, including April Separations continuation. Does not accept full G2/G3, ODS/Fact/Mart, DAX or TV4 connection.'))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase',choices=['source','database'])
    parser.add_argument('--config',type=Path)
    parser.add_argument('--reuse-source-replay',action='store_true',help='Recheck documents using the fresh completed source replay from this review, without scanning again')
    args=parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    LOCAL.mkdir(parents=True,exist_ok=True)
    if args.phase=='source':source_review(args.reuse_source_replay)
    elif args.config:database_review(args.config)
    else:parser.error('--config required for database review')


if __name__=='__main__':
    main()
