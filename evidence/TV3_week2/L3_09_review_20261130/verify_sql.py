from pathlib import Path
import csv,json,re,html,uuid,hashlib
import xml.etree.ElementTree as E
import psycopg
from psycopg import sql

BASE=Path('/private/tmp/nhom13-tv4-week1-20261130')
OUT=Path('/Users/thao/Downloads/DW_BI_Nhom13_2_tai_lieu/outputs/L3_09_completed_20261130')
DIAGRAM=OUT/'files/diagrams/09_dw_physical_overall.drawio'
tree=E.parse(DIAGRAM);cells={c.get('id'):c for c in tree.findall('.//mxCell')}
plain=lambda c:html.unescape(re.sub('<[^>]+>',' ',c.get('value','')))
mapping={
 'source_file':['raw_meta.source_file'], 'month':['dw.dim_month'], 'agency':['dw.dim_agency'],
 'category':['dw.dim_action_category'],
 'staging':['staging.employment_record','staging.accessions_record','staging.separations_record'],
 'ods':['ods.ods_employment_record','ods.ods_accessions_record','ods.ods_separations_record'],
 'fact_e':['dw.fact_employment_snapshot'],'fact_a':['dw.fact_accessions'],'fact_s':['dw.fact_separations'],
 'workforce':['mart.workforce_monthly'],'flows':['mart.personnel_flows_monthly'],
 'lookup':['ref.derived_lookup'],'label_review':['ref.label_review'],
 'audit_run':['audit.load_run'],'audit_dq':['audit.dq_issue'],'lookup_cov':['audit.lookup_coverage_snapshot'],
 'category_mart':['mart.personnel_flows_category_monthly'],'dq_mart':['mart.dq_coverage_monthly']}
name='nhom13_l309_'+uuid.uuid4().hex[:10];checked=[];constraints=[];metadata={}
with psycopg.connect(dbname='postgres',autocommit=True) as admin:
 admin.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(name)))
 try:
  with psycopg.connect(dbname=name,autocommit=True) as conn:
   for path in ['sql/01_create_schemas.sql','sql/00_raw_ref_ods_ddl.sql','sql/03_dw_ddl.sql','sql/04_create_marts.sql']:
    conn.execute('\n'.join(line for line in (BASE/path).read_text().splitlines() if not line.startswith('\\')))
   cols=conn.execute("SELECT table_schema,table_name,column_name,data_type FROM information_schema.columns WHERE table_schema IN ('raw_meta','staging','ods','ref','dw','mart','audit') ORDER BY table_schema,table_name,ordinal_position").fetchall()
   bytable={}
   for schema,table,col,dtype in cols:bytable.setdefault(schema+'.'+table,[]).append((col,dtype))
   all_tables={'.'.join(r) for r in conn.execute("SELECT schemaname,tablename FROM pg_tables WHERE schemaname IN ('raw_meta','staging','ods','ref','dw','mart','audit')")}
   assert all_tables=={t for ts in mapping.values() for t in ts},(all_tables,{t for ts in mapping.values() for t in ts})
   crows=conn.execute("SELECT n.nspname,c.relname,k.contype,pg_get_constraintdef(k.oid) FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname IN ('raw_meta','staging','ods','ref','dw','mart','audit') ORDER BY 1,2,3,4").fetchall()
   constraints=[dict(table=s+'.'+t,type=k,definition=d) for s,t,k,d in crows]
   for key,tables in mapping.items():
    label=plain(cells[key])
    for table in tables:
     short=table.split('.')[1]
     assert short in label,(key,table,'table name absent')
     pk=[r for r in constraints if r['table']==table and r['type']=='p']
     if pk:
      pkcols=re.search(r'PRIMARY KEY \(([^)]+)\)',pk[0]['definition'])[1].split(', ')
      assert 'PK ' in label and all(re.search(r'\b'+re.escape(f)+r'\b',label) for f in pkcols),(table,'missing PK labels')
     fks=[r for r in constraints if r['table']==table and r['type']=='f']
     for fk in fks:
      target=re.search(r'REFERENCES ([\w.]+)',fk['definition'])[1].split('.')[-1]
      assert target in label or (key in ['category_mart'] and target in ['dim_month','dim_agency','dim_action_category']),(table,target,'missing FK parent')
     selected=(table.startswith('dw.') or table.startswith('mart.'))
     for col,dtype in bytable[table]:
      if selected:assert re.search(r'\b'+re.escape(col)+r'\b',label),(table,col,'column missing from schematic')
      checked.append(dict(cell=key,table=table,column=col,sql_type=dtype,displayed=bool(re.search(r'\b'+re.escape(col)+r'\b',label)),full_column_check=selected))
   assert len([x for x in checked if x['table'].startswith('dw.')])==50
   assert conn.execute("SELECT count(*) FROM information_schema.views WHERE table_schema='audit' AND table_name='fk_lookup_coverage'").fetchone()[0]==1
   assert 'audit.fk_lookup_coverage' in plain(cells['lookup_cov'])
   index=conn.execute("SELECT indexdef FROM pg_indexes WHERE schemaname='ref' AND indexname='derived_ready_key'").fetchone()[0]
   assert 'UNIQUE' in index and 'READY' in index and 'Partial unique index' in plain(cells['lookup'])
   assert not [x for x in constraints if x['table'].startswith('dw.fact_') and x['type']=='f' and 'REFERENCES dw.fact_' in x['definition']]
   metadata=dict(tables=len(all_tables),dw_columns=sum(x['table'].startswith('dw.') for x in checked),mart_columns=sum(x['table'].startswith('mart.') for x in checked),primary_keys=sum(x['type']=='p' for x in constraints),foreign_keys=sum(x['type']=='f' for x in constraints),fact_count=3,dimension_count=3,mart_count=4,view='audit.fk_lookup_coverage',reference_partial_index=index)
 finally:admin.execute(sql.SQL('DROP DATABASE {} WITH (FORCE)').format(sql.Identifier(name)))
for filename,rows in [('diagram_sql_columns.csv',checked),('diagram_sql_constraints.csv',constraints)]:
 with (OUT/'evidence'/filename).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
result=dict(result='PASS',source_commit='ad9595c965cfd723ee2868e5156a68bc1ab8c2a4',private_drawio_sha256=hashlib.sha256(DIAGRAM.read_bytes()).hexdigest(),**metadata,
 scope='Physical schema source/export; not a new ETL run, business-reference approval or Power BI acceptance.',sql_database='Disposable DB initialized from unchanged main DDL then removed')
(OUT/'evidence/sql_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(result,ensure_ascii=False),flush=True)
