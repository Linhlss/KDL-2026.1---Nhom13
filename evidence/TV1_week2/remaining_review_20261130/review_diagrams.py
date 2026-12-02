from pathlib import Path
import xml.etree.ElementTree as E,html,re,json,hashlib
BASE=Path('/private/tmp/nhom13-tv4-week1-20261130')
HERE=Path('/private/tmp/nhom13-week2-remaining-review-20261130')
paths=['diagrams/06_architecture_components.drawio','diagrams/06_etl_data_flow.drawio','diagrams/09_dw_physical_overall.drawio','diagrams/09_dw_logical.drawio']
records=[]
for rel in paths:
 p=BASE/rel;root=E.parse(p).getroot();pages=[]
 for d in root.findall('diagram'):
  cells=d.findall('.//mxCell')
  pages.append(dict(name=d.get('name'),nodes=[dict(id=c.get('id'),text=html.unescape(re.sub('<[^>]+>',' | ',c.get('value','')))) for c in cells if c.get('value')],edges=[dict(source=c.get('source'),target=c.get('target'),label=c.get('value',''),style=c.get('style','')) for c in cells if c.get('edge')]))
 records.append(dict(path=rel,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),pages=pages))
logical=next(r for r in records if r['path'].endswith('09_dw_logical.drawio'))
edges=logical['pages'][0]['edges'];facts={'n6','n7','n8'}
assert not [e for e in edges if e['source'] in facts and e['target'] in facts]
text=' '.join(n['text'] for n in logical['pages'][0]['nodes'])
assert 'effective_month là quan hệ không hoạt động' in text and 'USERELATIONSHIP' in text
assert 'count_value · lookup_state · dq_flags' in text
physical=next(r for r in records if r['path'].endswith('09_dw_physical_overall.drawio'))
pt=' '.join(n['text'] for n in physical['pages'][0]['nodes'])
assert all(x in pt for x in ['Mô hình vật lý tổng thể G3','mart.personnel_flows_category_monthly','mart.dq_coverage_monthly','ref.label_review'])
result=dict(source_commit='ad9595c965cfd723ee2868e5156a68bc1ab8c2a4',records=records,
 conclusions={
 'L3-09':dict(result='FAIL',verified='Architecture/ETL/physical exist and serve distinct purposes; physical draw.io includes four Marts.',
 reasons=['Opened physical PNG: still titled G2, April 2025, two Marts; physical draw.io is G3, March–June, four Marts. Exports and source diagram do not match.',
 'README explicitly scopes architecture/ETL to G2 and points to a separate G3 diagram; those historical two-Mart drawings are not a defect by themselves.'],
 next='TV3 export the physical PNG from the current G3 draw.io and compare table names/keys to DDL. Keep architecture/ETL G2 as the README-scoped historical views.'),
 'L4-05':dict(result='FAIL',verified='Logical model has three Fact grains, shared Dimensions, technical keys, no direct Fact–Fact edges.',
 reasons=['Diagram presents effective_month as an inactive relationship/USERELATIONSHIP inside the DW logic. PostgreSQL FKs have no active/inactive role; current Power BI loads Marts without effective_month.',
 'Event Fact boxes use generic lookup_state rather than actual agency_lookup_state and category_lookup_state. Needs a precise mapping or an explicit shorthand legend for physical handoff.'],
 next='TV4 align logical drawing with current bus matrix/DDL: show both actual lookup-state fields; separate enforced DW month FKs from optional future Power BI role configuration. No requirement to finish deferred Dimensions here.'),
 'L4-06':dict(result='INCOMPLETE_REVIEW',verified='Opened total/AF Power BI screenshots; they match independently restored historical G2 dump SQL. Original DAX SUM expressions exist.',
 reasons=['PBIX is explicitly kept outside repo in PR48; no PBIX/PBIP/PBIT found in shared workspace or a download link in PR48/#33.',
 'Cannot open report, refresh, change/reset slicers or independently run DAX on the delivered PBIX. SQL plus screenshots do not meet the PBIX handoff requirement.'],
 next='TV4 provide exact MVP PBIX via existing private handoff with hash/version. TV5 or TV1 review on Windows: total, Unknown, AF, reset filters, SQL–DAX. Public remains deferred. No need to rebuild the dashboard.')})
(HERE/'diagram_bi_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print('Reviewed logical DW, architecture, ETL, physical draw.io + opened PNGs/screenshots; three tasks not accepted.')
