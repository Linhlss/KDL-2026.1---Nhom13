"""Review private KPI/mapping contracts against immutable main and disposable PostgreSQL."""
import argparse,csv,hashlib,importlib.util,json,sys,uuid
from pathlib import Path
from decimal import Decimal
from collections import Counter
import psycopg,duckdb
from psycopg import sql

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--base-checkout',type=Path,default=Path('/private/tmp/nhom13-tv4-week1-20261130'))
parser.add_argument('--package-dir',type=Path,default=Path('/Users/thao/Downloads/DW_BI_Nhom13_2_tai_lieu/outputs/TV1_week2_completed_20261130'))
parser.add_argument('--raw-dir',type=Path,default=Path('/Users/thao/Downloads/DW_BI_Nhom13_2_tai_lieu/Group13_HR_Management_Dataset'))
parser.add_argument('--database',default='workforce_dw_g3_tv1',help='Existing project DB, read only; temporary fixture DB is separate')
args=parser.parse_args()
BASE=args.base_checkout.resolve()
OUT=args.package_dir.resolve()
FILES=OUT/'files';EVIDENCE=OUT/'evidence'
RAW=args.raw_dir.resolve()
checks=[]
def check(name,details):
 checks.append(dict(check=name,result='PASS',details=details));print('PASS '+name,flush=True)
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(name,rows):
 with (EVIDENCE/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

kpis=read(FILES/'docs/02_kpi_dictionary.csv');byid={r['kpi_id']:r for r in kpis}
assert list(byid)==[f'K{i:02}' for i in range(1,11)]
for r in kpis:
 assert all(r[c] for c in ['definition_draft','source','source_fields','grain_explained','period_role','unit','filter_rule_draft','missing_and_limits','version','implementation_status','formula','eligible_rule','serving_table','sql_reference'])
assert byid['K05']['implementation_status']=='DISABLED_MISSING_DIMENSION'
assert byid['K09']['implementation_status']=='HIDDEN_PENDING_GROUP_RECONCILIATION'
for token in ['VERIFIED','COMPLETE','eligible_rows','official_matched_rows','0..1']:
 assert token in byid['K10']['formula'],token
assert 'dw_matched_rows' in byid['K10']['missing_and_limits']
assert 'BLANK' in byid['K02']['missing_and_limits'] and 'BLANK' in byid['K03']['missing_and_limits']
check('KPI_V1_CONTRACT','Ten KPI; explicit formula/eligibility/period/filter/missing/source/SQL; K05/K09 gated; K10 official numerator separated.')

sys.path.insert(0,str(BASE/'evidence/TV2_week2'))
spec=importlib.util.spec_from_file_location('private_mapping',FILES/'evidence/TV2_week2/source_mapping.py')
generator=importlib.util.module_from_spec(spec);spec.loader.exec_module(generator)
mapping=read(FILES/'docs/04_source_to_target_mapping.csv')
generated=list(generator.model(generator.read_csv(BASE/'docs/03_data_dictionary.csv')))
assert mapping==generated and len(mapping)==228
expected_classes=('ABBREVIATION','FORMATTING','TEXT_VARIANT','DOCUMENTED_RENAME','APOSTROPHE_REPAIR')
assert generator.BENIGN_REVIEW==expected_classes
dimrows=[r for r in mapping if r['target_table'] in ['dim_agency','dim_action_category']]
assert len(dimrows)==32
for r in dimrows:
 for token in ['READY','REVIEW','ref.label_review','HOLD_ORG_SCOPE','exactly one','exact raw code',*expected_classes]:assert token in r['transform_rule'],(r['target_column'],token)
 assert 'Load only a unique READY lookup' not in r['transform_rule']
for r in dimrows:
 if r['target_column'].endswith('_label'):assert 'proposed_display_label' in r['source_field']
 if r['target_column']=='verification_status':assert 'REVIEWED_TV2' in r['source_field']
oldmapping=read(BASE/'docs/04_source_to_target_mapping.csv')
diff=[dict(row=i,column=k,before=a[k],after=b[k]) for i,(a,b) in enumerate(zip(oldmapping,mapping),2) for k in a if a[k]!=b[k]]
save('mapping_changes.csv',diff)
check('MAPPING_REGENERATION',dict(rows=len(mapping),dim_rule_rows=len(dimrows),changed_cells=len(diff)))

name='nhom13_private_complete_'+uuid.uuid4().hex[:10]
fixture_results=[];k10_results=[];plans=[]
with psycopg.connect(dbname='postgres',autocommit=True) as admin:
 admin.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(name)))
 try:
  with psycopg.connect(dbname=name,autocommit=True) as conn:
   for rel in ['sql/01_create_schemas.sql','sql/00_raw_ref_ods_ddl.sql','sql/03_dw_ddl.sql','sql/04_create_marts.sql']:
    conn.execute('\n'.join(x for x in (BASE/rel).read_text().splitlines() if not x.startswith('\\')))
   cols=set(conn.execute('SELECT table_schema,table_name,column_name FROM information_schema.columns').fetchall())
   targets={(r['target_schema'],r['target_table'],r['target_column']) for r in mapping}
   assert targets<=cols,targets-cols
   dw={c for c in cols if c[0]=='dw'};assert dw<=targets and len(dw)==50
   for statement in dict.fromkeys(r['validation_sql'] for r in mapping):
    conn.execute('EXPLAIN (COSTS OFF) '+statement)
    plans.append(dict(result='PASS',validation_sql=statement))
   save('mapping_sql_plans.csv',plans)
   check('CURRENT_DDL_MAPPING',dict(rows=228,dw_columns=50,unique_sql=len(plans),missing_targets=0))

   # Hand-specified expected cases, not expectations computed by the ETL classifier.
   cases=[
    dict(case='READY',code='R1',status='READY',label='Original READY label',accept=True,state='MATCHED_DERIVED',display='Original READY label',verification='PARTIAL'),
    *[dict(case=x,code='B'+str(i),status='REVIEW',label='Old '+x,review=x,proposal='Reviewed '+x,accept=True,state='MATCHED_DERIVED',display='Reviewed '+x,verification='REVIEWED_TV2') for i,x in enumerate(expected_classes,1)],
    dict(case='HOLD',code='HOLD',status='REVIEW',label='Original',review='HOLD_ORG_SCOPE',proposal='Held',accept=False,state='UNKNOWN'),
    dict(case='UNREVIEWED',code='NO_REVIEW',status='REVIEW',label='Original',accept=False,state='UNKNOWN'),
    dict(case='UNKNOWN_CLASS',code='BAD_CLASS',status='REVIEW',label='Original',review='AUTO_ACCEPT',proposal='Unapproved',accept=False,state='UNKNOWN'),
    dict(case='EMPTY_READY_LABEL',code='EMPTY_R',status='READY',label='   ',accept=False,state='UNKNOWN'),
    dict(case='NULL_READY_LABEL',code='NULL_R',status='READY',label=None,accept=False,state='UNKNOWN'),
    dict(case='EMPTY_REVIEW_LABEL',code='EMPTY_B',status='REVIEW',label='Original',review='FORMATTING',proposal=' ',accept=False,state='UNKNOWN'),
    dict(case='NULL_REVIEW_LABEL',code='NULL_B',status='REVIEW',label='Original',review='TEXT_VARIANT',proposal=None,accept=False,state='UNKNOWN'),
    dict(case='DUPLICATE_BEFORE_FILTER',code='DUP',status='READY',label='First label',duplicate=True,accept=False,state='UNKNOWN'),
    dict(case='LEADING_ZERO',code='001',status='READY',label='Code 001',accept=True,state='MATCHED_DERIVED',display='Code 001',verification='PARTIAL'),
    dict(case='EXACT_WHITESPACE',code=' 001 ',no_lookup=True,accept=False,state='UNKNOWN'),
    dict(case='NULL_CODE',code=None,no_lookup=True,accept=False,state='NULL'),
    dict(case='EMPTY_CODE',code='',no_lookup=True,accept=False,state='EMPTY'),
    dict(case='SPACES_CODE',code='   ',no_lookup=True,accept=False,state='EMPTY'),
    dict(case='REDACTED_CODE',code=' redacted ',status='READY',label='Must not pass',accept=False,state='REDACTED'),
   ]
   N=len(cases);file_ids={}
   for index,family in enumerate(['employment','accessions','separations'],1):
    filename=family+'_202504_synthetic.parquet';digest=str(index)*64
    file_id=conn.execute("INSERT INTO raw_meta.source_file(family,report_month,version,filename,sha256,schema_hash,size_bytes,row_count,column_count,source_url,status) VALUES(%s,'202504','SYNTHETIC',%s,%s,'synthetic',1,%s,1,'synthetic://private-review','LOADED') RETURNING file_id",(family,filename,digest,N)).fetchone()[0]
    file_ids[family]=(file_id,filename,digest)
    for ordinal,c in enumerate(cases,1):
     common=['file_id','source_row_ordinal','report_month','count','count_value','agency_code','pay_state','dq_flags']
     vals=[file_id,ordinal,'202504','1',1,c['code'],'NULL',[]]
     if family=='employment':common+=['snapshot_yyyymm'];vals+=['202504']
     else:
      category='accession_category_code' if family=='accessions' else 'separation_category_code'
      common+=['personnel_action_effective_date_yyyymm','effective_month',category];vals+=['202503','202503',c['code']]
     conn.execute(sql.SQL('INSERT INTO {} ({}) VALUES ({})').format(sql.Identifier('ods','ods_'+family+'_record'),sql.SQL(',').join(map(sql.Identifier,common)),sql.SQL(',').join(sql.Placeholder() for _ in vals)),vals)
   for relation in ['agency','accession_category','separation_category']:
    for c in cases:
     if c.get('no_lookup'):continue
     conn.execute("INSERT INTO ref.derived_lookup(relation,report_month,code,label,provenance,load_status) VALUES(%s,'202504',%s,%s,'SYNTHETIC_REVIEW',%s)",(relation,c['code'],c['label'],c['status']))
     if c.get('duplicate'):
      conn.execute("INSERT INTO ref.derived_lookup(relation,report_month,code,label,provenance,load_status) VALUES(%s,'202504',%s,'Second row','SYNTHETIC_REVIEW','UNKNOWN')",(relation,c['code']))
     if c.get('review'):
      conn.execute("INSERT INTO ref.label_review VALUES(%s,'202504',%s,%s,%s)",(relation,c['code'],c['review'],c.get('proposal')))
   sys.path.insert(0,str(BASE/'etl'));from g2_model import build_model
   with conn.transaction():first=build_model(conn,'202504')
   for family,fact in [('employment','fact_employment_snapshot'),('accessions','fact_accessions'),('separations','fact_separations')]:
    for prefix,dim in [('agency','dim_agency')]+([] if family=='employment' else [('category','dim_action_category')]):
     query=sql.SQL('SELECT f.source_row_ordinal,f.{code},f.{state},f.{key},d.{label},d.verification_status FROM {} f LEFT JOIN {} d ON f.{key}=d.{key} ORDER BY f.source_row_ordinal').format(sql.Identifier('dw',fact),sql.Identifier('dw',dim),code=sql.Identifier(prefix+'_code'),state=sql.Identifier(prefix+'_lookup_state'),key=sql.Identifier(prefix+'_key'),label=sql.Identifier(prefix+'_label'))
     actual=conn.execute(query).fetchall();assert len(actual)==N
     for c,(ordinal,raw,state,key,label,verification) in zip(cases,actual):
      assert (raw,state,key!=0)==(c['code'],c['state'],c['accept']),(family,prefix,c,raw,state,key)
      if c['accept']:assert (label,verification)==(c['display'],c['verification']),(c,label,verification)
      fixture_results.append(dict(family=family,dimension=prefix,case=c['case'],expected_state=c['state'],actual_state=state,key_is_known=key!=0,result='PASS'))
    assert first['facts'][family]['rows']==N and first['facts'][family]['measure_sum']==N
   assert tuple(first['marts'][x] for x in ['headcount','accessions','separations'])==(N,N,N)
   keys=conn.execute('SELECT agency_key,month_key,agency_code FROM dw.dim_agency ORDER BY 1').fetchall()
   with conn.transaction():second=build_model(conn,'202504')
   assert second==first and keys==conn.execute('SELECT agency_key,month_key,agency_code FROM dw.dim_agency ORDER BY 1').fetchall()
   assert conn.execute('SELECT count(*) FROM dw.fact_accessions WHERE report_month_key=202504 AND effective_month_key=202503').fetchone()[0]==N
   save('lookup_contract_cases.csv',fixture_results)
   check('LOOKUP_AND_LINEAGE_FIXTURES',dict(synthetic_cases=N,assertions=len(fixture_results),families=3,rerun_stable=True,report_effective_separate=True))

   # Actual audit view, exercising valid/partial/sample/missing/zero/hash boundaries.
   file_id,filename,digest=file_ids['employment']
   k10cases=[('VALID','VERIFIED','COMPLETE',3,2,Decimal('66.666667')),
    ('REAL_ZERO','VERIFIED','COMPLETE',3,0,Decimal('0.000000')),
    ('ZERO_ELIGIBLE','VERIFIED','COMPLETE',0,0,None),
    ('PARTIAL_COMPLETE','PARTIAL','COMPLETE',3,2,None),
    ('SAMPLE','PARTIAL','SAMPLE',3,None,None),
    ('NOT_CHECKED','PARTIAL','NOT_CHECKED',3,None,None)]
   for label,status,coverage,eligible,matched,expected in k10cases:
    conn.execute('INSERT INTO audit.lookup_coverage_snapshot VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)',('employment','202504',filename,digest,label,status,coverage,eligible,matched))
    value=conn.execute('SELECT coverage_pct FROM audit.fk_lookup_coverage WHERE lookup_field=%s',(label,)).fetchone()[0]
    assert value==expected,(label,value,expected)
    k10_results.append(dict(case=label,expected=str(expected),actual=str(value),result='PASS'))
   conn.execute('INSERT INTO audit.lookup_coverage_snapshot VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)',('employment','202504',filename,'f'*64,'WRONG_HASH','VERIFIED','COMPLETE',3,3))
   assert conn.execute("SELECT count(*) FROM audit.fk_lookup_coverage WHERE lookup_field='WRONG_HASH'").fetchone()[0]==0
   k10_results.append(dict(case='WRONG_HASH',expected='not exposed',actual='not exposed',result='PASS'))
   conn.execute('UPDATE raw_meta.source_file SET is_active=false WHERE file_id=%s',(file_id,))
   assert conn.execute('SELECT count(*) FROM audit.fk_lookup_coverage').fetchone()[0]==0
   k10_results.append(dict(case='INACTIVE_FILE',expected='not exposed',actual='not exposed',result='PASS'))
   conn.execute("UPDATE raw_meta.source_file SET is_active=true,status='REGISTERED' WHERE file_id=%s",(file_id,))
   assert conn.execute('SELECT count(*) FROM audit.fk_lookup_coverage').fetchone()[0]==0
   k10_results.append(dict(case='NOT_LOADED',expected='not exposed',actual='not exposed',result='PASS'))
   save('k10_boundary_cases.csv',k10_results)
   check('K10_RUNTIME_BOUNDARIES',dict(cases=len(k10_results),zero_differs_from_blank=True,percent_units_verified=True))
 finally:
  admin.execute(sql.SQL('DROP DATABASE {} WITH (FORCE)').format(sql.Identifier(name)))

# SQL reference is read from unchanged main. Check runtime numbers against raw controls.
live={}
with psycopg.connect(dbname=args.database,autocommit=True) as conn:
 with conn.transaction():
  conn.execute('SET TRANSACTION READ ONLY');conn.execute("SET LOCAL statement_timeout='90s'")
  for block in (BASE/'sql/08_dashboard_reference.sql').read_text().split('-- name: ')[1:]:
   label,stmt=block.split('\n',1);cur=conn.execute(stmt)
   names=[c.name for c in cur.description];live[label]=[dict(zip(names,row)) for row in cur.fetchall()]
  april=next(r for r in live['K01_K02_K03_TOTAL'] if r['month_key']==202504)
  march=next(r for r in live['K01_K02_K03_TOTAL'] if r['month_key']==202503)
  assert (april['k01'],april['k02'])==(2271969,-17223) and march['k02'] is None and march['k03'] is None
  assert abs(april['k03']-Decimal(-17223)/Decimal(2289192))<Decimal('0.000001')
  af=next(r for r in live['K01_K02_K03_AGENCY'] if r['month_key']==202504 and r['agency_code']=='AF')
  assert (af['k01'],af['k02'])==(170447,-1303)
  event=next(r for r in live['K06_K07_K08_TOTAL'] if r['month_key']==202504)
  assert (event['k06'],event['k07'],event['k08'])==(7153,24088,-16935)
  coverage=live['K10_COVERAGE']
  assert len(coverage)==104 and sum(r['k10'] is not None for r in coverage)==2
  assert all(r['k10'] is None for r in coverage if r['month_key']==202504)
  assert all(r['month_key']==202503 for r in coverage if r['k10'] is not None)
  check('CURRENT_SQL_KPI_RESULTS',dict(sql_blocks=len(live),headcount_april=2271969,headcount_change=-17223,event_difference=-16935,AF_change=-1303,K10_checks=104,K10_published=2,project_database_read_only=True))
  save('sql_kpi_summary.csv',[dict(month=r['month_key'],headcount=str(r['k01']),change=str(r['k02']),mom_ratio=str(r['k03'])) for r in live['K01_K02_K03_TOTAL']])
with duckdb.connect() as con:
 controls=[]
 for family,month in [('employment','202503'),('employment','202504'),('accessions','202504'),('separations','202504')]:
  version='v4' if family=='employment' else 'v5';p=RAW/family/f'{family}_{month}_{version}.parquet'
  n,s,bad=con.execute("SELECT count(*),sum(try_cast(count AS bigint)),count(*) FILTER(WHERE count IS DISTINCT FROM '1') FROM read_parquet(?)",[str(p)]).fetchone()
  assert n==s and bad==0
  controls.append(dict(family=family,month=month,rows=n,sum_count=s,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
 assert [r['rows'] for r in controls]==[2289192,2271969,7153,24088]
 save('raw_controls.csv',controls)
check('DIRECT_RAW_CONTROL','Four source files read directly; April example and previous snapshot agree with SQL.')

result=dict(result='PASS',tasks={'L1-08':'PASS','L2-09':'PASS'},review_date='2026-11-30',
 reviewer='Codex theo ủy quyền TV1',source_commit='ad9595c965cfd723ee2868e5156a68bc1ab8c2a4',checks=checks,
 counts=dict(mapping_rows=228,dw_columns=50,sql_plans=len(plans),lookup_assertions=len(fixture_results),K10_boundaries=len(k10_results)),
 limits=['PASS định nghĩa KPI và mapping; chưa nghiệm thu DAX/PBIX, K05/K09 vẫn tắt, public vẫn hoãn.',
  'Không tạo xác nhận nhận bàn giao của TV3/TV4/TV5; issue #18 còn điều kiện handoff riêng.',
  'Database dự án chỉ đọc; database thử đã xóa; repo không sửa.'])
(EVIDENCE/'completion_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=str))
print(json.dumps(result['counts']),flush=True)
