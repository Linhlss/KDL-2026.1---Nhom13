import csv, hashlib, json, sys, time
from pathlib import Path
from collections import Counter
import duckdb, pyarrow.parquet as pq

CHECKOUT=Path('/private/tmp/nhom13-tv4-week1-20261130')
RAW=Path('/Users/thao/Downloads/DW_BI_Nhom13_2_tai_lieu/Group13_HR_Management_Dataset')
OUT=Path('/private/tmp/nhom13-week2-review-20261130')
sys.path.insert(0,str(CHECKOUT/'evidence/TV2_week2'))
import source_baseline as baseline
import audit_relationships as audit

def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(p,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

files=baseline.paths(RAW)
inventory,schemas=baseline.make_inventory(files)
references,labels,dated=audit.load_reference(CHECKOUT/'data/reference/opm_lookup_g2.csv')
with duckdb.connect() as con:
 regenerated,exceptions,lookup=audit.scan(con,files,schemas,inventory,references,labels,dated)
 expected=read(CHECKOUT/'docs/04_relationship_audit.csv')
 key=lambda x:(x['relation'],x['scope'])
 wanted={key(r):r for r in expected}
 mismatches=[]; cells=0
 for row in regenerated:
  for col,val in row.items():
   cells+=1
   if str(val)!=wanted[key(row)][col]:mismatches.append(dict(relation=row['relation'],scope=row['scope'],column=col,expected=wanted[key(row)][col],actual=val))
 save(OUT/'audit_regenerated.csv',regenerated)
 independent=[]
 def state(cols):
  return "CASE WHEN "+' OR '.join(f'{x} IS NULL' for x in cols)+" THEN 'null' WHEN "+' OR '.join(f"trim({x})=''" for x in cols)+" THEN 'empty' WHEN "+' OR '.join(f"upper(trim({x}))='REDACTED'" for x in cols)+" THEN 'redacted' ELSE 'present' END"
 for (family,month),path in files.items():
  for relation,(keys,label,_) in audit.RELATIONS.items():
   if not set(keys)<=schemas[family,month].keys():continue
   qkeys=[baseline.identifier(k) for k in keys]; names=', '.join(qkeys)
   label_expr=baseline.identifier(label) if label else 'NULL::VARCHAR'
   stmt=f'''WITH b AS (SELECT {names}, {label_expr} AS observed_label, {state(qkeys)} AS key_state,
     {state([label_expr])} AS label_state FROM read_parquet(?)),
     g AS (SELECT {names},key_state,count(*) n,count(DISTINCT observed_label) FILTER(WHERE label_state='present') labels
     FROM b GROUP BY {names},key_state)
     SELECT (SELECT count(*) FROM b) tested_rows,
      (SELECT count(*) FROM b WHERE key_state='present') eligible_rows,
      (SELECT count(*) FROM b WHERE key_state='null') null_rows,
      (SELECT count(*) FROM b WHERE key_state='empty') empty_rows,
      (SELECT count(*) FROM b WHERE key_state='redacted') redacted_rows,
      (SELECT count(*) FROM g WHERE key_state='present') distinct_keys_exact,
      (SELECT count(*) FROM g WHERE key_state='present' AND labels>1) keys_with_multiple_labels,
      (SELECT count(*) FROM g WHERE key_state='present' AND labels=0) keys_without_observed_label'''
   cur=con.execute(stmt,[str(path)])
   result=dict(zip([x[0] for x in cur.description],cur.fetchone()))
   compare={k:v for k,v in result.items() if label or k not in ['keys_with_multiple_labels','keys_without_observed_label']}
   bad={k:[wanted[relation,f'{family}/{month}'][k],v] for k,v in compare.items() if str(v)!=wanted[relation,f'{family}/{month}'][k]}
   independent.append(dict(relation=relation,scope=f'{family}/{month}',metrics_checked=len(compare),result='FAIL' if bad else 'PASS',differences=json.dumps(bad)))
 save(OUT/'audit_independent_metrics.csv',independent)
 # Independent raw KPI controls, without any Mart, join, or saved report as the input.
 raw_kpis=[]
 for (family,month),path in files.items():
  timecol='snapshot_yyyymm' if family=='employment' else 'personnel_action_effective_date_yyyymm'
  r=con.execute(f'''SELECT count(*),sum(try_cast(count AS bigint)),count(*) FILTER(WHERE count IS DISTINCT FROM '1'),
      count(*) FILTER(WHERE {timecol} IS DISTINCT FROM ?) FROM read_parquet(?)''',[month,str(path)]).fetchone()
  raw_kpis.append(dict(family=family,month=month,records=r[0],sum_count=r[1],non_one_count=r[2],time_diff_rows=r[3]))
 save(OUT/'raw_kpi_controls.csv',raw_kpis)
 # Mapping source coverage against the actual Parquet schema.
 mapping=read(CHECKOUT/'docs/04_source_to_target_mapping.csv')
 coverage=[]
 for family in baseline.FAMILIES:
  fields=schemas[family,'202504']
  mapped={r['source_field'] for r in mapping if r['source_family']==family}
  for field,dtype in fields.items():
   coverage.append(dict(family=family,source_field=field,dtype=dtype,mapped=field in mapped))
 save(OUT/'mapping_raw_field_coverage.csv',coverage)

summary=dict(checkout_sha='ad9595c965cfd723ee2868e5156a68bc1ab8c2a4',files=len(inventory),rows=sum(r['row_count'] for r in inventory),
 bytes=sum(r['size_bytes'] for r in inventory),audit_scopes=len(regenerated),audit_cells_compared=cells,audit_mismatches=mismatches,
 independent_scopes=len(independent),independent_failures=[r for r in independent if r['result']!='PASS'],
 audit_statuses=dict(Counter(r['status'] for r in regenerated)),raw_kpis=raw_kpis,
 mapping_raw_fields=len(coverage),mapping_raw_fields_not_listed=[r for r in coverage if not r['mapped']])
(OUT/'source_review.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in summary.items() if k not in ['raw_kpis','mapping_raw_fields_not_listed']},ensure_ascii=False),flush=True)
print('Raw source fields not individually mapped:',len(summary['mapping_raw_fields_not_listed']),flush=True)
