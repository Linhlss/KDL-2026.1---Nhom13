"""Validate completed #50/#53 runs and restore shipped dumps on disposable DBs.

Read-only on full-run databases. Requires pg_restore matching the local server.
Each mode's execution.json is produced by the recorded run commands in README.
"""
import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

import psycopg
from dotenv import dotenv_values

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--runs-dir', type=Path, required=True)
parser.add_argument('--config', type=Path, required=True)
args = parser.parse_args()
runs = args.runs_dir.resolve()
config = dotenv_values(args.config, interpolate=False)
settings = {key[2:].lower():config[key] for key in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if config.get(key)}
env = dict(os.environ)
env.update({key:config[key] for key in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if config.get(key)})
metadata = {mode:json.loads((runs/mode/'execution.json').read_text(encoding='utf-8')) for mode in ('main','pr60')}
sys.path.insert(0, str(Path(metadata['pr60']['code_root'])/'tests'))
from g2_test_support import temporary_database


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def logical_rows(conn, table):
    """Compare independent DBs without mistaking surrogate allocation for data loss."""
    if table == 'dw.dim_agency':
        query = "SELECT to_jsonb(t)-'agency_key' FROM dw.dim_agency t"
    elif table == 'dw.dim_action_category':
        query = "SELECT to_jsonb(t)-'category_key' FROM dw.dim_action_category t"
    elif table.startswith('mart.') and table != 'mart.dq_coverage_monthly':
        query = ("SELECT (to_jsonb(t)-'agency_key') || jsonb_build_object("
                 "'agency_identity',jsonb_build_array(a.month_key,a.agency_code)) "
                 "FROM " + table + " t JOIN dw.dim_agency a USING(agency_key)")
        if table == 'mart.personnel_flows_category_monthly':
            query = ("SELECT (to_jsonb(t)-'agency_key'-'category_key') || jsonb_build_object("
                     "'agency_identity',jsonb_build_array(a.month_key,a.agency_code),"
                     "'category_identity',jsonb_build_array(c.month_key,c.family,c.category_code)) "
                     "FROM " + table + " t JOIN dw.dim_agency a USING(agency_key) "
                     "JOIN dw.dim_action_category c USING(category_key)")
    else:
        query = 'SELECT to_jsonb(t) FROM '+table+' t'
    return sorted(json.dumps(row[0],sort_keys=True,ensure_ascii=False) for row in conn.execute(query))


result = {'operator':'TV3 / TrTung208; Codex-assisted', 'tested_at':datetime.now(UTC).isoformat(), 'modes':{}}
for mode, meta in metadata.items():
    require(meta['status']=='SUCCESS', mode+' execution not successful')
    require(all(c['exit_code']==0 for c in meta['commands']), mode+' command failed')
    checkout = Path(meta['code_root'])
    report = runs/mode/'reports'
    manifest = json.loads((report/'run_manifest.json').read_text(encoding='utf-8'))
    require(manifest['status']=='SUCCESS' and manifest['code_version']==meta['code_commit'], mode+' run provenance differs')
    for name, digest in manifest['code_sha256'].items():
        require(hashlib.sha256((checkout/name).read_bytes()).hexdigest()==digest, mode+' ETL differs: '+name)
    require(hashlib.sha256((checkout/'docs/03_source_inventory.csv').read_bytes()).hexdigest()==manifest['inventory_sha256'], mode+' inventory differs')
    files = read_csv(report/'07_file_counts.csv')
    require(len(files)==12 and all(r['status']=='PASS' for r in files), mode+' file counts differ')
    totals = {f:sum(int(r['dw']) for r in files if r['family']==f) for f in ('employment','accessions','separations')}
    require(totals==dict(employment=9057997,accessions=30782,separations=92511), mode+' Fact baseline differs')
    j06 = Counter(r['status'] for r in read_csv(report/'07_reconciliation.csv'))
    require(j06=={'PASS':84,'PENDING':12}, mode+' J06 differs')
    quality = read_csv(report/'09_quality_checks.csv')
    require(len(quality)==152 and all(r['status']=='PASS' for r in quality), mode+' quality differs')
    rerun = read_csv(report/'TV3_week3_rerun_results.csv')
    expected_tables = 15 if mode=='main' else 17
    require(len(rerun)==expected_tables and all(r['status']=='PASS' for r in rerun), mode+' rerun differs')
    before = json.loads((report/'rerun_before.json').read_text(encoding='utf-8'))
    after = json.loads((report/'rerun_after.json').read_text(encoding='utf-8'))
    require(before==after, mode+' before/after business digest differs')
    cross_month = sum(int(r['other_month']) for r in read_csv(report/'09_source_quality.csv'))
    require(cross_month==593, mode+' cross-month events differ')
    log = read_csv(report/'07_load_log.csv')
    require(not any(r['status'] in ('FAIL','RUNNING') for r in log), mode+' unresolved load audit')
    require(sum(r['status']=='SKIPPED' and r['job'] in ('J01','J02') and r['report_month']=='202505' for r in log)==6, mode+' May skip audit differs')
    stats = dict(commit=meta['code_commit'], database=meta['database'], facts=totals, j06=dict(j06),
                 quality_pass=len(quality), rerun_pass=len(rerun), cross_month_events=cross_month,
                 snapshots=after, regression_commands=meta['commands'][:-1],
                 full_run_seconds=meta['commands'][-1]['seconds'])
    with psycopg.connect(dbname=meta['database'], **settings) as conn:
        conn.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
        notices = []
        conn.add_notice_handler(lambda notice:notices.append(notice.message_primary))
        sql_script = '\n'.join(line for line in (checkout/'sql/tests/08_g3_full_baseline.sql').read_text(encoding='utf-8').splitlines() if not line.startswith('\\'))
        conn.execute(sql_script)
        require(any(message.startswith('PASS') for message in notices), mode+' SQL08 PASS notice missing')
        stats['sql08_notices'] = notices
        stats['postgres_version'] = conn.execute('SHOW server_version').fetchone()[0]
        stats['agency_status_counts'] = dict(conn.execute('SELECT verification_status,count(*) FROM dw.dim_agency GROUP BY 1'))
        stats['unknown_agency_rows'] = 0
        stats['lookup_states'] = {}
        for family, fact in (('employment','fact_employment_snapshot'),('accessions','fact_accessions'),('separations','fact_separations')):
            stats['unknown_agency_rows'] += conn.execute('SELECT count(*) FROM dw.'+fact+' WHERE agency_key=0').fetchone()[0]
            states = ['agency_lookup_state'] + ([] if family=='employment' else ['category_lookup_state'])
            for field in states:
                stats['lookup_states'][family+'/'+field] = conn.execute('SELECT report_month_key,'+field+',count(*) FROM dw.'+fact+' GROUP BY 1,2 ORDER BY 1,2').fetchall()
        require(stats['unknown_agency_rows']==0, mode+' Agency Unknown differs')
        reviewed = conn.execute("SELECT count(*) FROM dw.dim_agency a JOIN ref.label_review r "
                                "ON r.relation='agency' AND r.report_month=a.month_key::text AND r.code=a.agency_code "
                                "WHERE a.verification_status='REVIEWED_TV2' AND a.agency_label=r.proposed_display_label").fetchone()[0]
        require(reviewed==28, mode+' reviewed labels differ')
        stats['reviewed_agency_labels'] = reviewed
        script = '\n'.join(line for line in (checkout/'sql/07_g3_kpi.sql').read_text(encoding='utf-8').splitlines() if not line.startswith('\\'))
        with conn.cursor() as cur:
            cur.execute(script)
            stats['monthly_kpis'] = cur.fetchall()
            require(cur.nextset(), mode+' SQL07 agency result missing')
            stats['agency_kpis'] = cur.fetchall()
        if mode=='pr60':
            stats['coverage_rows'] = conn.execute('SELECT count(*) FROM audit.fk_lookup_coverage').fetchone()[0]
            stats['k10_rows_official_rates_dw_states'] = conn.execute('SELECT count(*),count(official_coverage_pct),count(dw_total_rows) FROM mart.dq_coverage_monthly').fetchone()
            require(stats['coverage_rows']==104 and stats['k10_rows_official_rates_dw_states']==(104,2,20), 'K10 counts differ')
        # Verify the exact repository artifact, including every field of each
        # aggregate row. Regenerating the same logical dump on PG18 is unnecessary.
        dump = checkout/'handoff/TV3_G3/workforce_g3.dump'
        checksum = dump.with_suffix('.dump.sha256').read_text(encoding='utf-8').split()[0]
        require(hashlib.sha256(dump.read_bytes()).hexdigest()==checksum, mode+' handoff SHA differs')
        tables = [name for name in after if name.startswith('dw.dim_') or name.startswith('mart.')]
        stats['shipped_dump'] = dict(sha256=checksum,bytes=dump.stat().st_size,restored_tables={},exact_row_equality={})
        with temporary_database(args.config) as restored:
            subprocess.run(['pg_restore','--no-owner','--no-acl','--exit-on-error','-d',restored.info.dbname,str(dump)],env=env,check=True)
            actual = {schema+'.'+table for schema,table in restored.execute("SELECT schemaname,tablename FROM pg_tables WHERE schemaname NOT IN ('pg_catalog','information_schema')")}
            require(actual==set(tables), mode+' handoff table scope differs')
            for table in tables:
                key = {'dw.dim_month':'month_key','dw.dim_agency':'agency_key','dw.dim_action_category':'category_key',
                       'mart.personnel_flows_category_monthly':'month_key,agency_key,family,category_key',
                       'mart.dq_coverage_monthly':'month_key,family,lookup_field'}.get(table,'month_key,agency_key')
                query = 'SELECT * FROM '+table+' ORDER BY '+key
                expected = conn.execute(query).fetchall()
                got = restored.execute(query).fetchall()
                exact = expected==got
                if not exact:
                    require(logical_rows(conn,table)==logical_rows(restored,table), mode+' handoff logical row content differs: '+table)
                stats['shipped_dump']['restored_tables'][table] = len(got)
                stats['shipped_dump']['exact_row_equality'][table] = exact
    result['modes'][mode] = stats
    print('PASS',mode,'SQL08, reviewed labels, shipped dump contents, J06/quality/rerun/source identity',flush=True)

left, right = result['modes']['main'], result['modes']['pr60']
common = sorted(set(left['snapshots']) & set(right['snapshots']))
require(len(common)==15 and all(left['snapshots'][table]==right['snapshots'][table] for table in common), 'Common business tables differ between main and PR60')
for key in ('facts','monthly_kpis','agency_kpis','lookup_states','agency_status_counts'):
    require(left[key]==right[key], 'Before/after difference requires investigation: '+key)
result['comparison'] = dict(common_tables_identical=common, added_tables=sorted(set(right['snapshots'])-set(left['snapshots'])),
                            actual_baseline_lookup_state_changes=0, monthly_and_agency_kpis_identical=True,
                            snapshot_scope='Source/Staging/ODS identities; every Dim/Fact/Mart column; ordered typed COPY by primary key.',
                            note='Synthetic mixed-case/whitespace sentinel cases change as intended; immutable 12-file baseline has no resulting common-table change.')
result['status'] = 'PASS'
(runs/'comparison.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=str)+'\n',encoding='utf-8')
print('PASS main versus PR60: 15 common snapshot scopes identical (source identities; all Dim/Fact/Mart columns); two additive Marts; KPI/state totals unchanged',flush=True)
print('PASS shipped main 5-table and PR60 7-table dumps match these independent PostgreSQL18 runs; exact-row flags recorded per table',flush=True)
