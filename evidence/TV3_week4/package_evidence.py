"""Publish selected successful run evidence; keep raw/config/local dumps outside Git."""
import argparse
import csv
import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]


def read(path):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--benchmark-dir',type=Path,default=ROOT/'reports/week4/benchmark_runs/TV3_20261206',
                        help='measured benchmark run to bind into the slide dataset')
    parser.add_argument('--resume',action='store_true',help='complete a partial copy only when its source manifest is identical')
    args=parser.parse_args();args.output=args.output.resolve();run=args.run_dir.resolve();replay=run/'replay'
    meta=json.loads((replay/'acceptance_manifest.json').read_text())
    if meta['status']!='PASS' or any(c['exit_code'] for c in meta['commands']):raise ValueError('Run not fully successful')
    report=replay/'reports';counts=read(report/'07_file_counts.csv');quality=read(report/'09_quality_checks.csv')
    j06=Counter(r['status'] for r in read(report/'07_reconciliation.csv'))
    rerun=read(report/'TV3_week3_rerun_results.csv');raw=read(report/'09_source_quality.csv')
    if len(counts)!=12 or any(r['status']!='PASS' for r in counts):raise ValueError('12-file counts missing')
    if j06!={'PASS':84,'PENDING':12}:raise ValueError('J06 results differ')
    if len(quality)!=152 or any(r['status']!='PASS' for r in quality):raise ValueError('Quality missing')
    if len(rerun)!=17 or any(r['status']!='PASS' for r in rerun):raise ValueError('Rerun changed')
    if sum(int(r['unknown_agency_rows']) for r in raw)!=0:raise ValueError('Agency Unknown differs')
    snapshots=json.loads((report/'rerun_after.json').read_text())
    if snapshots!=json.loads((report/'rerun_before.json').read_text()):raise ValueError('Digest changed')
    if args.output.exists():
        if not args.resume or (args.output/'acceptance_manifest.json').read_bytes()!=(replay/'acceptance_manifest.json').read_bytes():
            raise ValueError('Evidence destination exists; keep runs separate')
    args.output.mkdir(parents=True,exist_ok=args.resume)
    def copy(source,target):
        if target.exists() and source.read_bytes()!=target.read_bytes():raise ValueError('Existing evidence differs: '+str(target))
        if not target.exists():shutil.copy2(source,target)
    for name in ('acceptance_manifest.json','00_sources.log','g2_source_checks.log','g2_model_checks.log','g2_replay_checks.log',
                 'g3_full_checks.log','g2_coverage_checks.log','01_pipeline.log','02_sql08.log','03_handoff.log','04_schema.log','schema_check.json'):
        copy(replay/name,args.output/name)
    for name in ('week4_checks.log','sql_reference.log','benchmark_prepare.json','benchmark_prepare.log','benchmark_run.log',
                 'shipped_handoff_check.json','shipped_handoff_check.log'):
        copy(run/name,args.output/name)
    (args.output/'reports').mkdir(exist_ok=args.resume)
    for name in ('07_file_counts.csv','07_reconciliation.csv','09_quality_checks.csv','09_source_quality.csv',
                 'TV3_week3_rerun_results.csv','run_manifest.json','rerun_before.json','rerun_after.json'):
        copy(report/name,args.output/'reports'/name)
    sources={str(p.relative_to(args.output)):hashlib.sha256(p.read_bytes()).hexdigest() for p in args.output.rglob('*') if p.is_file() and p.name!='evidence_sha256.json'}
    (args.output/'evidence_sha256.json').write_text(json.dumps(sources,indent=2)+'\n')
    benchmark_dir=args.benchmark_dir.resolve()
    bench=json.loads((benchmark_dir/'benchmark_manifest.json').read_text())
    if bench['status']!='PASS' or bench['remaining_benchmark_indexes']:raise ValueError('Benchmark incomplete')
    facts={family:sum(int(r['dw']) for r in counts if r['family']==family) for family in ('employment','accessions','separations')}
    data=dict(operator=meta['operator'],replay_started_at=meta['started_at'],replay_finished_at=meta['finished_at'],
              source_commit=meta['code_commit'],postgres_version=meta['postgres_version'],facts=facts,source_rows=sum(facts.values()),
              j06=dict(j06),quality_pass=len(quality),rerun_pass=len(rerun),unknown_agency_rows=0,
              cross_month_events=sum(int(r['other_month']) for r in raw),dimensions={key:snapshots['dw.'+key]['rows'] for key in ('dim_month','dim_agency','dim_action_category')},
              mart_rows={key:snapshots['mart.'+key]['rows'] for key in ('workforce_monthly','personnel_flows_monthly','personnel_flows_category_monthly','dq_coverage_monthly')},
              benchmark=bench['summary'],benchmark_hardware=bench['hardware'],benchmark_pg_settings=bench['pg_settings'],
              evidence_directory=str(args.output.relative_to(ROOT)),benchmark_directory=str(benchmark_dir.relative_to(ROOT)),
              sql_dax_manifest='reports/week4/sql_dax_manifest.json',sql_dax_acceptance='PENDING_TV4_TV5',freeze='PENDING_TV1')
    (ROOT/'handoff/TV3_FINAL/slide_sources.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('PASS selected run evidence packaged and slide figures bound to measured sources')


if __name__=='__main__':main()
