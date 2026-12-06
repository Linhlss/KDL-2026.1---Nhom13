"""Check the delivered G3 evidence and physical drawing against a live database.

This is TV3 technical verification. It does not issue TV4/TV5 acceptance.
The supplied database is only read; existing run evidence is never rewritten.
"""
import argparse
import csv
import hashlib
import html
import json
import re
import sys
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'etl'))
from g2_pipeline import connect, rows

SCHEMAS = ('raw_meta', 'staging', 'ref', 'ods', 'dw', 'mart', 'audit')
DRAWING = {
    'source_file': ['raw_meta.source_file'],
    'staging': ['staging.employment_record', 'staging.accessions_record', 'staging.separations_record'],
    'ods': ['ods.ods_employment_record', 'ods.ods_accessions_record', 'ods.ods_separations_record'],
    'month': ['dw.dim_month'], 'agency': ['dw.dim_agency'], 'category': ['dw.dim_action_category'],
    'fact_e': ['dw.fact_employment_snapshot'], 'fact_a': ['dw.fact_accessions'], 'fact_s': ['dw.fact_separations'],
    'workforce': ['mart.workforce_monthly'], 'flows': ['mart.personnel_flows_monthly'],
    'category_mart': ['mart.personnel_flows_category_monthly'], 'dq_mart': ['mart.dq_coverage_monthly'],
    'lookup': ['ref.derived_lookup'], 'label_review': ['ref.label_review'],
    'audit_run': ['audit.load_run'], 'audit_dq': ['audit.dq_issue'],
    'lookup_cov': ['audit.lookup_coverage_snapshot'],
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def historical_evidence(directory):
    manifest = json.loads((directory / 'acceptance_manifest.json').read_text())
    require(manifest['status'] == 'PASS' and all(c['exit_code'] == 0 for c in manifest['commands']), 'Replay failed')
    checksums = json.loads((directory / 'evidence_sha256.json').read_text())
    for name, digest in checksums.items():
        require(sha(directory / name) == digest, 'Published evidence changed: ' + name)
    run = json.loads((directory / 'reports/run_manifest.json').read_text())
    imported = {p: digest for p, digest in run['code_sha256'].items() if ' ' not in Path(p).name}
    for name, digest in imported.items():
        require(sha(ROOT / name) == digest, 'Executed ETL module changed: ' + name)
    counts = rows(directory / 'reports/07_file_counts.csv')
    quality = rows(directory / 'reports/09_quality_checks.csv')
    rerun = rows(directory / 'reports/TV3_week3_rerun_results.csv')
    require(len(counts) == 12 and all(r['status'] == 'PASS' for r in counts), '12-file evidence missing')
    require(len(quality) == 152 and all(r['status'] == 'PASS' for r in quality), 'Quality evidence missing')
    require(len(rerun) == 17 and all(r['status'] == 'PASS' for r in rerun), 'Rerun evidence missing')
    require(Counter(r['status'] for r in rows(directory / 'reports/07_reconciliation.csv')) == {'PASS': 84, 'PENDING': 12}, 'J06 scope differs')
    require((directory / 'reports/rerun_before.json').read_bytes() == (directory / 'reports/rerun_after.json').read_bytes(), 'Rerun digests differ')
    return dict(replay_status=manifest['status'], operator=manifest['operator'], source_commit=manifest['code_commit'],
                checked_evidence_files=len(checksums), executed_module_hashes=imported,
                nonexecuted_backup_files_in_original_manifest=[p for p in run['code_sha256'] if ' ' in Path(p).name],
                quality_pass=152, rerun_pass=17, j06={'PASS': 84, 'PENDING': 12})


def database_checks(conn):
    inventory = rows(ROOT / 'docs/03_source_inventory.csv')
    expected = sorted((r['family'], r['report_month'], r['filename'], r['sha256'], int(r['row_count'])) for r in inventory)
    actual = conn.execute('SELECT family,report_month,filename,sha256,row_count FROM raw_meta.source_file WHERE is_active AND status=\'LOADED\' ORDER BY 1,2,3').fetchall()
    require(actual == expected, 'Live source identities differ from inventory')
    fact_counts = {table: conn.execute('SELECT count(*) FROM dw.' + table).fetchone()[0] for table in ('fact_employment_snapshot', 'fact_accessions', 'fact_separations')}
    require(list(fact_counts.values()) == [9057997, 30782, 92511], 'Live Fact counts differ')
    cells = {c.get('id'): html.unescape(re.sub('<[^>]*>', ' ', c.get('value', '')))
             for c in ET.parse(ROOT / 'diagrams/09_dw_physical_overall.drawio').findall('.//mxCell')}
    tables = {s + '.' + t for s, t in conn.execute('SELECT schemaname,tablename FROM pg_tables WHERE schemaname=ANY(%s)', (list(SCHEMAS),))}
    require(tables == {t for group in DRAWING.values() for t in group}, 'Drawing table coverage differs')
    constraints = conn.execute('SELECT n.nspname,c.relname,k.contype,pg_get_constraintdef(k.oid) FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname=ANY(%s)', (list(SCHEMAS),)).fetchall()
    columns = conn.execute('SELECT table_schema,table_name,column_name FROM information_schema.columns WHERE table_schema=ANY(%s) ORDER BY 1,2,ordinal_position', (list(SCHEMAS),)).fetchall()
    checked = []
    for cell, members in DRAWING.items():
        label = cells[cell]
        for table in members:
            require(table.split('.')[1] in label, 'Drawing table name missing: ' + table)
            for schema, name, kind, definition in constraints:
                if schema + '.' + name != table:
                    continue
                if kind == 'p':
                    keys = re.search(r'PRIMARY KEY \(([^)]+)\)', definition)[1].split(', ')
                    require('PK ' in label and all(re.search(r'\b' + re.escape(k) + r'\b', label) for k in keys), 'Drawing PK missing: ' + table)
                if kind == 'f':
                    parent = re.search(r'REFERENCES ([\w.]+)', definition)[1].split('.')[-1]
                    require(parent in label or (cell == 'category_mart' and parent in ('dim_month', 'dim_agency', 'dim_action_category')), 'Drawing FK parent missing: ' + table + ' -> ' + parent)
                    require(not (table.startswith('dw.fact_') and parent.startswith('fact_')), 'Unexpected Fact-to-Fact FK')
            for schema, name, column in columns:
                if schema + '.' + name == table and table.startswith(('dw.', 'mart.')):
                    require(re.search(r'\b' + re.escape(column) + r'\b', label), 'Drawing column missing: ' + table + '.' + column)
                    checked.append(table + '.' + column)
    require('audit.fk_lookup_coverage' in cells['lookup_cov'], 'Coverage view missing from drawing')
    return dict(source_files=len(actual), fact_counts=fact_counts, tables=len(tables),
                drawing_columns_checked=checked, primary_keys=sum(r[2] == 'p' for r in constraints),
                foreign_keys=sum(r[2] == 'f' for r in constraints),
                drawing_sha256=sha(ROOT / 'diagrams/09_dw_physical_overall.drawio'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, required=True)
    parser.add_argument('--database', required=True)
    parser.add_argument('--evidence', type=Path, default=ROOT / 'evidence/TV3_week4/run_20261205')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = dict(status='RUNNING', tested_at=datetime.now(UTC).isoformat(), operator='TV3 / TrTung208; Codex-assisted',
                  independent_qa='PENDING_TV5', recipient_acceptance='PENDING_TV4_TV5')
    try:
        result['historical'] = historical_evidence(args.evidence)
        with connect(args) as conn, conn.transaction():
            conn.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
            result['database'] = database_checks(conn)
        result['status'] = 'PASS'
    except Exception as error:
        result.update(status='FAIL', error=str(error))
        raise
    finally:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('PASS current Fact counts/source hashes, replay evidence/module hashes and physical drawing/DDL coverage')


if __name__ == '__main__':
    main()
