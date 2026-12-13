"""Compare live G5 SQL with the versioned v18 Desktop evidence without relabeling QA.

The recorded DAX values remain attributed to the supplied G5 v18 log. This script
does not execute Power BI on macOS and never labels those values as TV5's run.
It first restores the shipped v18 aggregate snapshot and checks business content
by natural keys, allowing different surrogate-key allocation between databases.
"""
import argparse
import csv
from datetime import UTC, datetime
from decimal import Decimal
from io import BytesIO
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import zipfile

from psycopg import sql

from common import AGGREGATES, ROOT, connect, digest, pg_env, provenance, save
from g2_test_support import temporary_database

V18_HANDOFF_COMMIT = "d83d97b85cf284503874d5e3cdafdef88f79d335"


def archived_handoff_file(name):
    result = subprocess.run(
        ["git", "show", f"{V18_HANDOFF_COMMIT}:handoff/G5_REPORT/{name}"],
        cwd=ROOT, capture_output=True, check=False,
    )
    if result.returncode:
        raise RuntimeError("Cannot read the v18 handoff in Git history. Use a full clone or git fetch --unshallow.")
    return result.stdout


def canonical(conn,table):
    schema,name=table.split('.')
    columns=[r[0] for r in conn.execute('''SELECT column_name FROM information_schema.columns
        WHERE table_schema=%s AND table_name=%s ORDER BY ordinal_position''',(schema,name))
        if r[0] not in ('agency_key','category_key')]
    selected=sql.SQL(',').join(map(sql.Identifier,columns))
    query=sql.SQL('COPY (SELECT {} FROM {} ORDER BY {}) TO STDOUT (FORMAT BINARY)').format(
        selected,sql.Identifier(schema,name),selected)
    h=hashlib.sha256()
    with conn.cursor().copy(query) as reader:
        for block in reader:h.update(block)
    return dict(rows=conn.execute(sql.SQL('SELECT count(*) FROM {}').format(sql.Identifier(schema,name))).fetchone()[0],
                columns=columns,sha256=h.hexdigest())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,required=True)
    p.add_argument('--database',required=True)
    p.add_argument('--operator',required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False)
    source=ROOT/'handoff/G5_REPORT';record_path=source/'evidence-v18/DAX-SQL-v18.json'
    record=json.loads(record_path.read_text());report=provenance(a.operator,__file__)
    report.update(status='RUNNING',database=a.database,actual_evidence=str(record_path.relative_to(ROOT)),
                  actual_sha256=digest(record_path),actual_origin='REUSED_G5_V18_DESKTOP_LOG',
                  actual_operator='NOT_RECORDED_IN_SOURCE_JSON',runtime_dax_rerun=False,
                  postgresql_powerbi_refresh='PENDING_TV4_DEMO',independent_tv5_acceptance='PENDING_TV5')
    checks=[]
    try:
        sums = {
            name: checksum for checksum, name in
            (line.split(None, 1) for line in archived_handoff_file("SHA256SUMS.txt").decode("utf-8").splitlines())
        }
        archive_name = "G5-v18-PostgreSQL.zip"
        archive_bytes = archived_handoff_file(archive_name)
        checksums = {
            archive_name: hashlib.sha256(archive_bytes).hexdigest(),
            "Nhom13_G5_V18.pbix": hashlib.sha256(archived_handoff_file("Nhom13_G5_V18.pbix")).hexdigest(),
            "evidence-v18/DAX-SQL-v18.json": report["actual_sha256"],
        }
        for name, checksum in checksums.items():
            if checksum != sums[name]:
                raise ValueError("The pinned v18 artifact hash changed: " + name)
        with TemporaryDirectory(prefix="tv3-v18-reference-") as temporary, zipfile.ZipFile(BytesIO(archive_bytes)) as archive:
            metadata=json.loads(archive.read('manifest.json'))
            if metadata['source_sha256']!=record['source_sha256']:
                raise ValueError('DAX actual and aggregate source are different v18 versions')
            dump=Path(temporary)/'reference.dump';dump.write_bytes(archive.read('workforce_g5_extensions.dump'))
            with temporary_database(a.config) as reference,connect(a.config,a.database) as live:
                # The retained G5 ZIP contains a table-selected archive. Its
                # documented destination schemas are not part of that archive.
                reference.execute('CREATE SCHEMA dw; CREATE SCHEMA mart')
                subprocess.run(['pg_restore','--exit-on-error','--no-owner','--no-acl','-d',reference.info.dbname,str(dump)],
                               env=pg_env(a.config),check=True)
                report['reference_archive_sha256'] = checksums[archive_name]
                report['reference_source_sha256']=metadata['source_sha256']
                with live.transaction():
                    live.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
                    report['live_business']={t:canonical(live,t) for t in AGGREGATES}
                    report['v18_business']={t:canonical(reference,t) for t in AGGREGATES}
                    if report['live_business']!=report['v18_business']:
                        raise ValueError('Live business data differs from v18; its DAX actuals cannot certify this dataset')
                    def add(case,query,params,actual,scope):
                        value=live.execute(query,params).fetchone()
                        expected=list(value) if len(value)>1 else value[0]
                        def equal(x,y):
                            if x is None or y is None:return x is None and y is None
                            if isinstance(x,(float,int,Decimal)) and isinstance(y,(float,int,Decimal)):
                                return abs(Decimal(str(x))-Decimal(str(y)))<=Decimal('0.000000001')
                            if isinstance(x,list) and isinstance(y,list):return len(x)==len(y) and all(equal(v,w) for v,w in zip(x,y))
                            return x==y
                        checks.append(dict(case_id=case,scope=scope,sql_value=json.dumps(expected,default=str),
                            recorded_dax=json.dumps(actual),status='SQL_MATCHES_RECORDED_V18' if equal(expected,actual) else 'FAIL',
                            sql=query,parameters=json.dumps(params),actual_origin='G5_V18_RECORDED_DESKTOP',
                            data_equivalence='ALL_EIGHT_AGGREGATES_MATCH_BY_NATURAL_KEY',tv5_status='PENDING_TV5',
                            evidence_sha256=report['actual_sha256']))
                    specs={
                      'workforce_rows':('SELECT count(*) FROM mart.workforce_monthly',()),
                      'timing_rows':('SELECT count(*) FROM mart.personnel_action_timing_monthly',()),
                      'D1_month_count':('SELECT count(DISTINCT month_key) FROM mart.workforce_monthly',()),
                      'D1_AF_april':('SELECT sum(headcount) FROM mart.workforce_monthly WHERE month_key=202504 AND agency_code=\'AF\'',()),
                      'D1_BO_may_previous':('SELECT sum(headcount) FROM mart.workforce_monthly WHERE month_key=202504 AND agency_code=\'BO\'',()),
                      'D1_history_july_with_april_selected':('SELECT sum(headcount) FROM mart.workforce_monthly WHERE month_key=202507',()),
                      'D1_july':('SELECT sum(headcount) FROM mart.workforce_monthly WHERE month_key=202507',()),
                      'D2_AA_april_zero':('''SELECT CASE WHEN EXISTS(SELECT FROM mart.workforce_monthly WHERE month_key=202504 AND agency_code='AA')
                          AND EXISTS(SELECT FROM mart.dq_coverage_monthly WHERE month_key=202504 AND family='accessions' AND lookup_field='agency_code')
                          THEN coalesce((SELECT sum(accessions) FROM mart.personnel_flows_monthly WHERE month_key=202504 AND agency_code='AA'),0) END''',()),
                      'D2_category_july_accessions':("SELECT sum(events) FROM mart.personnel_flows_category_monthly WHERE month_key=202507 AND family='accessions'",()),
                      'D2_category_july_separations':("SELECT sum(events) FROM mart.personnel_flows_category_monthly WHERE month_key=202507 AND family='separations'",()),
                      'D2_july_flow_net':('SELECT sum(accessions)-sum(separations) FROM mart.personnel_flows_monthly WHERE month_key=202507',()),
                      'D3_july_history_accessions':('SELECT sum(accessions) FROM mart.personnel_flows_monthly WHERE month_key=202507',()),
                      'D3_july_history_separations':('SELECT sum(separations) FROM mart.personnel_flows_monthly WHERE month_key=202507',()),
                      'D4_july_2023_mismatches':('SELECT sum(actions) FROM mart.personnel_action_timing_monthly WHERE report_month_key=202507 AND effective_month_key=202307',()),
                    }
                    for key,agency,month,kind in (
                        ('D3_AG_april_growth','AG',202504,'growth'),('D3_AG_april_growth_ratio','AG',202504,'ratio'),
                        ('D3_BO_may_growth_blank','BO',202505,'growth'),('D3_july_aggregate_growth_blank',None,202507,'growth'),
                        ('D3_july_history_change',None,202507,'change')):
                        expression={'growth':'CASE WHEN current_value-previous_value>0 THEN current_value-previous_value END',
                                    'ratio':'CASE WHEN current_value-previous_value>0 THEN (current_value-previous_value)::numeric/nullif(previous_value,0) END',
                                    'change':'current_value-previous_value'}[kind]
                        query='''WITH amounts AS (SELECT sum(headcount) FILTER (WHERE month_key=%s) AS current_value,
                            sum(headcount) FILTER (WHERE month_key=to_char(to_date(%s::text,'YYYYMM')-interval '1 month','YYYYMM')::int) AS previous_value
                            FROM mart.workforce_monthly WHERE (%s::text IS NULL OR agency_code=%s)) SELECT '''+expression+' FROM amounts'
                        specs[key]=(query,(month,month,agency,agency))
                    if set(specs)!=set(record['checks']):raise ValueError('Every v18 named data case must be mapped explicitly')
                    for key,(query,params) in specs.items():
                        add(key,query,params,record['checks'][key]['actual'],'SAME_KPI_PERIOD_AND_AGENCY_CONTEXT')
                    for key,value in record['d4'].items():
                        if key=='all':months,family=[202503,202504,202505,202506,202507],None
                        elif key=='april_all':months,family=[202504],None
                        elif key=='baseline_all':months,family=[202503,202504,202505,202506],None
                        else:
                            month,family=key.split('-',1);months=[int(month)]
                        query='''WITH s AS (SELECT
                            coalesce(sum(actions) FILTER (WHERE report_month_key=ANY(%s)),0) AS reported,
                            coalesce(sum(actions) FILTER (WHERE effective_month_key=ANY(%s)),0) AS effective,
                            coalesce(sum(actions) FILTER (WHERE report_month_key=ANY(%s) AND effective_month_key>0 AND effective_month_key<>report_month_key),0) AS mismatched,
                            coalesce(sum(actions) FILTER (WHERE report_month_key=ANY(%s) AND effective_month_key=0),0) AS missing
                            FROM mart.personnel_action_timing_monthly WHERE (%s::text IS NULL OR family=%s))
                            SELECT reported,effective,mismatched,missing,mismatched::numeric/nullif(reported-missing,0) FROM s'''
                        add('D4_'+key,query,(months,months,months,months,family,family),value['actual'],'TIMING_PERIOD_FILTER_AND_FAMILY')
                    for key,month in [('selected_month_july',202507),('selected_month_default',202504)]:
                        add(key,"SELECT to_char(to_date(%s::text,'YYYYMM'),'MM/YYYY')",(month,),record['selected_month'][key],
                            'LABEL_VALUE_ONLY_UI_RESET_REQUIRES_DESKTOP')
        with (a.output/'sql_dax_final.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(checks[0]));w.writeheader();w.writerows(checks)
        report.update(cases=len(checks),matched=sum(x['status']=='SQL_MATCHES_RECORDED_V18' for x in checks),
                      data_equivalence='EXACT_ALL_BUSINESS_COLUMNS_OF_EIGHT_TABLES',label_only_cases=2)
        if report['matched']!=34 or len(checks)!=34:raise ValueError('A recorded v18 value differs from fresh SQL')
        report['status']='PASS_REUSE_VALIDATED'
    except BaseException as e:
        report.update(status='FAIL',error=type(e).__name__+': '+str(e));raise
    finally:
        report['finished_at']=datetime.now(UTC).isoformat();save(a.output/'v18_comparison.json',report)
    print('PASS 34 recorded v18 values match fresh SQL; source snapshot equivalent; TV5 and live UI remain separate')


if __name__=='__main__':main()
