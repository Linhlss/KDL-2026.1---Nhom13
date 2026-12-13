"""Record TV3 receipt of TV2 mapping v1 against the actual G5 PostgreSQL DDL."""
import argparse
import csv
import hashlib
from datetime import UTC, datetime
from pathlib import Path
import subprocess
import sys

from common import ROOT, connect, digest, provenance, save

REFERENCE = 'a51177452aac0db9ecc735723b681446aacaa49e'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config', type=Path, required=True)
    p.add_argument('--database', required=True)
    p.add_argument('--operator', required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    a.output.mkdir(parents=True, exist_ok=False)
    report = provenance(a.operator, __file__)
    report.update(status='RUNNING', reference_commit=REFERENCE, database=a.database)
    checks = []
    try:
        paths = ['docs/04_source_to_target_mapping.csv','docs/04_mapping_rules_v1.md',
                 'diagrams/04_relational_source_erd.drawio']
        report['reference_files'] = []
        for path in paths:
            original = subprocess.check_output(['git','show',REFERENCE+':'+path], cwd=ROOT)
            current = (ROOT/path).read_bytes()
            if original.replace(b'\r\n', b'\n') != current.replace(b'\r\n', b'\n'):
                raise ValueError('Received mapping package differs from '+REFERENCE+':'+path)
            report['reference_files'].append(dict(
                path=path, sha256=hashlib.sha256(original).hexdigest(),
                byte_identical=original == current, canonical_content_identical=True))
        with (ROOT/paths[0]).open(encoding='utf-8-sig', newline='') as f: rows = list(csv.DictReader(f))
        if len(rows) != 228:
            raise ValueError('Expected the received 228-row mapping')
        report['generator_sha256'] = digest(ROOT/'evidence/TV2_week2/source_mapping.py')
        report['generator_reproduction'] = 'NOT_RUN; receipt checks pinned CSV identity and actual PostgreSQL DDL'
        with connect(a.config,a.database) as db, db.transaction():
            db.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
            columns = set(db.execute('''SELECT table_schema,table_name,column_name
                FROM information_schema.columns
                WHERE table_schema IN ('raw_meta','staging','ref','ods','dw','mart','audit')''').fetchall())
            for i,r in enumerate(rows,1):
                target = tuple(r[k] for k in ('target_schema','target_table','target_column'))
                present = target in columns
                planned = False
                error = ''
                try:
                    with db.transaction(): db.execute('EXPLAIN '+r['validation_sql']).fetchall()
                    planned = True
                except Exception as e: error = type(e).__name__+': '+str(e)
                checks.append(dict(mapping_row=i, source_family=r['source_family'],source_field=r['source_field'],
                                   target='.'.join(target),target_exists=present,validation_sql_plans=planned,
                                   original_status=r['status'],status='PASS' if present and planned else 'FAIL',error=error))
            physical = {c for c in columns if c[0]=='dw' and c[1] in
                        ('fact_employment_snapshot','fact_accessions','fact_separations','dim_month','dim_agency','dim_action_category')}
            covered = {tuple(r[k] for k in ('target_schema','target_table','target_column')) for r in rows}
            report['dw_column_coverage'] = dict(actual=len(physical),covered=len(physical&covered),missing=sorted(physical-covered))
        with (a.output/'mapping_receipt.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(checks[0]));w.writeheader();w.writerows(checks)
        report.update(mapping_rows=len(rows), checks_passed=sum(r['status']=='PASS' for r in checks))
        if report['checks_passed'] != 228 or report['dw_column_coverage']['missing']:
            raise ValueError('Mapping does not match current DDL; inspect CSV and retain original status')
        report['status']='PASS'
        report['receipt']='TV3 received the pinned mapping and verified its physical targets and executable SQL plans'
        report['scope_limit']='PROPOSED/PARTIAL business-codebook status is preserved; no TV2/TV4/TV5 sign-off is inferred'
    except BaseException as e:
        report.update(status='FAIL',error=type(e).__name__+': '+str(e));raise
    finally:
        report['finished_at']=datetime.now(UTC).isoformat()
        save(a.output/'mapping_receipt.json',report)
    print('PASS 228 mapping rows, pinned files, DDL targets and SQL planning')


if __name__=='__main__': main()
