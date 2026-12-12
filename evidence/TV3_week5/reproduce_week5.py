"""One-command clean TV3 week-5 replay: baseline, real July, mapping and final checks.

Requires PostgreSQL tools in PATH, a local config and the 12 pinned baseline
Parquet files. Every database/output is new. Raw source files remain outside Git.
"""
import argparse
from datetime import UTC, datetime
from pathlib import Path
import subprocess
import sys
from time import perf_counter

from common import ROOT, provenance, save


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,required=True)
    p.add_argument('--raw-dir',type=Path,required=True)
    p.add_argument('--database',required=True,help='new database, starts tv3_w5_')
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--operator',required=True)
    a=p.parse_args()
    a.config,a.raw_dir,a.output=a.config.resolve(),a.raw_dir.resolve(),a.output.resolve()
    if a.output.exists() or not a.database.startswith('tv3_w5_') or len(a.database)>43:
        p.error('Use a new output and a new tv3_w5_ database name of at most 43 characters')
    a.output.mkdir(parents=True)
    report=provenance(a.operator,__file__)
    report.update(status='RUNNING',database=a.database,steps=[],
                  scope='CLEAN_TV3_REPLAY_NOT_RECIPIENT_OR_FINAL_DEMO_ACCEPTANCE')
    def checkpoint():save(a.output/'replay_manifest.json',report)
    def run(label,argv):
        print('RUN',label,flush=True);start=perf_counter()
        with (a.output/(label+'.log')).open('w') as stream:
            result=subprocess.run(argv,cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT)
        report['steps'].append(dict(step=label,args=argv,exit_code=result.returncode,seconds=round(perf_counter()-start,3)))
        checkpoint();print('RESULT',label,result.returncode,flush=True)
        if result.returncode:raise RuntimeError(label+' failed; keep the current run and inspect its log')
    checkpoint();py=sys.executable
    try:
        common=['--config',str(a.config),'--database',a.database,'--operator',a.operator]
        run('01_baseline',[py,'-u','evidence/TV3_week5/run_baseline.py',*common,
            '--raw-dir',str(a.raw_dir),'--output',str(a.output/'baseline')])
        run('02_g5',[py,'-u','evidence/TV3_week5/run_g5.py',*common,'--raw-dir',str(a.raw_dir),
            '--baseline-manifest',str(a.output/'baseline/baseline_manifest.json'),'--output',str(a.output/'g5')])
        run('03_mapping',[py,'-u','evidence/TV3_week5/verify_mapping.py',*common,'--output',str(a.output/'mapping')])
        run('04_final',[py,'-u','evidence/TV3_week5/run_final_checks.py',*common,
            '--benchmark-database',a.database+'_bench','--g5-run',str(a.output/'g5'),'--output',str(a.output/'final')])
        report['status']='PASS_TV3_CLEAN_REPLAY'
    except BaseException as e:
        report.update(status='FAIL',error=type(e).__name__+': '+str(e));raise
    finally:
        report['finished_at']=datetime.now(UTC).isoformat();checkpoint()
    print('PASS clean baseline/G5/mapping/restore/benchmark/SQL-DAX-evidence replay; external acceptance stays pending')


if __name__=='__main__':main()
