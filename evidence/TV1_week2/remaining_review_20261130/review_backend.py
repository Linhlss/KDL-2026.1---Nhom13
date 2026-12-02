import csv,json,hashlib,sys,subprocess,uuid,os
from pathlib import Path
from decimal import Decimal
import psycopg,duckdb
from psycopg import sql
BASE=Path('/private/tmp/nhom13-tv4-week1-20261130')
HERE=Path('/private/tmp/nhom13-week2-remaining-review-20261130')
RAW=Path('/Users/thao/Downloads/DW_BI_Nhom13_2_tai_lieu/Group13_HR_Management_Dataset')
read=lambda p:list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
inventory=[r for r in read(BASE/'docs/03_source_inventory.csv') if r['report_month']=='202504']
result={};counts=[];source_metrics=[];constraints=[]
def save(name,rows):
 with (HERE/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
with psycopg.connect(dbname='workforce_dw_g3_tv1',autocommit=True) as conn,duckdb.connect() as con:
 with conn.transaction():
  conn.execute('SET TRANSACTION READ ONLY');conn.execute("SET LOCAL statement_timeout='120s'")
  conn.execute("SET LOCAL work_mem='96MB'")
  schemas={r[0] for r in conn.execute('SELECT schema_name FROM information_schema.schemata')}
  assert {'raw_meta','staging','ref','ods','dw','mart','audit'}<=schemas
  result['schemas_verified']=sorted({'raw_meta','staging','ref','ods','dw','mart','audit'})
  cons=conn.execute("SELECT n.nspname,c.relname,k.contype,k.convalidated,pg_get_constraintdef(k.oid) FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname IN ('raw_meta','staging','ods','dw','mart','audit') ORDER BY 1,2,3,5").fetchall()
  constraints=[dict(schema=a,table=b,type=c,validated=d,definition=e) for a,b,c,d,e in cons]
  assert all(r['validated'] for r in constraints)
  assert not conn.execute("SELECT table_schema,table_name,column_name FROM information_schema.columns WHERE table_schema IN ('staging','ods','dw') AND column_name IN ('employee_id','employee_key')").fetchall()
  for item in inventory:
   family=item['family'];path=RAW/family/item['filename'];digest=hashlib.sha256(path.read_bytes()).hexdigest()
   assert digest==item['sha256']
   rec=conn.execute("SELECT file_id,filename,sha256,row_count FROM raw_meta.source_file WHERE family=%s AND report_month='202504' AND is_active AND status='LOADED'",(family,)).fetchall()
   assert len(rec)==1 and rec[0][1:]==(item['filename'],digest,int(item['row_count']))
   fid=rec[0][0];n=int(item['row_count'])
   tables=[('staging',family+'_record'),('ods','ods_'+family+'_record'),('dw','fact_employment_snapshot' if family=='employment' else 'fact_'+family)]
   for schema,table in tables:
    pk=[r for r in constraints if r['schema']==schema and r['table']==table and r['type']=='p']
    assert len(pk)==1 and '(file_id, source_row_ordinal)' in pk[0]['definition']
    measure='"count"::bigint' if schema=='staging' else 'count_value'
    count,first,last,total=conn.execute(sql.SQL('SELECT count(*),min(source_row_ordinal),max(source_row_ordinal),sum({}) FROM {} WHERE file_id=%s').format(sql.SQL(measure),sql.Identifier(schema,table)),(fid,)).fetchone()
    assert (count,first,last,total)==(n,1,n,n),(family,schema,count,first,last,total)
    counts.append(dict(family=family,layer=schema,table=table,rows=count,min_ordinal=first,max_ordinal=last,measure_sum=str(total),result='PASS'))
   timecol='snapshot_yyyymm' if family=='employment' else 'personnel_action_effective_date_yyyymm'
   raw=con.execute(f'''SELECT count(*),count(*) FILTER(WHERE count IS DISTINCT FROM '1'),
    count(*) FILTER(WHERE annualized_adjusted_basic_pay IS NULL),
    count(*) FILTER(WHERE trim(annualized_adjusted_basic_pay)=''),
    count(*) FILTER(WHERE upper(trim(annualized_adjusted_basic_pay))='REDACTED'),
    count(*) FILTER(WHERE {timecol}<>'202504'),count(*) FILTER(WHERE regexp_matches(occupational_series_code,'^0[0-9]'))
    FROM read_parquet(?)''',[str(path)]).fetchone()
   odstable=sql.Identifier('ods','ods_'+family+'_record');odstime='snapshot_yyyymm' if family=='employment' else 'effective_month'
   observed=conn.execute(sql.SQL('''SELECT count(*),count(*) FILTER(WHERE "count" IS DISTINCT FROM '1'),
    count(*) FILTER(WHERE pay_state='NULL'),count(*) FILTER(WHERE pay_state='EMPTY'),count(*) FILTER(WHERE pay_state='REDACTED'),
    count(*) FILTER(WHERE {}<>'202504'),count(*) FILTER(WHERE occupational_series_code~'^0[0-9]') FROM {} WHERE file_id=%s''').format(sql.Identifier(odstime),odstable),(fid,)).fetchone()
   assert raw==observed,(family,raw,observed)
   source_metrics.append(dict(family=family,sha256=digest,source_rows=n,pay_null=raw[2],pay_empty=raw[3],pay_redacted=raw[4],other_month=raw[5],occupation_leading_zero=raw[6],result='PASS'))
   # PK + validated FK + full 1..N key range above prove lineage key coverage.
   # Compare values on independent boundary ordinals to catch altered source ordering.
   ordinals=list(range(1,6))+list(range(n-4,n+1))
   expected=con.execute(f'''SELECT file_row_number+1,agency_code,"count",{timecol}
       FROM read_parquet(?,file_row_number=true) WHERE file_row_number+1 IN ({','.join(map(str,ordinals))}) ORDER BY file_row_number''',[str(path)]).fetchall()
   actual=conn.execute(sql.SQL('SELECT source_row_ordinal,agency_code,"count",{} FROM {} WHERE file_id=%s AND source_row_ordinal=ANY(%s) ORDER BY source_row_ordinal').format(sql.Identifier(timecol),odstable),(fid,ordinals)).fetchall()
   assert expected==actual,(family,'ordinal boundary rows')
   fact=tables[-1][1]
   monthkey='snapshot_month_key' if family=='employment' else 'effective_month_key'
   rawbusiness='snapshot_yyyymm' if family=='employment' else 'effective_month'
   bad=conn.execute(sql.SQL('''SELECT count(*) FROM {} f JOIN {} o USING(file_id,source_row_ordinal)
      WHERE f.file_id=%s AND (f.count_value IS DISTINCT FROM o.count_value OR f.agency_code IS DISTINCT FROM o.agency_code
      OR f.report_month_key::text IS DISTINCT FROM o.report_month OR f.{}::text IS DISTINCT FROM o.{})''').format(sql.Identifier('dw',fact),odstable,sql.Identifier(monthkey),sql.Identifier(rawbusiness)),(fid,)).fetchone()[0]
   assert bad==0,(family,'Fact values/time role mismatch',bad)
  result['layer_counts']=counts;result['raw_ods_checks']=source_metrics
  result['fact_rows_checked_april']=sum(int(x['source_rows']) for x in source_metrics)
  result['all_pk_fk_validated']=True;result['source_ordinals_boundary_checked']=30
  result['kpi_april']=conn.execute('''SELECT (SELECT sum(headcount) FROM mart.workforce_monthly WHERE month_key=202504),
    (SELECT sum(accessions) FROM mart.personnel_flows_monthly WHERE month_key=202504),
    (SELECT sum(separations) FROM mart.personnel_flows_monthly WHERE month_key=202504)''').fetchone()
  assert tuple(result['kpi_april'])==(2271969,7153,24088)
  log=conn.execute("SELECT family,job,expected_rows,actual_rows,status,count(*) FROM audit.load_run WHERE report_month='202504' GROUP BY 1,2,3,4,5 ORDER BY 1,2,5").fetchall()
  result['load_log_groups']=[dict(family=a,job=b,expected_rows=c,actual_rows=d,status=e,runs=f) for a,b,c,d,e,f in log]
  result['database_read_only']=conn.execute('SHOW transaction_read_only').fetchone()[0]
save('april_layer_counts.csv',counts);save('april_source_ods_metrics.csv',source_metrics);save('constraints_verified.csv',constraints)
print('PASS current database source/Staging/ODS/Fact/Mart for all 3 April files',flush=True)

# Restore the exact historical G2 aggregate dump into a new disposable DB.
dump=BASE/'handoff/TV3_G2/workforce_g2.dump';digest=hashlib.sha256(dump.read_bytes()).hexdigest()
assert digest==(BASE/'handoff/TV3_G2/workforce_g2.dump.sha256').read_text().split()[0]
name='nhom13_g2_review_'+uuid.uuid4().hex[:10]
with psycopg.connect(dbname='postgres',autocommit=True) as admin:
 admin.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(name)))
 try:
  p=subprocess.run(['pg_restore','--no-owner','--no-acl','--exit-on-error','--dbname',name,str(dump)],capture_output=True,text=True)
  (HERE/'g2_dump_restore.log').write_text(p.stdout+p.stderr);assert p.returncode==0,p.stderr
  with psycopg.connect(dbname=name,autocommit=True) as conn:
   tables=[('dw','dim_month',3),('dw','dim_agency',123),('dw','dim_action_category',14),('mart','workforce_monthly',114),('mart','personnel_flows_monthly',88)]
   for schema,table,n in tables:assert conn.execute(sql.SQL('SELECT count(*) FROM {}').format(sql.Identifier(schema,table))).fetchone()[0]==n
   measurements={}
   for label,condition in [('ALL','true'),('UNKNOWN','agency_key=0'),('AF',"agency_code='AF'")]:
    w=conn.execute('SELECT sum(headcount) FROM mart.workforce_monthly WHERE month_key=202504 AND '+condition).fetchone()[0]
    a,s=conn.execute('SELECT sum(accessions),sum(separations) FROM mart.personnel_flows_monthly WHERE month_key=202504 AND '+condition).fetchone()
    measurements[label]=[int(w),int(a),int(s)]
   assert measurements=={'ALL':[2271969,7153,24088],'UNKNOWN':[206687,1591,1936],'AF':[170447,270,1269]}
   result['historical_g2_dump']=dict(sha256=digest,bytes=dump.stat().st_size,restore='PASS',measurements=measurements,version_scope='Historical G2; do not compare its Unknown counts against the corrected current G3 dump')
 finally:admin.execute(sql.SQL('DROP DATABASE {} WITH (FORCE)').format(sql.Identifier(name)))
result['result']='PASS';result['limits']='Codex technical review delegated by TV1; not a TV5 signature, no new full raw load, no DAX execution or G2 gate signoff.'
(HERE/'backend_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=str))
print('PASS historical G2 dump restored; total/Unknown/AF SQL controls match TV4 evidence',flush=True)
