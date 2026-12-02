import csv,json,sys,time,uuid
from pathlib import Path
from collections import Counter
import psycopg
from psycopg import sql
ROOT=Path('/private/tmp/nhom13-tv4-week1-20261130')
OUT=Path('/private/tmp/nhom13-week2-review-20261130')
read=lambda name:list(csv.DictReader((ROOT/name).open(encoding='utf-8-sig',newline='')))
mapping=read('docs/04_source_to_target_mapping.csv')
def save(name,rows):
 with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
name='nhom13_w2_review_'+uuid.uuid4().hex[:10]
results={}
with psycopg.connect(dbname='postgres',autocommit=True) as admin:
 admin.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(name)))
 try:
  with psycopg.connect(dbname=name,autocommit=True) as conn:
   for rel in ['sql/01_create_schemas.sql','sql/00_raw_ref_ods_ddl.sql','sql/03_dw_ddl.sql','sql/04_create_marts.sql']:
    text='\n'.join(x for x in (ROOT/rel).read_text().splitlines() if not x.startswith('\\'))
    conn.execute(text)
   cols={(s,t,c) for s,t,c in conn.execute("SELECT table_schema,table_name,column_name FROM information_schema.columns")}
   absent=[];blank_required=[];plans=[]
   required=['source_family','source_field','source_dtype','target_schema','target_table','target_column','transform_rule','nullable_rule','redacted_rule','source_time_role','lookup_rule','validation_sql','owner']
   for index,row in enumerate(mapping,2):
    target=(row['target_schema'],row['target_table'],row['target_column'])
    if target not in cols:absent.append(dict(row=index,target='.'.join(target)))
    missing=[k for k in required if not row.get(k)]
    if missing:blank_required.append(dict(row=index,fields=missing))
   for statement in dict.fromkeys(r['validation_sql'] for r in mapping):
    try:conn.execute('EXPLAIN (COSTS OFF) '+statement);plans.append(dict(sql=statement,result='PASS',error=''))
    except Exception as e:plans.append(dict(sql=statement,result='FAIL',error=str(e)))
   physical_dw={x for x in cols if x[0]=='dw'}
   mapped={(r['target_schema'],r['target_table'],r['target_column']) for r in mapping}
   results.update(ddl_database='Disposable current-main DDL; dropped after review',mapping_rows=len(mapping),
     mapping_absent_targets=absent,mapping_blank_required=blank_required,unique_sql=len(plans),sql_plan_failures=[p for p in plans if p['result']!='PASS'],
     physical_dw_columns=len(physical_dw),unmapped_dw_columns=sorted(physical_dw-mapped))
   save('mapping_sql_plans.csv',plans)
   constraints=conn.execute("SELECT n.nspname,c.relname,k.contype,pg_get_constraintdef(k.oid) FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname IN ('raw_meta','ods','dw') ORDER BY 1,2,3,4").fetchall()
   save('current_ddl_constraints.csv',[dict(schema=a,table=b,type=c,definition=d) for a,b,c,d in constraints])
   results['source_erd_constraints']=[dict(schema=a,table=b,type=c,definition=d) for a,b,c,d in constraints if a in ['raw_meta','ods'] and c in ['p','f','u']]
 finally:admin.execute(sql.SQL('DROP DATABASE {} WITH (FORCE)').format(sql.Identifier(name)))

# Existing project database is only read, in an explicitly read-only transaction.
with psycopg.connect(dbname='workforce_dw_g3_tv1',autocommit=True) as conn:
 with conn.transaction():
  conn.execute('SET TRANSACTION READ ONLY')
  conn.execute("SET LOCAL statement_timeout='90s'")
  conn.execute("SET LOCAL work_mem='96MB'")
  results['database_read_only']=conn.execute('SHOW transaction_read_only').fetchone()[0]
  monthly=conn.execute('SELECT month_key,sum(headcount) FROM mart.workforce_monthly GROUP BY 1 ORDER BY 1').fetchall()
  flows=conn.execute('SELECT month_key,sum(accessions),sum(separations) FROM mart.personnel_flows_monthly GROUP BY 1 ORDER BY 1').fetchall()
  results['monthly_headcount']=monthly;results['monthly_events']=flows
  results['k10_status']=conn.execute('SELECT lookup_status,reference_coverage,count(*),count(official_matched_rows) FROM mart.dq_coverage_monthly GROUP BY 1,2 ORDER BY 1,2').fetchall()
  results['benign_labels_loaded']=conn.execute("SELECT verification_status,count(*) FROM dw.dim_agency GROUP BY 1 ORDER BY 1").fetchall()
  results['physical_mapping_target_missing_in_project_db']=[dict(row=i,target='.'.join((r['target_schema'],r['target_table'],r['target_column']))) for i,r in enumerate(mapping,2) if not conn.execute('SELECT EXISTS(SELECT 1 FROM information_schema.columns WHERE table_schema=%s AND table_name=%s AND column_name=%s)',(r['target_schema'],r['target_table'],r['target_column'])).fetchone()[0]]
  results['lineage_fk_health']=[]
  for family,fact in [('employment','fact_employment_snapshot'),('accessions','fact_accessions'),('separations','fact_separations')]:
   row=conn.execute(sql.SQL('SELECT count(*),count(*) FILTER(WHERE f.count_value IS DISTINCT FROM 1),count(*) FILTER(WHERE o.file_id IS NULL) FROM {} f LEFT JOIN {} o USING(file_id,source_row_ordinal)').format(sql.Identifier('dw',fact),sql.Identifier('ods','ods_'+family+'_record'))).fetchone()
   results['lineage_fk_health'].append(dict(family=family,fact_rows=row[0],non_one_count=row[1],orphan_ods_rows=row[2]))
  results['kpi_reference_sql']=[]
  text=(ROOT/'sql/08_dashboard_reference.sql').read_text()
  for block in text.split('-- name: ')[1:]:
   label,stmt=block.split('\n',1)
   cur=conn.execute(stmt); rows=cur.fetchall()
   results['kpi_reference_sql'].append(dict(name=label,rows=len(rows),result='PASS'))

(OUT/'database_review.json').write_text(json.dumps(results,ensure_ascii=False,indent=2,default=str))
print(json.dumps({k:v for k,v in results.items() if k not in ['source_erd_constraints','sql_plan_failures']},ensure_ascii=False,default=str),flush=True)
