"""Validate a real G5 build, fixtures, eight-table handoff, SQL/DAX and benchmark.

Produces technical evidence only. Recipient/TV5/demo/freeze/slide-integration gates
remain explicit until the responsible members supply their actual results.
"""
import argparse
from datetime import UTC, datetime
import json
from pathlib import Path
import shutil
import subprocess
import sys
from time import perf_counter

from psycopg import sql
from common import ROOT, business_snapshot, connect, digest, pg_env, provenance, save
from prepare_benchmark import MARKER


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,required=True)
    p.add_argument('--database',required=True)
    p.add_argument('--benchmark-database',required=True)
    p.add_argument('--g5-run',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--operator',required=True)
    p.add_argument('--resume-from',type=Path,help='reuse successful steps before the v18 comparison; source data must be unchanged')
    a=p.parse_args()
    a.config,a.g5_run,a.output=a.config.resolve(),a.g5_run.resolve(),a.output.resolve()
    if a.output.exists() or a.database==a.benchmark_database or not a.benchmark_database.startswith('tv3_w5_'):
        p.error('Use a new output directory and a distinct new tv3_w5_ benchmark database')
    a.output.mkdir(parents=True)
    report=provenance(a.operator,__file__)
    report.update(status='RUNNING',database=a.database,steps=[],
                  final_demo_machine='PENDING_GROUP_SELECTION',recipient_replay='PENDING_RECIPIENT',
                  common_slide_integration='PENDING_TV1_LINK',independent_tv5='PENDING_TV5')
    def checkpoint():save(a.output/'technical_manifest.json',report)
    def run(label,argv,*,env=None):
        print('RUN',label,flush=True);start=perf_counter()
        with (a.output/(label+'.log')).open('w') as stream:
            result=subprocess.run(argv,cwd=ROOT,env=env,stdout=stream,stderr=subprocess.STDOUT)
        report['steps'].append(dict(step=label,args=argv,exit_code=result.returncode,seconds=round(perf_counter()-start,3)))
        checkpoint();print('RESULT',label,result.returncode,flush=True)
        if result.returncode:raise RuntimeError(label+' failed; retain its log and inspect before resuming')
    checkpoint();py=sys.executable
    def initial_checks():
        run('01_g5_verification',[py,'-u','evidence/TV3_week5/verify_g5.py','--config',str(a.config),
            '--database',a.database,'--run',str(a.g5_run),'--output',str(a.output/'g5_verification'),'--operator',a.operator])
        run('02_p1_regression',[py,'-u','tests/tv3_week5_checks.py','--config',str(a.config),'--output',str(a.output/'p1_regression.json')])
        for number in ('10_g5_flow_source_availability','11_g5_drillthrough_history','12_g5_action_timing','13_tv3_week5_g5'):
            run(number,['psql','-X','-v','ON_ERROR_STOP=1','-d',a.database,'-f','sql/tests/'+number+'.sql'],env=pg_env(a.config))
        run('03_handoff',[py,'-u','evidence/TV3_week5/export_handoff.py','--config',str(a.config),
            '--database',a.database,'--target',a.database+'_agg','--output',str(a.output/'handoff'),'--operator',a.operator])
        source_proof=a.output/'g5_verification/g5_verification.json'
        verified=json.loads(source_proof.read_text())
        if verified['status']!='PASS':raise ValueError('Cannot benchmark an unverified warehouse')
        with connect(a.config,'postgres') as admin:
            if admin.execute('SELECT 1 FROM pg_database WHERE datname=%s',(a.benchmark_database,)).fetchone():
                raise ValueError('Benchmark database exists; no database was reset')
            admin.execute(sql.SQL('CREATE DATABASE {} TEMPLATE {} STRATEGY FILE_COPY').format(
                sql.Identifier(a.benchmark_database),sql.Identifier(a.database)))
            admin.execute(sql.SQL('COMMENT ON DATABASE {} IS {}').format(sql.Identifier(a.benchmark_database),sql.Literal(MARKER)))
        save(a.output/'benchmark_prepare.json',dict(status='PASS',source=a.database,target=a.benchmark_database,
             source_verification_sha256=digest(source_proof),source_files=15,source_rows=11436134,marker=MARKER,
             scope='G5_202503_202507',created_at=datetime.now(UTC).isoformat()))
        run('04_benchmark',[py,'-u','evidence/TV3_week4/run_benchmark.py','--config',str(a.config),
            '--database',a.benchmark_database,'--operator',a.operator,'--runs','3',
            '--machine-note','TV3 local Mac; demo machine and TV5 acceptance not selected',
            '--output',str(a.output/'benchmark')])
        handoff=json.loads((a.output/'handoff/handoff_check.json').read_text())
        run('05_sql_reference',[py,'-u','evidence/TV3_week4/build_sql_dax_reference.py','--config',str(a.config),
            '--database',a.database,'--operator',a.operator,'--output-dir',str(a.output/'sql_reference'),
            '--data-version','G5:'+handoff['dump_sha256'],'--report-version','G5-v18@c569c4cbb9354f39b80d58043ff0ee97334bb583'])
    def reuse_completed():
        prior=a.resume_from.resolve()
        previous=json.loads((prior/'technical_manifest.json').read_text())
        if previous['database']!=a.database or previous['steps'][-1]['step']!='06_v18_sql_comparison':
            raise ValueError('Resume only the failed v18 comparison of this database')
        passed=previous['steps'][:-1]
        if len(passed)!=9 or any(s['exit_code'] for s in passed):raise ValueError('Earlier checks were not all successful')
        source=json.loads((prior/'g5_verification/g5_verification.json').read_text())
        fixture=json.loads((prior/'p1_regression.json').read_text())
        handoff=json.loads((prior/'handoff/handoff_check.json').read_text())
        bench=json.loads((prior/'benchmark/benchmark_manifest.json').read_text())
        refs=json.loads((prior/'sql_reference/sql_dax_manifest.json').read_text())
        prepared=json.loads((prior/'benchmark_prepare.json').read_text())
        if source['status']!='PASS' or fixture['status']!='PASS' or fixture['checks']!=10 or handoff['status']!='PASS':
            raise ValueError('Prior data, fixture or restore evidence is not PASS')
        if bench['status']!='PASS' or not all(bench[k] for k in ('b1_equal','B2-SEP_equal','B2-EMP_equal')) or bench['remaining_benchmark_indexes']:
            raise ValueError('Prior benchmark is incomplete')
        if prepared['target']!=a.benchmark_database or refs['declared_data_version']!='G5:'+handoff['dump_sha256']:
            raise ValueError('Resumed source/dump/benchmark identities differ')
        if digest(prior/'handoff/workforce_g5_aggregate.dump')!=handoff['dump_sha256'] or digest(prior/'handoff/workforce_g5_schema.sql')!=handoff['schema_sha256']:
            raise ValueError('A validated handoff artifact changed')
        with connect(a.config,a.database) as db:
            db.execute("SELECT pg_advisory_lock(hashtext('tv3/g3-pipeline'))")
            try:
                if business_snapshot(db)!=json.loads((prior/'g5_verification/current_business_snapshot.json').read_text()):
                    raise ValueError('Source changed since the successful checks; a fresh run is required')
            finally:db.execute("SELECT pg_advisory_unlock(hashtext('tv3/g3-pipeline'))")
        for directory in ('g5_verification','handoff','benchmark','sql_reference'):
            shutil.copytree(prior/directory,a.output/directory)
        for file in ('p1_regression.json','benchmark_prepare.json'):
            shutil.copy2(prior/file,a.output/file)
        for step in passed:shutil.copy2(prior/(step['step']+'.log'),a.output/(step['step']+'.log'))
        report['steps']=[{**s,'reused_from':str(prior)} for s in passed]
        report['resumed_from']=dict(manifest_sha256=digest(prior/'technical_manifest.json'),
            prior_failure=previous.get('error'),proof='18 current business fingerprints unchanged; passed artifacts retained')
        checkpoint()
    try:
        if a.resume_from:reuse_completed()
        else:initial_checks()
        run('06_v18_sql_comparison',[py,'-u','evidence/TV3_week5/compare_v18.py','--config',str(a.config),
            '--database',a.database,'--operator',a.operator,'--output',str(a.output/'v18')])
        # This catalog is consumed offline by diagram/report builders; no approximate row counts.
        with connect(a.config,a.database) as db,db.transaction():
            db.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
            relations=db.execute('''SELECT n.nspname,c.relname,c.relkind FROM pg_class c
                JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname IN
                ('raw_meta','staging','ref','ods','dw','mart','audit') AND c.relkind IN ('r','v') ORDER BY 1,2''').fetchall()
            catalog=[]
            for schema,table,kind in relations:
                columns=db.execute('''SELECT a.attname,format_type(a.atttypid,a.atttypmod),a.attnotnull
                    FROM pg_attribute a WHERE a.attrelid=%s::regclass AND a.attnum>0 AND NOT a.attisdropped ORDER BY a.attnum''',(schema+'.'+table,)).fetchall()
                constraints=db.execute('SELECT conname,contype,pg_get_constraintdef(oid),convalidated FROM pg_constraint WHERE conrelid=%s::regclass ORDER BY conname',(schema+'.'+table,)).fetchall()
                catalog.append(dict(schema=schema,table=table,kind=kind,columns=columns,constraints=constraints))
            save(a.output/'physical_catalog.json',dict(source_database=a.database,status='OBSERVED',relations=catalog))
        report['status']='PASS_TECHNICAL_DELIVERY'
    except BaseException as e:
        report.update(status='FAIL',error=type(e).__name__+': '+str(e));raise
    finally:
        report['finished_at']=datetime.now(UTC).isoformat();checkpoint()
    print('PASS technical delivery; external demo/recipient/TV5/common-slide/freeze confirmations remain separately recorded')


if __name__=='__main__':main()
