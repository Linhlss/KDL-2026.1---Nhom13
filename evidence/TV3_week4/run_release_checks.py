"""Recheck the TV3 week-4 delivery using an existing full G3 and benchmark DB.

For a clean end-to-end rebuild use run_acceptance.py first. All checks here are
logged as TV3, and cannot substitute for an independent recipient/TV5 replay.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from time import perf_counter

ROOT=Path(__file__).resolve().parents[2]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--database',required=True)
    parser.add_argument('--benchmark-database',required=True)
    parser.add_argument('--benchmark-output',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--operator',required=True)
    args=parser.parse_args()
    if args.output.exists():parser.error('Choose a new output directory')
    for executable in ('psql','pg_restore'):
        if not shutil.which(executable):parser.error(executable+' must be in PATH')
    args.output.mkdir(parents=True)
    source_files=[p for p in (ROOT/'evidence/TV3_week4').glob('*.py')]+[ROOT/'tests/tv3_week4_checks.py',ROOT/'sql/08_dashboard_reference.sql']
    meta=dict(status='RUNNING',operator=args.operator,started_at=datetime.now(UTC).isoformat(),
              code_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
              code_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(source_files)},
              independent_qa='PENDING_TV5',recipient_acceptance='PENDING_TV4_TV5',commands=[])
    def save():
        (args.output/'release_manifest.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    def run(name,argv):
        start=perf_counter();print('RUN',name,flush=True)
        with (args.output/(name+'.log')).open('w',encoding='utf-8') as log:
            completed=subprocess.run(argv,cwd=ROOT,stdout=log,stderr=subprocess.STDOUT)
        meta['commands'].append(dict(step=name,argv=argv,exit_code=completed.returncode,seconds=round(perf_counter()-start,3)))
        save()
        if completed.returncode:raise RuntimeError('Failed '+name+'; inspect '+name+'.log')
        print('PASS',name,flush=True)
    py=sys.executable;config=['--config',str(args.config.resolve())];database=['--database',args.database]
    try:
        run('01_week4_regression',[py,'tests/tv3_week4_checks.py',*config])
        run('02_live_delivery',[py,'evidence/TV3_week4/verify_delivery.py',*config,*database,'--output',str(args.output/'delivery_check.json')])
        run('03_schema_restore',[py,'evidence/TV3_week4/verify_schema.py',*config,*database,'--output',str(args.output/'schema_check.json')])
        run('04_shipped_restore',[py,'evidence/TV3_week4/verify_shipped_handoff.py',*config,*database,'--output',str(args.output/'shipped_check.json')])
        run('05_sql_reference',[py,'evidence/TV3_week4/build_sql_dax_reference.py',*config,*database,'--output-dir',str(args.output/'sql_reference'),'--operator',meta['operator']])
        run('06_historical_tv4',[py,'evidence/TV3_week4/transcribe_tv4_mvp.py','--output-dir',str(args.output/'historical_tv4_mvp')])
        run('07_benchmark',[py,'evidence/TV3_week4/run_benchmark.py',*config,'--database',args.benchmark_database,
                            '--operator',meta['operator'],'--output',str(args.benchmark_output),
                            '--machine-note','TV3 technical recheck; prepared isolated sandbox, one warm-up per variant'])
        meta['status']='PASS'
    except Exception as error:
        meta.update(status='FAIL',error=str(error));raise
    finally:
        meta['finished_at']=datetime.now(UTC).isoformat();save()
    print('PASS TV3 release checks; independent acceptance remains pending',flush=True)


if __name__=='__main__':main()
