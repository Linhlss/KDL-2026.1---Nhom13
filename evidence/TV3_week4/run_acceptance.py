"""Run the TV3 handoff/runbook checklist on a new DB, retaining measured provenance.

The operator runs this on their own machine. A TV3 local run does not constitute
TV4/TV5 recipient sign-off or TV1 demo/freeze approval.
"""
import argparse
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from time import perf_counter

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'etl'))
import psycopg
from dotenv import dotenv_values
from psycopg import sql


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--operator',required=True)
    parser.add_argument('--purpose',choices=('local_validation','recipient_replay','demo'),default='local_validation')
    parser.add_argument('--machine-note',default='')
    parser.add_argument('--database',required=True,help='must not exist; never resets a database')
    parser.add_argument('--raw-dir',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True,help='new run directory, e.g. .qa/TV3_week4/run01')
    args=parser.parse_args()
    args.config=args.config.resolve(); args.raw_dir=args.raw_dir.resolve(); args.output=args.output.resolve()
    if args.output.exists(): parser.error('Output exists; choose a new run directory')
    if len(args.database)>50: parser.error('Database name must leave room for transfer suffix')
    for executable in ('psql','pg_dump','pg_restore'):
        if not shutil.which(executable): parser.error(executable+' is required in PATH')
    config=dotenv_values(args.config,interpolate=False)
    settings={key[2:].lower():config[key] for key in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if config.get(key)}
    args.output.mkdir(parents=True)
    meta=dict(operator=args.operator,purpose=args.purpose,machine=platform.platform(),machine_note=args.machine_note,
              python=sys.version,database=args.database,started_at=datetime.now(UTC).isoformat(),status='RUNNING',commands=[],
              code_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
              script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              recipient_acceptance='PENDING_RECIPIENT_CONFIRMATION',demo_freeze='PENDING_TV1',
              inventory_sha256=hashlib.sha256((ROOT/'docs/03_source_inventory.csv').read_bytes()).hexdigest())
    manifest=args.output/'acceptance_manifest.json'
    def save(): manifest.write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    def run(label, argv):
        print('RUN',label,flush=True); started=perf_counter()
        with (args.output/(label+'.log')).open('w',encoding='utf-8') as stream:
            process=subprocess.run(argv,cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT)
        meta['commands'].append(dict(step=label,argv=argv,exit_code=process.returncode,seconds=round(perf_counter()-started,3)))
        save()
        print('RESULT',label,process.returncode,flush=True)
        if process.returncode: raise RuntimeError(label+' failed; inspect '+label+'.log')
    save()
    try:
        with psycopg.connect(dbname='postgres',autocommit=True,connect_timeout=5,**settings) as admin:
            if admin.execute('SELECT 1 FROM pg_database WHERE datname=%s',(args.database,)).fetchone():
                raise ValueError('Database exists; choose a new name')
            meta['postgres_version']=admin.execute('SELECT version()').fetchone()[0]
            admin.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(args.database)))
        py=sys.executable
        run('00_sources',[py,'-u','etl/fetch_baseline.py','--raw-dir',str(args.raw_dir)])
        for test in ('g2_source_checks','g2_model_checks','g2_replay_checks','g3_full_checks','g2_coverage_checks'):
            run(test,[py,'-u','tests/'+test+'.py','--config',str(args.config)])
        run('01_pipeline',[py,'-u','etl/g3_pipeline.py','--config',str(args.config),'--database',args.database,
                           '--raw-dir',str(args.raw_dir),'--report-dir',str(args.output/'reports'),'--verify-rerun','--quality-check'])
        env=dict(os.environ)
        env.update({key:config[key] for key in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if config.get(key)})
        # Use subprocess-local libpq environment for psql without recording secrets.
        with (args.output/'02_sql08.log').open('w',encoding='utf-8') as stream:
            started=perf_counter()
            p=subprocess.run(['psql','-X','-v','ON_ERROR_STOP=1','-d',args.database,'-f','sql/tests/08_g3_full_baseline.sql'],cwd=ROOT,env=env,stdout=stream,stderr=subprocess.STDOUT)
        meta['commands'].append(dict(step='02_sql08',exit_code=p.returncode,seconds=round(perf_counter()-started,3))); save()
        if p.returncode: raise RuntimeError('SQL08 failed')
        run('03_handoff',[py,'-u','evidence/TV3_week3/verify_handoff.py','--config',str(args.config),
                          '--database',args.database,'--target',args.database+'_transfer','--dump',str(args.output/'workforce_g3.dump')])
        run('04_schema',[py,'-u','evidence/TV3_week4/verify_schema.py','--config',str(args.config),
                         '--database',args.database,'--output',str(args.output/'schema_check.json')])
        meta['status']='PASS'
    except BaseException as error:
        meta['status']='FAIL'; meta['error']=type(error).__name__+': '+str(error)
        raise
    finally:
        meta['finished_at']=datetime.now(UTC).isoformat(); save()
    print('PASS technical checklist. Recipient confirmation, SQL-DAX and TV1 freeze remain separately recorded.',flush=True)


if __name__=='__main__': main()
