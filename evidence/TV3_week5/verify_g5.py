"""Independently verify the completed live G5 run, including its retained checkpoints.

Can validate a run whose final presentation of SQL results failed after the data
checks completed. It never reruns or replaces a data load to hide that failure.
"""
import argparse
from collections import Counter
from datetime import UTC, datetime
import json
from pathlib import Path
import sys

from common import (AGGREGATES, MONTH_TOTALS, ROOT, business_snapshot, connect, digest,
                    monthly_kpis, provenance, save)
from g2_pipeline import rows, verify_file

sys.path.insert(0,str(ROOT/'handoff/G5_TECHNICAL'))
from audit_warehouse import check_fact_joins


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,required=True)
    p.add_argument('--database',required=True)
    p.add_argument('--run',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--operator',required=True)
    a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=False)
    report=provenance(a.operator,__file__)
    report.update(status='RUNNING',database=a.database)
    try:
        run=json.loads((a.run/'g5_manifest.json').read_text())
        if run.get('status')=='RUNNING': raise ValueError('Wait for the existing live run; do not race or restart it')
        if run.get('database')!=a.database: raise ValueError('Run belongs to another database')
        report['original_orchestration_status']=run['status']
        report['original_orchestration_error']=run.get('error')
        receipts=[json.loads(x.read_text()) for x in sorted((a.run/'opm_receipts').glob('*.json'))]
        applied=[x for x in receipts if x.get('status')=='APPLIED']
        repeated=[x for x in receipts if x.get('status')=='NO_NEW_MONTH' and x.get('mode')=='apply']
        if len(applied)!=1 or applied[0].get('applied_month')!='202507' or not repeated:
            raise ValueError('Missing live OPM apply or repeat receipt')
        receipt=applied[0]
        if receipt['loader_sha256']!=digest(ROOT/'etl/opm_update.py'):
            raise ValueError('The executed OPM loader changed')
        for side in ('P1','may'):
            before=a.run/('baseline_before_P1.json' if side=='P1' else 'g5_before_may.json')
            after=a.run/('baseline_after_P1.json' if side=='P1' else 'g5_after_may.json')
            if json.loads(before.read_text())!=json.loads(after.read_text()):
                raise ValueError(side+' changed retained business data')
        after_may=json.loads((a.run/'g5_after_may.json').read_text())
        if len(after_may)!=18 or 'mart.personnel_action_timing_monthly' not in after_may:
            raise ValueError('Rerun evidence omits the G5 timing Mart')
        selected=rows(ROOT/'docs/03_source_inventory.csv')+receipt['files']
        if len(selected)!=15: raise ValueError('Expected 12 baseline plus 3 July sources')
        expected={(x['family'],x['report_month']):(x['filename'],x['sha256'],int(x['row_count'])) for x in selected}
        for item in selected: verify_file(a.run/'raw'/item['filename'],item)
        report['verified_source_sha256']={x['filename']:x['sha256'] for x in selected}
        quality=rows(a.run/'reports/09_quality_checks.csv')
        reconciliation=rows(a.run/'reports/07_reconciliation.csv')
        if len(quality)!=190 or any(x['status']!='PASS' for x in quality):
            raise ValueError('Require all 190 direct quality/time/FK checks')
        if dict(Counter(x['status'] for x in reconciliation))!={'PASS':105,'PENDING':15}:
            raise ValueError('Five-period reconciliation is incomplete')
        with connect(a.config,a.database) as db:
            current=business_snapshot(db)
            if current!=after_may:
                raise ValueError('Current data differs from the checkpoint before the successful P1 repeat')
            save(a.output/'current_business_snapshot.json',current)
            with db.transaction():
                db.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
                actual=db.execute("SELECT file_id,family,report_month,filename,sha256,row_count FROM raw_meta.source_file WHERE is_active AND status='LOADED' ORDER BY family,report_month").fetchall()
                if {(f,m):(name,sha,n) for _,f,m,name,sha,n in actual}!=expected:
                    raise ValueError('Database source identity differs from the verified files')
                sources={family:{} for family in ('employment','accessions','separations')}
                for file_id,family,month,_,_,n in actual:sources[family][file_id]=(month,n)
                check_fact_joins(db,sources,a.output)
                if monthly_kpis(db)!=MONTH_TOTALS: raise ValueError('Five-period monthly KPIs differ')
                # Preserve the original named SQL test and execute its DO plus SELECT batch.
                timing='\n'.join(line for line in (ROOT/'sql/tests/12_g5_action_timing.sql').read_text().splitlines()
                    if not line.startswith('\\') and line.strip() not in ('BEGIN READ ONLY;','ROLLBACK;'))
                db.execute(timing)
                report['timing']=dict(zip(('total_events','mismatched','missing_effective'),db.execute('''
                    SELECT sum(actions),sum(actions) FILTER (WHERE effective_month_key>0 AND effective_month_key<>report_month_key),
                           coalesce(sum(actions) FILTER (WHERE effective_month_key=0),0)
                    FROM mart.personnel_action_timing_monthly
                ''').fetchone()))
                if list(report['timing'].values())!=[153693,725,0]:raise ValueError('D4 timing totals differ')
                if db.execute('''SELECT sum(actions) FROM mart.personnel_action_timing_monthly
                    WHERE report_month_key=202507 AND effective_month_key=202307''').fetchone()[0]!=132:
                    raise ValueError('July 2023-effective example differs')
                report['table_counts']={t:db.execute('SELECT count(*) FROM '+t).fetchone()[0] for t in AGGREGATES}
                report['monthly_kpis']=monthly_kpis(db)
                report['source_files']=len(actual);report['source_rows']=sum(x[-1] for x in actual)
                if report['source_rows']!=11436134: raise ValueError('G5 total source rows differ')
        joins=rows(a.output/'fact_join_cardinality.csv')
        if len(joins)!=55 or any(x['physical_join_result']!='PASS' for x in joins):
            raise ValueError('Require 55 file/time/category/agency joins with preserved cardinality')
        report.update(status='PASS',baseline_preserved=True,may_rerun_tables=18,p1_repeat_tables=18,
                      p1_repeat_delta_rows=0,quality_checks_passed=190,reconciliation_passed=105,
                      dax_pending=15,fact_joins_passed=55,
                      repeat_proof='Current 18-table business fingerprint equals the pre-repeat post-May checkpoint',
                      independent_tv5_acceptance='PENDING_TV5')
    except BaseException as e:
        report.update(status='FAIL',error=type(e).__name__+': '+str(e));raise
    finally:
        report['finished_at']=datetime.now(UTC).isoformat();save(a.output/'g5_verification.json',report)
    print('PASS 15 real files, 190 quality checks, 55 joins, five-period KPIs, P1 and 18-table May reruns')


if __name__=='__main__':main()
