import os,json,csv,hashlib,math
from pathlib import Path
from decimal import Decimal

HERE=Path('/private/tmp/nhom13-week2-remaining-review-20261130')
BASE=Path('/private/tmp/nhom13-tv4-week1-20261130')
SCRATCH=HERE/'notebook_replay'
RAW=Path('/Users/thao/Downloads/DW_BI_Nhom13_2_tai_lieu/Group13_HR_Management_Dataset')
PY='/private/tmp/nhom13-week2-review-venv-20261130/bin/python'
for key,folder in [('JUPYTER_RUNTIME_DIR','jupyter_runtime'),('IPYTHONDIR','ipython_profile'),('MPLCONFIGDIR','mpl_config')]:
 os.environ[key]=str(HERE/folder);(HERE/folder).mkdir(exist_ok=True)
kernelpath=HERE/'jupyter/share/jupyter/kernels/nhom13-review';kernelpath.mkdir(parents=True,exist_ok=True)
os.environ['JUPYTER_PATH']=str(HERE/'jupyter/share/jupyter')
os.environ['TV2_RAW']=str(RAW);os.environ['PYTHONDONTWRITEBYTECODE']='1'
(kernelpath/'kernel.json').write_text(json.dumps(dict(argv=[PY,'-m','ipykernel_launcher','-f','{connection_file}'],display_name='Nhom13 reviewer isolated Python',language='python',env={'TV2_RAW':str(RAW),'PYTHONDONTWRITEBYTECODE':'1','MPLCONFIGDIR':str(HERE/'mpl_config')})))
import nbformat,duckdb
from nbclient import NotebookClient
nb=nbformat.read(BASE/'notebooks/01_eda.ipynb',as_version=4)
original_sources=[c.source for c in nb.cells]
client=NotebookClient(nb,timeout=300,kernel_name='nhom13-review',resources={'metadata':{'path':str(SCRATCH)}})
executed=client.execute()
assert [c.source for c in executed.cells]==original_sources
assert all(c.execution_count is not None for c in executed.cells if c.cell_type=='code')
assert not [o for c in executed.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error']
nbformat.write(executed,HERE/'L2_10_01_eda_executed_by_reviewer.ipynb')
print('PASS original notebook code executed end-to-end on real 12-file baseline in isolated copy',flush=True)

def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
csv_reports=['05_data_quality.csv','05_code_distribution.csv','05_monthly_records.csv','05_pay_histogram.csv','05_crosstab_agency_occupation.csv','05_crosstab_occupation_grade.csv']
comparisons=[]
for name in csv_reports:
 expected=read(BASE/'reports'/name);actual=read(SCRATCH/'reports'/name)
 assert len(expected)==len(actual),(name,len(expected),len(actual))
 for a,b in zip(expected,actual):
  for key in a:
   if a[key]!=b[key]:
    try:assert abs(Decimal(a[key])-Decimal(b[key]))<=Decimal('0.000001'),(name,key,a[key],b[key])
    except Exception:raise AssertionError((name,key,a[key],b[key]))
 comparisons.append(dict(report=name,rows=len(actual),result='PASS'))

# Independently recompute contingency formulas using saved cell counts and Decimal.
cross=[]
for name,expected_n in [('agency_occupation',2271969),('occupation_grade',2267274)]:
 rows=read(SCRATCH/'reports'/('05_crosstab_'+name+'.csv'))
 n=sum(int(r['observed']) for r in rows);assert n==expected_n
 rnames={r['row'] for r in rows};cnames={r['column'] for r in rows}
 terms=[]
 for r in rows:
  e=Decimal(r['row_total'])*Decimal(r['column_total'])/Decimal(n)
  contribution=(Decimal(r['observed'])-e)**2/e
  assert abs(e-Decimal(r['expected']))<Decimal('0.00000002')
  assert abs(contribution-Decimal(r['chi_square_component']))<Decimal('0.00000002')
  terms.append(contribution)
 chi=sum(terms);v=(chi/(Decimal(n)*min(len(rnames)-1,len(cnames)-1))).sqrt()
 cross.append(dict(table=name,n=n,cells=len(rows),chi_square=str(chi),cramers_v=str(v),result='PASS'))
with duckdb.connect() as con:
 path=RAW/'employment/employment_202504_v4.parquet'
 n,row,col,o=con.execute("SELECT count(*),count(*) FILTER(WHERE agency_code='VA'),count(*) FILTER(WHERE occupational_series_code='0301'),count(*) FILTER(WHERE agency_code='VA' AND occupational_series_code='0301') FROM read_parquet(?)",[str(path)]).fetchone()
 assert (n,row,col,o)==(2271969,471620,109661,9765)
 expected=Decimal(row)*Decimal(col)/Decimal(n);contribution=(Decimal(o)-expected)**2/expected
 assert abs(expected-Decimal('22763.65602700'))<Decimal('0.00000001')
 assert abs(contribution-Decimal('7422.58002439'))<Decimal('0.00000001')
result=dict(result='PASS',task='L2-10',source_commit='ad9595c965cfd723ee2868e5156a68bc1ab8c2a4',
 notebook_source_sha256=hashlib.sha256((BASE/'notebooks/01_eda.ipynb').read_bytes()).hexdigest(),
 executed_code_cells=sum(c.cell_type=='code' for c in executed.cells),outputs=sum(len(c.outputs) for c in executed.cells if c.cell_type=='code'),
 source_code_unchanged=True,baseline_files=12,baseline_rows=9181290,reports_compared=comparisons,
 cross_tables=cross,manual_cell=dict(agency='VA',occupation='0301',observed=o,row_total=row,column_total=col,n=n,expected=str(expected),chi_component=str(contribution)),
 figures=['agency_pareto.svg','pay_histogram.svg','monthly_records.svg'],
 limits='Reviewer replay evidence only; not a claim TV5 personally ran the notebook or L2-11 slide was delivered.')
(HERE/'eda_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(dict(csv_reports=len(comparisons),cross_tables=2,cross_cells=sum(r['cells'] for r in cross),manual_cell='PASS')),flush=True)
