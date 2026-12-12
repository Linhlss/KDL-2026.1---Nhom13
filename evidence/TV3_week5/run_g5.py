"""Extend a verified baseline through 202507 and test both P1 and May reruns.

Uses the actual OPM catalog and files. Earlier evidence is never overwritten.
The update retains the baseline's physical source identities and business rows.
"""
import argparse
from datetime import UTC, datetime
import json
import os
from pathlib import Path
import subprocess
import sys
from time import perf_counter

from common import (MONTH_TOTALS, ROOT, baseline_selection, business_snapshot, connect,
                    digest, monthly_kpis, provenance, save, selected_snapshot)
from g2_model import build_model
from g2_pipeline import reconciliation, rows, source_load, write_csv
from g3_quality import export_quality


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,required=True)
    p.add_argument('--database',required=True)
    p.add_argument('--raw-dir',type=Path,required=True,help='baseline Parquet directory')
    p.add_argument('--baseline-manifest',type=Path,required=True)
    p.add_argument('--operator',required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    a.config,a.raw_dir,a.output=a.config.resolve(),a.raw_dir.resolve(),a.output.resolve()
    baseline=json.loads(a.baseline_manifest.read_text())
    if baseline.get('status')!='PASS' or baseline.get('database')!=a.database:
        p.error('Require a PASS baseline manifest for this exact database')
    for name,expected in baseline['code_sha256'].items():
        if digest(ROOT/name)!=expected: p.error('Baseline code changed: '+name)
    if a.output.exists(): p.error('Output exists; preserve earlier evidence')
    a.output.mkdir(parents=True)
    report=provenance(a.operator,__file__)
    report.update(status='RUNNING',database=a.database,through='202507',steps=[],
                  baseline_manifest_sha256=digest(a.baseline_manifest))
    manifest=a.output/'g5_manifest.json'
    def save_report(): save(manifest,report)
    def update(label,apply=False):
        directory=a.output/'opm_receipts'; directory.mkdir(exist_ok=True)
        before=set(directory.glob('*.json'))
        command=[sys.executable,'-u','etl/opm_update.py','--config',str(a.config),'--database',a.database,
                 '--raw-dir',str(cache),'--report-dir',str(directory),'--through','202507']
        if apply: command+=['--apply']
        start=perf_counter(); print('RUN',label,flush=True)
        with (a.output/(label+'.log')).open('w') as stream:
            result=subprocess.run(command,cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT)
        created=set(directory.glob('*.json'))-before
        if len(created)!=1: raise ValueError('Expected exactly one OPM receipt for '+label)
        path=created.pop(); receipt=json.loads(path.read_text())
        report['steps'].append(dict(step=label,args=command,exit_code=result.returncode,
            seconds=round(perf_counter()-start,3),receipt=path.name,receipt_status=receipt.get('status')))
        save_report()
        if result.returncode: raise ValueError(label+' failed; inspect log and retained receipt')
        return receipt
    cache=a.output/'raw';cache.mkdir()
    inventory=rows(ROOT/'docs/03_source_inventory.csv')
    save_report()
    try:
        for item in inventory:
            path=a.raw_dir/item['filename']
            if not path.is_file(): path=a.raw_dir/item['family']/item['filename']
            if digest(path)!=item['sha256']: raise ValueError('Baseline raw hash changed')
            os.link(path,cache/item['filename'])
        with connect(a.config,a.database) as db:
            actual=db.execute("SELECT count(*),sum(row_count) FROM raw_meta.source_file WHERE is_active AND status='LOADED'").fetchone()
            if actual!=(12,9181290): raise ValueError('Require exactly the verified 12-file baseline')
            selection=baseline_selection(db)
            before=selected_snapshot(db,selection)
        save(a.output/'baseline_before_P1.json',before)
        discovery=update('01_discover')
        if discovery.get('status')!='DISCOVERED': raise ValueError('Expected July discovery')
        if any(r['status']=='VERSION_REVIEW' for r in discovery['plan']):
            raise ValueError('OPM revised a pinned release; explicit version review is required')
        if not any(r['month']=='202507' and r['status']=='READY' for r in discovery['plan']):
            raise ValueError('July is not ready as one complete three-family release')
        applied=update('02_apply',True)
        if applied.get('status')!='APPLIED' or applied.get('applied_month')!='202507':
            raise ValueError('Expected one committed July release')
        if sum(int(f['row_count']) for f in applied['files'])!=2254844:
            raise ValueError('July source totals differ from the pinned G5 data')
        with connect(a.config,a.database) as db:
            after=selected_snapshot(db,selection)
            if before!=after: raise ValueError('P1 changed previously published baseline business data')
            if monthly_kpis(db)!=MONTH_TOTALS: raise ValueError('Five-period KPI totals differ')
            report['baseline_preserved']=True
            report['july_source_rows']=sum(int(f['row_count']) for f in applied['files'])
            report['source_files']=db.execute("SELECT count(*) FROM raw_meta.source_file WHERE is_active AND status='LOADED'").fetchone()[0]
            if report['source_files']!=15: raise ValueError('Expected 15 active source files')
            before_may=business_snapshot(db)
            a.raw_dir=cache;a.batch_size=10000;a.report_dir=a.output/'reports';a.report_dir.mkdir()
            with (a.output/'03_may_rerun.log').open('w') as stream:
                # source_load prints audit statuses. SQL and real Parquet verification run normally.
                from contextlib import redirect_stdout
                with redirect_stdout(stream):
                    for item in inventory:
                        if item['report_month']=='202505': source_load(db,a,item,report['code_commit'])
                    with db.transaction(): build_model(db,'202505')
            after_may=business_snapshot(db)
            if before_may!=after_may: raise ValueError('May rerun changed business data, including July or the timing Mart')
            report['may_rerun_tables']=len(after_may)
        save(a.output/'baseline_after_P1.json',after)
        save(a.output/'g5_before_may.json',before_may);save(a.output/'g5_after_may.json',after_may)
        repeat=update('04_repeat_apply',True)
        if repeat.get('status')!='NO_NEW_MONTH': raise ValueError('Repeat P1 unexpectedly changed release state')
        with connect(a.config,a.database) as db:
            repeated=business_snapshot(db)
            if repeated!=after_may: raise ValueError('Repeat P1 changed business rows or keys')
            report.update(p1_repeat='PASS',p1_repeat_delta_rows=0,may_rerun='PASS')
            selected=[]
            old={i['filename']:i for i in inventory}
            new={i['filename']:i for i in applied['files']}
            active=db.execute("SELECT filename,sha256,row_count FROM raw_meta.source_file WHERE is_active AND status='LOADED' ORDER BY family,report_month").fetchall()
            for filename,sha,n in active:
                item=old.get(filename) or new.get(filename)
                if not item or sha!=item['sha256'] or n!=int(item['row_count']):
                    raise ValueError('Actual source identity differs from the baseline/OPM receipt')
                selected.append(item)
            checks=[r for month in ('202503','202504','202505','202506','202507')
                    for r in reconciliation(db,month,a.report_dir/'monthly'/month)]
            write_csv(a.report_dir/'07_reconciliation.csv',checks)
            with db.transaction():
                db.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
                export_quality(db,a,selected)
                timing='\n'.join(line for line in (ROOT/'sql/tests/12_g5_action_timing.sql').read_text().splitlines()
                                  if not line.startswith('\\') and line.strip() not in ('BEGIN READ ONLY;','ROLLBACK;'))
                # The first result is a DO statement, which has no rows to fetch.
                # PostgreSQL executes the complete batch; fetch only an explicit
                # SELECT when its values are needed, not the first DO result.
                db.execute(timing)
            report['quality_passed']=sum(r['status']=='PASS' for r in rows(a.report_dir/'09_quality_checks.csv'))
            report['technical_reconciliation_passed']=sum(r['status']=='PASS' for r in checks)
            report['dax_checks_pending']=sum(r['status']=='PENDING' for r in checks)
            report['monthly_kpis']=monthly_kpis(db)
            report['facts']={family:db.execute('SELECT count(*) FROM dw.'+table).fetchone()[0]
                             for family,table in [('employment','fact_employment_snapshot'),('accessions','fact_accessions'),('separations','fact_separations')]}
            report['timing_mart_rows']=db.execute('SELECT count(*) FROM mart.personnel_action_timing_monthly').fetchone()[0]
            if list(report['facts'].values())!=[11282441,38542,115151]: raise ValueError('G5 Fact totals differ')
        save(a.output/'g5_after_repeat.json',repeated)
        report['status']='PASS'
    except BaseException as e:
        report.update(status='FAIL',error=type(e).__name__+': '+str(e));raise
    finally:
        report['finished_at']=datetime.now(UTC).isoformat();save_report()
    print('PASS real OPM July import, preserved baseline, 18-table May/P1 reruns and five-period direct quality')


if __name__=='__main__': main()
