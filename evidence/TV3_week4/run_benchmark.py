"""Measure on a marked sandbox; keep every run and its plans in a new directory.

Prepare first with prepare_benchmark.py. One unrecorded warm-up and at least
three measured executions per variant. The supplied operator is the actual runner.
"""
import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from statistics import median

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'etl'))
from g2_pipeline import connect, write_csv
from prepare_benchmark import MARKER

INDEXES={'B2-SEP':('bench_sep_agency','dw.fact_separations (agency_code, effective_month_key)'),
         'B2-EMP':('bench_emp_agency','dw.fact_employment_snapshot (agency_code, snapshot_month_key)')}


def queries():
    text=(ROOT/'sql/tests/09_benchmark.sql').read_text(encoding='utf-8')
    parts=re.split(r'^-- name: ([A-Z0-9-]+)[^\n]*\n',text,flags=re.M)
    return {name:'\n'.join(line for line in body.splitlines() if not line.lstrip().startswith('--')).strip().rstrip(';')
            for name,body in zip(parts[1::2],parts[2::2])}


def plan_nodes(node):
    yield node
    for child in node.get('Plans',[]): yield from plan_nodes(child)


def hardware():
    result=dict(os=platform.platform(),cpu=platform.processor() or 'UNKNOWN',logical_cpus=os.cpu_count(),
                ram_bytes=None,storage_probe_path=str(ROOT),storage_free_bytes=shutil.disk_usage(ROOT).free)
    if platform.system()=='Darwin':
        result['cpu']=subprocess.check_output(['sysctl','-n','machdep.cpu.brand_string'],text=True).strip()
        result['ram_bytes']=int(subprocess.check_output(['sysctl','-n','hw.memsize'],text=True))
    elif platform.system()=='Linux':
        result['ram_bytes']=os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')
        cpu=Path('/proc/cpuinfo')
        if cpu.is_file():
            result['cpu']=next((line.split(':',1)[1].strip() for line in cpu.read_text().splitlines() if line.startswith('model name')),result['cpu'])
    elif platform.system()=='Windows':
        machine=json.loads(subprocess.check_output(['powershell','-NoProfile','-Command',
            '@{CPU=(Get-CimInstance Win32_Processor | Select-Object -First 1 -ExpandProperty Name);RAM=(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory}|ConvertTo-Json -Compress'],text=True))
        result.update(cpu=machine['CPU'],ram_bytes=int(machine['RAM']))
    return result


def result_rows(conn,query):
    cur=conn.execute(query)
    return [c.name for c in cur.description],cur.fetchall()


def measure(conn,query,query_id,variant,args,meta):
    conn.execute('EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) '+query).fetchone()
    records=[]
    for number in range(1,args.runs+1):
        plan=conn.execute('EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) '+query).fetchone()[0][0]
        top=plan['Plan']; nodes=list(plan_nodes(top))
        path=args.output/f'{query_id}_{variant}_{number}.json'
        path.write_text(json.dumps(dict(query=query,plan=plan),indent=2)+'\n',encoding='utf-8')
        records.append(dict(test_id='B1' if query_id=='B1' else 'B2',query=query_id,variant=variant,run=number,
                            execution_ms=plan['Execution Time'],planning_ms=plan['Planning Time'],rows=top.get('Actual Rows'),
                            buffers_hit=top.get('Shared Hit Blocks'),buffers_read=top.get('Shared Read Blocks'),
                            plan_node_top=top['Node Type'],scans='; '.join(sorted({n['Node Type'] for n in nodes if 'Scan' in n['Node Type']})),
                            cache_protocol='one warm-up, no OS cache reset',explain_file=path.name,**meta))
    text=conn.execute('EXPLAIN (ANALYZE, BUFFERS) '+query).fetchall()
    (args.output/f'benchmark_explain_{query_id}_{variant}.txt').write_text(query+'\n\n'+'\n'.join(row[0] for row in text)+'\n',encoding='utf-8')
    return records


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,default=ROOT/'configs/.env.g3.local')
    parser.add_argument('--database',required=True)
    parser.add_argument('--operator',required=True)
    parser.add_argument('--runs',type=int,default=3)
    parser.add_argument('--machine-note',default='')
    parser.add_argument('--output',type=Path,required=True,help='new directory; old measurements are never overwritten')
    args=parser.parse_args()
    if args.runs<3: parser.error('At least three measured runs are required')
    if args.output.exists(): parser.error('Output exists; choose a new run directory')
    if not args.config.is_file(): parser.error('Config file is missing')
    q=queries(); args.output.mkdir(parents=True)
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    receipt=dict(status='RUNNING',operator=args.operator,database=args.database,hardware=hardware(),machine_note=args.machine_note,
                 code_commit=commit,sql_sha256=hashlib.sha256((ROOT/'sql/tests/09_benchmark.sql').read_bytes()).hexdigest(),
                 code_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in (Path(__file__), ROOT/'evidence/TV3_week4/prepare_benchmark.py', ROOT/'etl/g2_pipeline.py')},
                 started_at=datetime.now(UTC).isoformat(),independent_tv5_acceptance='PENDING_TV5')
    path=args.output/'benchmark_manifest.json'; records=[]; cleanup=[]
    try:
        with connect(args) as conn:
            marker=conn.execute("SELECT shobj_description(oid,'pg_database') FROM pg_database WHERE datname=current_database()").fetchone()[0]
            if marker!=MARKER: raise ValueError('Database is not a prepared benchmark sandbox; run prepare_benchmark.py')
            if not conn.execute("SELECT pg_try_advisory_lock(hashtext('tv3/week4-benchmark'))").fetchone()[0]:
                raise ValueError('Another benchmark is running on this database')
            try:
                for name,_ in INDEXES.values():
                    if conn.execute('SELECT to_regclass(%s)',('dw.'+name,)).fetchone()[0]:
                        raise ValueError('Benchmark index already exists; inspect previous run before continuing')
                settings={key:conn.execute('SHOW '+key).fetchone()[0] for key in ('server_version','shared_buffers','work_mem','max_parallel_workers_per_gather')}
                receipt['pg_settings']=settings
                receipt['other_active_sessions']=conn.execute("SELECT datname,backend_type,state FROM pg_stat_activity WHERE pid<>pg_backend_pid() AND state='active'").fetchall()
                if conn.execute(q['B1-CHECK']).fetchone()[0]: raise ValueError('B1 Fact and Mart differ')
                receipt['b1_equal']=True
                meta=dict(machine=receipt['hardware']['os']+' '+receipt['hardware']['cpu'],pg_version=settings['server_version'],
                          pg_settings=json.dumps(settings,sort_keys=True),tested_at=receipt['started_at'],operator=args.operator,
                          code_commit=commit,database=args.database,run_id=args.output.name)
                conn.execute('ANALYZE dw.fact_employment_snapshot; ANALYZE dw.fact_separations; ANALYZE mart.workforce_monthly')
                for query_id,variant in (('B1-FACT','FACT'),('B1-MART','MART')):
                    columns,data=result_rows(conn,q[query_id])
                    write_csv(args.output/(query_id+'_result.csv'),[dict(zip(columns,row,strict=True)) for row in data],columns)
                    records+=measure(conn,q[query_id],'B1',variant,args,meta)
                for query_id,(name,target) in INDEXES.items():
                    columns,before=result_rows(conn,q[query_id])
                    write_csv(args.output/(query_id+'_BEFORE_result.csv'),[dict(zip(columns,row,strict=True)) for row in before],columns)
                    records+=measure(conn,q[query_id],query_id,'BEFORE',args,meta)
                    conn.execute(f'CREATE INDEX {name} ON {target}'); cleanup.append(name)
                    conn.execute('ANALYZE '+target.split(' ')[0])
                    records+=measure(conn,q[query_id],query_id,'AFTER',args,meta)
                    _,after=result_rows(conn,q[query_id])
                    write_csv(args.output/(query_id+'_AFTER_result.csv'),[dict(zip(columns,row,strict=True)) for row in after],columns)
                    if sorted(before)!=sorted(after): raise ValueError(query_id+' results changed after index')
                    receipt[query_id+'_equal']=True
                    conn.execute('DROP INDEX dw.'+name); cleanup.remove(name)
            finally:
                for name in cleanup: conn.execute('DROP INDEX IF EXISTS dw.'+name)
                conn.execute("SELECT pg_advisory_unlock(hashtext('tv3/week4-benchmark'))")
                receipt['remaining_benchmark_indexes']=[name for name,_ in INDEXES.values() if conn.execute('SELECT to_regclass(%s)',('dw.'+name,)).fetchone()[0]]
        summary={}
        for row in records: summary.setdefault(row['query']+'/'+row['variant'],[]).append(row['execution_ms'])
        receipt['summary']={key:dict(median_ms=median(values),runs_ms=values) for key,values in summary.items()}
        receipt['status']='PASS'
        write_csv(args.output/'benchmark_results.csv',records)
        print(json.dumps(receipt['summary'],indent=2),flush=True)
    except BaseException as error:
        receipt.update(status='FAIL',error=type(error).__name__+': '+str(error)); raise
    finally:
        receipt['finished_at']=datetime.now(UTC).isoformat()
        path.write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('PASS measured benchmark; this operator run is retained separately from independent TV5 acceptance',flush=True)


if __name__=='__main__': main()
