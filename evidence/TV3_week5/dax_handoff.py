"""Generate current G5 DAX batches; collect actuals with explicit operator/version.

Build never inserts SQL expected values into the DAX query. Collection requires
the actual restored aggregate dump SHA and exact report commit, and preserves
the raw copied grid checksum. No Desktop execution is claimed by this tool.
"""
import argparse
from collections import Counter
import csv
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re
import sys

from common import ROOT, digest, save
sys.path.insert(0,str(ROOT/'handoff/G5_TECHNICAL'))
from qa_dax import batch_cases, batch_query, copied_grid, OUTPUT_FIELDS
sys.path.insert(0,str(ROOT/'evidence/TV3_week4'))
from sql_dax_checks import reconcile


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--reference',type=Path,default=ROOT/'reports/week5/sql_dax_reference.csv')
    sub=p.add_subparsers(dest='command',required=True)
    build=sub.add_parser('build');build.add_argument('--output-dir',type=Path,required=True)
    collect=sub.add_parser('collect')
    collect.add_argument('--batch',choices=['D1_D3','K10'],required=True)
    collect.add_argument('--grid',type=Path,required=True)
    collect.add_argument('--dump',type=Path,required=True)
    collect.add_argument('--operator',required=True)
    collect.add_argument('--report-commit',required=True)
    collect.add_argument('--evidence',required=True)
    collect.add_argument('--output-dir',type=Path,required=True)
    a=p.parse_args()
    if a.output_dir.exists():p.error('Use a new output directory to preserve evidence')
    if a.command=='build':
        a.output_dir.mkdir(parents=True)
        files=[]
        for batch in ['D1_D3','K10']:
            rows=batch_cases(a.reference,batch)
            name=f'{batch}_{len(rows)}'+('_model_only' if batch=='K10' else '')+'.dax'
            target=a.output_dir/name;target.write_text(batch_query(rows))
            files.append(dict(file=name,cases=len(rows),sha256=digest(target)))
        save(a.output_dir/'manifest.json',dict(status='GENERATED_NOT_EXECUTED',reference_sha256=digest(a.reference),files=files))
        print('PASS generated current query batches',[(x['file'],x['cases']) for x in files]);return
    cases=batch_cases(a.reference,a.batch);version='G5:'+digest(a.dump)
    if {r['data_version'] for r in cases}!={version}:p.error('Dump SHA differs from SQL reference')
    if not re.fullmatch('[a-f0-9]{40}',a.report_commit):p.error('Use exact 40-character report commit')
    if not a.operator.strip() or not a.evidence.strip():p.error('Name operator and evidence')
    grid=copied_grid(a.grid)
    if set(grid)!={r['case_id'] for r in cases}:p.error('Copied grid must match the complete batch case IDs')
    actuals=[]
    for case in cases:
        observed=grid[case['case_id']];value=observed['dax_value'];blank=observed['dax_is_blank'].lower()
        if blank=='true':
            if value:p.error('BLANK must not contain a number')
        elif blank=='false':
            try:number=Decimal(value)
            except InvalidOperation:p.error('Malformed numeric actual')
            if not number.is_finite() or not re.fullmatch(r'-?[0-9]+(?:\.[0-9]{0,12})?',value):p.error('Unexpected actual format')
        else:p.error('dax_is_blank must be true or false')
        actuals.append(dict(case_id=case['case_id'],dax_value=value,dax_is_blank=blank,value_unit=case['value_unit'],
            display_decimals=12,operator=a.operator.strip(),report_version=a.report_commit,data_version=version,evidence=a.evidence.strip()))
    compared=reconcile(cases,actuals,a.report_commit)
    a.output_dir.mkdir(parents=True)
    for name,rows,fields in [('actuals.csv',actuals,OUTPUT_FIELDS),('comparison.csv',compared,list(compared[0]))]:
        with (a.output_dir/name).open('x',newline='',encoding='utf-8') as stream:
            writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader();writer.writerows(rows)
    (a.output_dir/'copied_grid.tsv').write_bytes(a.grid.read_bytes())
    counts=dict(Counter(r['status'] for r in compared))
    save(a.output_dir/'receipt.json',dict(status_counts=counts,operator=a.operator,report_commit=a.report_commit,
        data_version=version,grid_sha256=digest(a.grid),reference_sha256=digest(a.reference),evidence=a.evidence,
        execution='User-supplied copied Desktop grid; tool did not execute Desktop',independent_tv5='NOT_INFERRED'))
    print(counts);return 0 if counts=={'PASS':len(cases)} else 1


if __name__=='__main__':sys.exit(main())
