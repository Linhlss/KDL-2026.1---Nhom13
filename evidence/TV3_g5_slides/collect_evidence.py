"""Read actual TV3 examples and verify the current Power BI aggregate dump.

Only an isolated disposable DB is restored. This is TV3 validation on the local
Mac, not independent TV5 acceptance or a run on the group's final demo machine.
"""
import argparse
from datetime import UTC, datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'evidence/TV3_week5'),str(ROOT/'tests')]
from common import AGGREGATES, connect, pg_env
from compare_v18 import canonical
from g2_test_support import temporary_database

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(db,query,params=()):
    c=db.execute(query,params);return [dict(zip([x.name for x in c.description],r)) for r in c.fetchall()]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,required=True);p.add_argument('--database',default='tv3_w5_release_20261213')
    p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if a.output.exists():p.error('Use a new output to preserve earlier evidence')
    result=dict(status='RUNNING',operator='TV3 / TrTung208, Codex-assisted',started_at=datetime.now(UTC).isoformat(),
        code_commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),source_database=a.database,
        scope='TV3_LOCAL_READ_ONLY_AND_DISPOSABLE_AGGREGATE_RESTORE',demo_machine='PENDING_GROUP_SELECTION',
        independent_tv5='PENDING_TV5',powerbi_live_refresh='PENDING_TV4')
    dump=ROOT/'handoff/G5_REPORT/workforce_g5_extensions.dump'
    result['current_g5_dump_sha256']=sha(dump)
    result['tv3_dump_sha256']=sha(ROOT/'handoff/TV3_WEEK5/workforce_g5_aggregate.dump')
    with connect(a.config,a.database) as db, db.transaction():
        db.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
        result['postgres']=db.execute('SELECT version()').fetchone()[0]
        result['source_files']=rows(db,"SELECT file_id,family,report_month,filename,version,sha256,row_count,status FROM raw_meta.source_file WHERE is_active ORDER BY file_id")
        assert len(result['source_files'])==15 and sum(x['row_count'] for x in result['source_files'])==11436134
        result['monthly_kpis']=rows(db,'''SELECT w.month_key,sum(w.headcount)::bigint AS headcount,
            (SELECT sum(accessions)::bigint FROM mart.personnel_flows_monthly f WHERE f.month_key=w.month_key) AS accessions,
            (SELECT sum(separations)::bigint FROM mart.personnel_flows_monthly f WHERE f.month_key=w.month_key) AS separations
            FROM mart.workforce_monthly w GROUP BY w.month_key ORDER BY w.month_key''')
        result['employment_sample']=rows(db,'''SELECT f.file_id,f.source_row_ordinal,s.filename,s.report_month,
            o.agency_code,o.snapshot_yyyymm,o."count" AS raw_count,o.count_value,o.effective_month,o.dq_flags,
            f.report_month_key,f.snapshot_month_key,f.agency_key,f.agency_lookup_state
            FROM dw.fact_employment_snapshot f JOIN raw_meta.source_file s USING(file_id)
            JOIN ods.ods_employment_record o USING(file_id,source_row_ordinal)
            WHERE f.snapshot_month_key=202504 AND f.agency_code='AF'
            ORDER BY f.file_id,f.source_row_ordinal LIMIT 1''')[0]
        result['event_sample']=rows(db,'''SELECT f.file_id,f.source_row_ordinal,s.filename,s.report_month,
            o.agency_code,o."count" AS raw_count,o.personnel_action_effective_date_yyyymm AS raw_effective_month,
            o.count_value,o.effective_month,o.dq_flags,f.report_month_key,f.effective_month_key,
            f.agency_key,f.category_key,f.category_code
            FROM dw.fact_separations f JOIN raw_meta.source_file s USING(file_id)
            JOIN ods.ods_separations_record o USING(file_id,source_row_ordinal)
            WHERE f.report_month_key=202507 AND f.effective_month_key=202307
            ORDER BY f.file_id,f.source_row_ordinal LIMIT 1''')[0]
        result['agency_af_april']=rows(db,"SELECT month_key,agency_code,headcount,source_rows FROM mart.workforce_monthly WHERE month_key=202504 AND agency_code='AF'")[0]
        assert result['agency_af_april']['headcount']==170447
        result['april_layers']=rows(db,'''SELECT s.family,s.row_count AS source_rows,
            CASE s.family WHEN 'employment' THEN (SELECT count(*) FROM staging.employment_record x WHERE x.file_id=s.file_id)
            WHEN 'accessions' THEN (SELECT count(*) FROM staging.accessions_record x WHERE x.file_id=s.file_id)
            ELSE (SELECT count(*) FROM staging.separations_record x WHERE x.file_id=s.file_id) END AS staging_rows,
            CASE s.family WHEN 'employment' THEN (SELECT count(*) FROM ods.ods_employment_record x WHERE x.file_id=s.file_id)
            WHEN 'accessions' THEN (SELECT count(*) FROM ods.ods_accessions_record x WHERE x.file_id=s.file_id)
            ELSE (SELECT count(*) FROM ods.ods_separations_record x WHERE x.file_id=s.file_id) END AS ods_rows,
            CASE s.family WHEN 'employment' THEN (SELECT count(*) FROM dw.fact_employment_snapshot x WHERE x.file_id=s.file_id)
            WHEN 'accessions' THEN (SELECT count(*) FROM dw.fact_accessions x WHERE x.file_id=s.file_id)
            ELSE (SELECT count(*) FROM dw.fact_separations x WHERE x.file_id=s.file_id) END AS fact_rows
            FROM raw_meta.source_file s WHERE s.report_month='202504' ORDER BY s.family''')
        for r in result['april_layers']:assert len({r[k] for k in ('source_rows','staging_rows','ods_rows','fact_rows')})==1
        result['april_mart_groups']={t:db.execute('SELECT count(*) FROM '+t+' WHERE '+('report_month_key' if t.endswith('timing_monthly') else 'month_key')+'=202504').fetchone()[0] for t in AGGREGATES[3:]}
        result['live_business']={t:canonical(db,t) for t in AGGREGATES}
        result['indexes']=rows(db,"SELECT schemaname,tablename,indexname,indexdef FROM pg_indexes WHERE schemaname IN ('dw','mart') ORDER BY schemaname,tablename,indexname")
        result['ods_pay_states']=rows(db,"SELECT pay_state,count(*) AS rows FROM ods.ods_employment_record WHERE file_id=(SELECT file_id FROM raw_meta.source_file WHERE family='employment' AND report_month='202504') GROUP BY 1 ORDER BY 1")
        with temporary_database(a.config) as restored:
            restored.execute('CREATE SCHEMA dw; CREATE SCHEMA mart')
            subprocess.run(['pg_restore','--exit-on-error','--no-owner','--no-acl','-d',restored.info.dbname,str(dump)],env=pg_env(a.config),check=True,stdout=subprocess.DEVNULL)
            result['restored_current_g5']={t:canonical(restored,t) for t in AGGREGATES}
            assert result['live_business']==result['restored_current_g5'],'Current G5 differs from the TV3 data checkpoint'
    result.update(status='PASS',aggregate_equivalence='ALL_EIGHT_TABLES_ALL_BUSINESS_COLUMNS_BY_NATURAL_KEY',finished_at=datetime.now(UTC).isoformat())
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2,default=str)+'\n')
    print('PASS current G5 restore matches all 8 business tables; real lineage samples and April layers extracted')

if __name__=='__main__':main()
