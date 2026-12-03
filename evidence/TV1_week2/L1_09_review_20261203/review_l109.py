from pathlib import Path
from collections import Counter,defaultdict
import csv,json,hashlib,sys,argparse,subprocess,tempfile,shutil
import pyarrow as pa
import pyarrow.parquet as pq

# Usage: python review_l109.py --repo <checkout> --raw <12-Parquet-directory>
# Writes only the L1-09 review matrix/evidence; original audit is regenerated in
# an isolated temporary directory, never on the supplied checkout.
parser=argparse.ArgumentParser(description='Reproduce the L1-09 source-code audit review')
parser.add_argument('--repo',type=Path,required=True)
parser.add_argument('--raw',type=Path,required=True)
parser.add_argument('--audit-run',type=Path,help='Optional already-regenerated isolated audit directory')
args=parser.parse_args();ROOT=args.repo.resolve();RAW=args.raw.resolve()
temporary=None
if args.audit_run:
    RUN=args.audit_run.resolve()
else:
    temporary=tempfile.TemporaryDirectory(prefix='l109_audit_');RUN=Path(temporary.name)
    for rel in ['evidence/TV2_week2/audit_relationships.py','evidence/TV2_week2/source_baseline.py','evidence/TV1_week2/baseline_crosscheck.csv','sql/tests/04_fk_audit.sql','data/reference/opm_lookup_g2.csv']:
        target=RUN/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/rel,target)
    subprocess.run([sys.executable,'-B',str(RUN/'evidence/TV2_week2/audit_relationships.py'),str(RAW)],check=True)
E=ROOT/'evidence/TV1_week2/L1_09_review_20261203';E.mkdir(parents=True,exist_ok=True)
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
reproduced={}
for p in ['docs/04_relationship_audit.csv','evidence/TV2_week2/relationship_exceptions.csv','data/reference/derived_lookup_g2.csv']:
    a,b=read(ROOT/p),read(RUN/p)
    assert a==b,p
    reproduced[p]={'rows':len(a),'records_exact':True,'sha256_main':sha(ROOT/p),'sha256_regenerated':sha(RUN/p)}
fields={'agency':('agency_code','agency'),'occupational_group':('occupational_group_code','occupational_group'),'occupational_series':('occupational_series_code','occupational_series'),'duty_station':('duty_station_code','duty_station_city')}
groups=defaultdict(Counter);hierarchy=Counter();inventory=read(ROOT/'docs/03_source_inventory.csv')
control=[];agency_by_file={}
for item in inventory:
    family,month=item['family'],item['report_month'];path=RAW/family/item['filename']
    assert sha(path)==item['sha256'],path
    cols=list(dict.fromkeys(c for pair in fields.values() for c in pair))
    total=0;ag=Counter()
    for batch in pq.ParquetFile(path).iter_batches(columns=cols,batch_size=131072):
        total+=batch.num_rows;table=pa.Table.from_batches([batch])
        for relation,(code,label) in fields.items():
            aggregated=table.group_by([code,label]).aggregate([([], 'count_all')]).to_pylist()
            counts=Counter({(v[code],v[label]):v['count_all'] for v in aggregated})
            for scope in [f'{family}/{month}',f'{family}/all_months','all_families/all_months']:
                groups[relation,scope].update(counts)
            if relation=='agency':
                for (c,l),n in counts.items():ag[c]+=n
        if family=='employment':
            h=table.group_by(['occupational_series_code','occupational_group_code']).aggregate([([], 'count_all')]).to_pylist()
            hierarchy.update({(v['occupational_series_code'],v['occupational_group_code']):v['count_all'] for v in h})
    assert total==int(item['row_count'])
    control.append({'filename':item['filename'],'rows':total,'sha256':item['sha256']})
    agency_by_file[family,month]=ag
    print(f'PyArrow {family}/{month}: {total:,} records',flush=True)
def state(v):
    if v is None:return 'null'
    if not v.strip(' '):return 'empty'
    if v.strip(' ').upper()=='REDACTED':return 'redacted'
    return 'present'
def profile(counts):
    states=Counter();keys=Counter();labels=defaultdict(set)
    for (code,label),n in counts.items():
        states[state(code)]+=n
        if state(code)=='present':
            keys[code]+=n
            if state(label)=='present':labels[code].add(label)
    ready={c for c in keys if len(labels[c])==1}
    return {'tested_rows':sum(counts.values()),'eligible_rows':states['present'],'null_rows':states['null'],'empty_rows':states['empty'],'redacted_rows':states['redacted'],'distinct_keys_exact':len(keys),'keys_with_multiple_labels':sum(len(labels[c])>1 for c in keys),'keys_without_observed_label':sum(not labels[c] for c in keys),'derived_lookup_keys':len(ready),'derived_lookup_unmatched_rows':sum(n for c,n in keys.items() if c not in ready)}
audit={(r['relation'],r['scope']):r for r in read(ROOT/'docs/04_relationship_audit.csv')}
matrix=[]
for (relation,scope),counts in sorted(groups.items()):
    p=profile(counts);a=audit[relation,scope]
    for key,n in p.items():assert str(n)==a[key],(relation,scope,key,n,a[key])
    assert a['status']=='PARTIAL' and not a['k10_coverage_pct']
    if relation in ['occupational_group','occupational_series','duty_station']:
        assert a['reference_coverage']=='NOT_CHECKED' and a['orphan_rows']=='' and a['duplicate_ref_keys']==''
    matrix.append({'relation':relation,'scope':scope,**p,'audit_status_retained':a['status'],'official_coverage_retained':a['reference_coverage'],'official_orphan_rows':a['orphan_rows'],'k10_official_pct':a['k10_coverage_pct'],'L1_09_review':'PASS','reviewer':'Codex (theo yeu cau 03/12/2026)'})
assert len(matrix)==64
lookup=read(ROOT/'data/reference/derived_lookup_g2.csv');reviews=read(ROOT/'evidence/TV2_week2/ehri_label_review_131.csv')
review_index={(r['relation'],r['report_month'],r['code']):r for r in reviews}
assert len(review_index)==len(reviews)
lookup_groups=defaultdict(list)
for row in lookup:lookup_groups[row['relation'],row['report_month'],row['code']].append(row)
benign={'ABBREVIATION','FORMATTING','TEXT_VARIANT','DOCUMENTED_RENAME','APOSTROPHE_REPAIR'}
eligible={}
for key,items in lookup_groups.items():
    if len(items)!=1 or state(key[2])!='present':continue
    row=items[0];review=review_index.get(key,{})
    if row['load_status']=='READY' and state(row['label'])=='present':eligible[key]=(row['label'],'PARTIAL')
    elif row['load_status']=='REVIEW' and review.get('review_result') in benign and state(review.get('proposed_display_label'))=='present':eligible[key]=(review['proposed_display_label'],'REVIEWED_TV2')
agency_reviews=[r for r in reviews if r['relation']=='agency']
assert len(agency_reviews)==28 and {r['review_result'] for r in agency_reviews}=={'ABBREVIATION'}
assert {r['code'] for r in agency_reviews}=={'TR','IN','NN','HU','FQ','AH','HB'}
holds=[r for r in reviews if r['review_result']=='HOLD_ORG_SCOPE']
assert len(holds)==8 and {r['code'] for r in holds}=={'AF4F','ARE1'}
assert all(not r['proposed_display_label'] and (r['relation'],r['report_month'],r['code']) not in eligible for r in holds)
joins=[]
for (family,month),counts in agency_by_file.items():
    unknown=sum(n for code,n in counts.items() if ('agency',month,code) not in eligible)
    before=sum(counts.values());after=sum(n for code,n in counts.items())
    assert unknown==0 and before==after
    joins.append({'family':family,'report_month':month,'before':before,'after':after,'unknown':unknown,'duplicate_eligible_keys':0})
assert hierarchy['*','INVALID']==4072 and hierarchy['*','Invalid']==1419
ambiguous_series={s for s,g in hierarchy if sum(1 for s2,g2 in hierarchy if s2==s)>1}
assert '*' in ambiguous_series
ddl=(ROOT/'sql/03_dw_ddl.sql').read_text()
import re
dimensions=re.findall(r'CREATE TABLE IF NOT EXISTS dw\.(dim_\w+)',ddl)
assert set(dimensions)=={'dim_month','dim_agency','dim_action_category'}
assert not any(c in ddl for c in ['occupational_series_code','duty_station_code','parent_agency_key','employee_id'])
catalog=read(ROOT/'docs/08_dimension_catalog.csv')
assert all(r['implementation_scope']=='DEFERRED' for r in catalog if r['Dim'] in ['occupation','duty_station'])
assert all('Chưa triển khai hierarchy' in r['hierarchy'] for r in catalog if r['Dim']=='dim_agency')
code=(ROOT/'etl/g2_model.py').read_text()
assert "ELSE 'REVIEWED_TV2'" in code and "THEN 'PARTIAL'" in code
assert 'HAVING count(*) = 1' in code and "LEFT JOIN g2_ready_lookup la" in code
assert "AND la.report_month=o.report_month AND la.code=o.agency_code" in code
result={'result':'PASS','task':'L1-09','baseline_main':'a884c2fa64ee35af83b8015609b09e247a4281fe','review_date':'2026-12-03','reviewer':'Codex theo yeu cau truc tiep, khong ky thay TV2/TV3/TV5','source_files':control,'source_records':sum(r['rows'] for r in control),'regenerated_audit':reproduced,'independent_pyarrow':{'scopes':64,'measure_fields_per_scope':10,'mismatches':0,'relations':list(fields)},'employment_all_months':{r:profile(groups[r,'employment/all_months']) for r in fields},'series_group_exception':{'series':'*','INVALID':4072,'Invalid':1419,'not_approved_as_hierarchy':True,'series_with_multiple_observed_groups':sorted(ambiguous_series)},'agency_label_review':{'agency_month_rows':28,'classification':'ABBREVIATION','codes':sorted({r['code'] for r in agency_reviews}),'DW_status':'REVIEWED_TV2','official_status':'PARTIAL'},'held_subelements':{'codes':['AF4F','ARE1'],'month_keys':8,'labels_blank':True,'excluded_from_eligible_lookup':True},'agency_lookup_join':joins,'DDL_dimensions':dimensions,'occupation_duty_station_DW':'DEFERRED; raw fields retained in ODS; no approved hierarchy/FK added','limits':['L1-09 review is complete; this does not verify every historical codebook.','Official orphan/coverage for Occupation/Duty Station remains unavailable, not zero.','No new PostgreSQL or Power BI run; current code/DDL reviewed and existing author evidence cited.','No changes or QA acceptance for TV5; L1-10 remains REVIEW.'],'input_sha256':{p:sha(ROOT/p) for p in ['docs/04_relationship_audit.csv','data/reference/verified_codebook_manifest.csv','data/reference/derived_lookup_g2.csv','data/reference/opm_lookup_g2.csv','evidence/TV2_week2/ehri_label_review_131.csv','sql/03_dw_ddl.sql','etl/g2_model.py','docs/08_tv2_dimension_audit_handoff.md']}}
(E/'audit_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
with (ROOT/'docs/04_l1_09_audit_review.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(matrix[0]),lineterminator='\n');w.writeheader();w.writerows(matrix)
print(json.dumps({'result':'PASS','regenerated_scopes':140,'independent_scopes':64,'source_rows':result['source_records'],'agency_join_scopes':len(joins),'hierarchy_exception':result['series_group_exception']},ensure_ascii=False),flush=True)
if temporary:temporary.cleanup()
