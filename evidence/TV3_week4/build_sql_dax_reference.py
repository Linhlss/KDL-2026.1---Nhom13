"""Export SQL references without erasing DAX evidence; reconcile supplied actuals.

Every SQL block is read in one read-only snapshot. Missing DAX stays pending.
Use --output-dir for each run; existing evidence is preserved by stable case ID.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'etl'))
from g2_pipeline import connect, rows, write_csv
from sql_dax_checks import ACTUAL_COLUMNS, case_id, reconcile

SAMPLE_AGENCIES=('VA','TR','IN','AF')
SAMPLE_CATEGORIES=(('accessions','AC'),('separations','SC'))


def blocks():
    text=(ROOT/'sql/08_dashboard_reference.sql').read_text(encoding='utf-8')
    parts=re.split(r'^-- name: ([A-Z0-9_]+)\s*\n',text,flags=re.M)
    return {name:'\n'.join(line for line in body.splitlines() if not line.lstrip().startswith('--')).strip().rstrip(';')
            for name,body in zip(parts[1::2],parts[2::2])}


def references(results, data_version, operator, tested_at):
    output=[]
    def add(kpi,spec,value,block):
        filters='; '.join(f'{key}={value}' for key,value in spec.items())
        output.append(dict(kpi=kpi,filters=filters,sql_value='' if value is None else value,dax_value='',
                           status='PENDING_TV4',sql_block=block,sql_file='sql/08_dashboard_reference.sql',tested_at=tested_at,
                           case_id=case_id(kpi,spec),filter_json=json.dumps(spec,ensure_ascii=False,sort_keys=True),
                           sql_is_blank=str(value is None).lower(),value_unit='ratio' if kpi in ('K03','K04','K10') else 'count',
                           data_version=data_version,sql_operator=operator))
    for r in results['K01_K02_K03_TOTAL']:
        for k in ('k01','k02','k03'): add(k.upper(),dict(month=r['month_key'],agency='ALL'),r[k],'K01_K02_K03_TOTAL')
    for r in results['K01_K02_K03_AGENCY']:
        if r['agency_code'] in SAMPLE_AGENCIES:
            for k in ('k01','k02','k03'): add(k.upper(),dict(month=r['month_key'],agency_code=r['agency_code']),r[k],'K01_K02_K03_AGENCY')
    for r in results['K04_AGENCY_SHARE']:
        if r['agency_code'] in SAMPLE_AGENCIES:
            add('K04',dict(month=r['month_key'],agency_code=r['agency_code']),r['k04'],'K04_AGENCY_SHARE')
    for block in ('K06_K07_K08_TOTAL','K06_K07_K08_AGENCY'):
        for r in results[block]:
            if 'agency_code' in r and r['agency_code'] not in SAMPLE_AGENCIES: continue
            spec=dict(month=r['month_key'],**({'agency_code':r['agency_code']} if 'agency_code' in r else {'agency':'ALL'}))
            for k in ('k06','k07','k08'): add(k.upper(),spec,r[k],block)
    for block in ('K06_K07_CATEGORY','K06_K07_CATEGORY_AGENCY'):
        for r in results[block]:
            if (r['family'],r['category_code']) not in SAMPLE_CATEGORIES: continue
            if 'agency_code' in r and r['agency_code'] not in SAMPLE_AGENCIES: continue
            spec=dict(month=r['month_key'],family=r['family'],category_code=r['category_code'])
            if 'agency_code' in r: spec['agency_code']=r['agency_code']
            add('K06' if r['family']=='accessions' else 'K07',spec,r['events'],block)
    for r in results['K10_COVERAGE']:
        add('K10',dict(month=r['month_key'],family=r['family'],lookup_field=r['lookup_field']),r['k10'],'K10_COVERAGE')
    for r in results['UNKNOWN_CHECK']: add('UNKNOWN',dict(item=r['item']),r['value'],'UNKNOWN_CHECK')
    if len({r['case_id'] for r in output})!=len(output): raise ValueError('Reference case IDs are not unique')
    return output


def preserved_actuals(existing, reference, replaced_ids=()):
    by_id={r.get('case_id'):r for r in existing if r.get('case_id')}
    by_legacy={(r['kpi'],r['filters']):r for r in existing}
    actual=[]
    for row in reference:
        if row['case_id'] in replaced_ids: continue
        old=by_id.get(row['case_id']) or by_legacy.get((row['kpi'],row['filters']))
        if not old: continue
        if old.get('dax_value') or old.get('dax_is_blank'):
            if str(old.get('sql_value',''))!=str(row['sql_value']):
                raise ValueError('SQL changed for a filled DAX case; choose a fresh output directory to retain prior evidence')
            actual_version = old.get('dax_data_version') or (
                'UNKNOWN_PRIOR_ACTUAL_VERSION' if old.get('status') == 'STALE_VERSION' else old.get('data_version',''))
            actual.append({**old,'data_version':actual_version,
                           'operator':old.get('dax_operator',''),'report_version':old.get('dax_report_version',''),
                           'evidence':old.get('dax_evidence',''),'value_unit':old.get('dax_value_unit',''),
                           'display_decimals':old.get('dax_display_decimals','')})
    return actual


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,default=ROOT/'configs/.env.g3.local')
    parser.add_argument('--database',required=True)
    parser.add_argument('--output-dir',type=Path,default=ROOT/'reports/week4')
    parser.add_argument('--operator',default='TV3')
    parser.add_argument('--data-version',default='G3:'+ (ROOT/'handoff/TV3_G3/workforce_g3.dump.sha256').read_text().split()[0])
    parser.add_argument('--actuals',type=Path)
    parser.add_argument('--report-version', help='Exact PBIP/model commit to certify')
    args=parser.parse_args()
    out=args.output_dir; destination=out/'sql_dax_reference.csv'
    manifest_path=out/'sql_dax_manifest.json'
    expected_report_version=args.report_version
    if expected_report_version is None and manifest_path.exists():
        expected_report_version=json.loads(manifest_path.read_text(encoding='utf-8')).get('expected_report_version')
    if args.actuals and not expected_report_version:
        parser.error('--report-version is required when importing actuals into a run without a pinned report version')
    existing=rows(destination) if destination.exists() else []
    results={}; headers={}; definitions=blocks()
    with connect(args) as conn, conn.transaction():
        conn.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
        for name,query in definitions.items():
            cur=conn.execute(query); columns=[c.name for c in cur.description]
            headers[name]=columns
            results[name]=[dict(zip(columns,row,strict=True)) for row in cur.fetchall()]
        pg=conn.execute('SHOW server_version').fetchone()[0]
    now=datetime.now(UTC).isoformat()
    ref=references(results,args.data_version,args.operator,now)
    supplied=[]
    if args.actuals:
        supplied=rows(args.actuals)
        ids=[r['case_id'] for r in supplied]
        if len(ids)!=len(set(ids)): raise ValueError('Duplicate actual case_id')
    submitted={r['case_id']:r for r in supplied
               if any(str(r.get(key,'')).strip() for key in ('dax_value','dax_is_blank','operator','evidence'))}
    supplied=preserved_actuals(existing,ref,submitted)+list(submitted.values())
    final=reconcile(ref,supplied,expected_report_version)
    # Keep the original legacy CSV when it has filled rows that cannot be migrated
    # without losing filter provenance; users can use --output-dir for a new run.
    filled=[r for r in existing if r.get('dax_value') or r.get('status') in ('PASS','FAIL')]
    if filled and not all(r.get('case_id') for r in filled):
        raise ValueError('Filled legacy DAX evidence exists; choose a new --output-dir and migrate explicitly')
    out.mkdir(parents=True,exist_ok=True)
    for name,data in results.items(): write_csv(out/'sql_reference'/(name+'.csv'),data,headers[name])
    write_csv(destination,final)
    template=[{key:(r['case_id'] if key=='case_id' else r['data_version'] if key=='data_version' else '') for key in ACTUAL_COLUMNS}
              for r in ref if r['kpi']!='UNKNOWN']
    # The editable actuals template is never overwritten after initial creation.
    template_path=out/'sql_dax_actuals_template.csv'
    if not template_path.exists(): write_csv(template_path,template,list(ACTUAL_COLUMNS))
    manifest=dict(tested_at=now,operator=args.operator,database=args.database,postgres_version=pg,
                  declared_data_version=args.data_version,expected_report_version=expected_report_version,
                  reference_rows=len(ref),status_counts=dict(Counter(r['status'] for r in final)),
                  code_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
                  sql_sha256=hashlib.sha256((ROOT/'sql/08_dashboard_reference.sql').read_bytes()).hexdigest(),
                  code_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                               for p in (Path(__file__), ROOT/'evidence/TV3_week4/sql_dax_checks.py', ROOT/'etl/g2_pipeline.py')},
                  actuals_sha256=hashlib.sha256(args.actuals.read_bytes()).hexdigest() if args.actuals else None,
                  report_scope='PENDING_TV4_CONFIRMATION',independent_qa='PENDING_TV5')
    manifest_path.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Wrote',len(ref),'SQL references and',len(results),'result blocks;',manifest['status_counts'])


if __name__=='__main__': main()
