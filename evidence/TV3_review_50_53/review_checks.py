"""TV3 review probes for #50/#53; run against an explicit clean Git checkout.

Uses disposable PostgreSQL databases and synthetic Parquet only. Never alters
real source files or a full-run database. See README.md for reproducible commands.
"""
import argparse
import hashlib
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--checkout', type=Path, required=True)
parser.add_argument('--config', type=Path, required=True)
args = parser.parse_args()
checkout = args.checkout.resolve()
sys.path[:0] = [str(checkout / 'etl'), str(checkout / 'tests')]

import pyarrow as pa
import pyarrow.parquet as pq
from psycopg import sql
from g2_model import build_model
from g2_model_checks import fixture
from g2_pipeline import initialize, reconciliation, replace_table, source_load
from g2_test_support import temporary_database
import g2_transfer


def label_boundary(conn):
    fixture(conn)
    # Five explicit allowed classifications plus rejection boundaries. These
    # expectations are the issue's contract, independent of BENIGN_REVIEW.
    cases = [(f'B{i}', result, 'Nhãn đã duyệt ' + str(i), True)
             for i, result in enumerate(('ABBREVIATION', 'FORMATTING', 'TEXT_VARIANT',
                                         'DOCUMENTED_RENAME', 'APOSTROPHE_REPAIR'), 1)]
    cases += [('HELD', 'HOLD_ORG_SCOPE', 'Held', False),
              ('MISSING', None, None, False), ('BLANK', 'FORMATTING', '   ', False),
              ('NOLABEL', 'TEXT_VARIANT', None, False),
              ('DUP', 'ABBREVIATION', 'Duplicate', False)]
    conn.execute("DELETE FROM ods.ods_employment_record WHERE report_month='202505'")
    for ordinal, (code, result, label, _) in enumerate(cases, 1):
        conn.execute("INSERT INTO ods.ods_employment_record VALUES "
                     "(4,%s,'202505',1,'202505','202503',%s,'AC','SB',ARRAY[]::text[])",
                     (ordinal, code))
        conn.execute("INSERT INTO ref.derived_lookup VALUES "
                     "('agency','202505',%s,'Original','DERIVED_LOOKUP','REVIEW')", (code,))
        if result:
            conn.execute("INSERT INTO ref.label_review VALUES ('agency','202505',%s,%s,%s)",
                         (code, result, label))
    conn.execute("INSERT INTO ref.derived_lookup VALUES "
                 "('agency','202505','DUP','Another label','DERIVED_LOOKUP','REVIEW')")
    conn.execute("UPDATE raw_meta.source_file SET row_count=%s WHERE file_id=4", (len(cases),))
    with conn.transaction():
        first = build_model(conn, '202505')
    assert first['facts']['employment']['rows'] == len(cases)
    for ordinal, (code, _, label, accepted) in enumerate(cases, 1):
        row = conn.execute("SELECT f.agency_code,f.agency_key,a.agency_label,a.verification_status "
                           "FROM dw.fact_employment_snapshot f JOIN dw.dim_agency a USING(agency_key) "
                           "WHERE f.file_id=4 AND f.source_row_ordinal=%s", (ordinal,)).fetchone()
        assert row[0] == code and (row[1] != 0) == accepted, row
        if accepted:
            assert row[2:] == (label, 'REVIEWED_TV2'), row
    assert conn.execute("SELECT verification_status FROM dw.dim_agency "
                        "WHERE month_key=202505 AND agency_code='AA'").fetchone() == ('PARTIAL',)
    keys = conn.execute("SELECT agency_code,agency_key FROM dw.dim_agency ORDER BY agency_key").fetchall()
    with conn.transaction():
        assert build_model(conn, '202505') == first
    assert conn.execute("SELECT agency_code,agency_key FROM dw.dim_agency ORDER BY agency_key").fetchall() == keys
    print('PASS all five benign classes preserve reviewed UTF-8 labels and stable keys; '
          'HOLD/unreviewed/blank/NULL/duplicate stay Unknown; no Fact multiplication')


def source_fixture(directory, family, month):
    time_field = ('snapshot_yyyymm' if family == 'employment'
                  else 'personnel_action_effective_date_yyyymm')
    time_values = (['202503', '202503'] if month == '202504' else ['202504', '202505'])
    agency = ['AG1', 'AG1'] if family == 'employment' else ['AG1', 'AG2']
    data = {'count': ['1', '1'], 'agency_code': agency, time_field: time_values}
    if family != 'employment':
        category = 'accession_category_code' if family == 'accessions' else 'separation_category_code'
        data[category] = ['AC', 'AC'] if family == 'accessions' else ['SB', 'SB']
    table = pa.table({key: pa.array(value, type=pa.string()) for key, value in data.items()})
    path = directory / f'{family}_{month}_v5.parquet'
    pq.write_table(table, path)
    schema = '|'.join(f'{f.name}:{f.type}' for f in table.schema)
    return dict(family=family, report_month=month, version='v5', filename=path.name,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                schema_hash=hashlib.sha256(schema.encode()).hexdigest()[:16],
                size_bytes=str(path.stat().st_size), row_count='2',
                column_count=str(len(table.schema)), source_url='synthetic-review-only')


def time_and_flows(conn, directory):
    initialize(conn)
    conn.execute('DELETE FROM ref.derived_lookup; DELETE FROM ref.label_review')
    for month in ('202504', '202505'):
        for relation, code in (('agency', 'AG1'), ('agency', 'AG2'),
                               ('accession_category', 'AC'), ('separation_category', 'SB')):
            conn.execute("INSERT INTO ref.derived_lookup(relation,report_month,code,label,provenance,load_status) "
                         "VALUES(%s,%s,%s,%s,'SYNTHETIC','READY')", (relation, month, code, code))
        for family in ('employment', 'accessions', 'separations'):
            item = source_fixture(directory, family, month)
            source_load(conn, SimpleNamespace(raw_dir=directory, batch_size=1), item, 'tv3-review-probe')
        with conn.transaction():
            build_model(conn, month)
    for month in ('202504', '202505'):
        results = reconciliation(conn, month, directory / month)
        mart = next(r for r in results if r['family']=='employment' and r['check']=='mart_measure')
        assert (mart['expected'], mart['actual'], mart['status']) == (1, 1, 'PASS'), mart
        assert all(r['status'] != 'FAIL' for r in results)
    print('PASS J06 compares snapshot-month Employment=1 versus file rows=2; '
          'events use report month and retain different effective months')
    script = '\n'.join(line for line in (checkout/'sql/07_g3_kpi.sql').read_text(encoding='utf-8').splitlines()
                       if not line.startswith('\\'))
    with conn.cursor() as cur:
        cur.execute(script)
        assert cur.nextset()
        names = [column.name for column in cur.description]
        agencies = [dict(zip(names, row, strict=True)) for row in cur.fetchall()]
    flows_only = [r for r in agencies if r['agency_code']=='AG2']
    assert len(flows_only)==2 and all((r['headcount'],r['accessions'],r['separations'])==(0,1,1)
                                     for r in flows_only), flows_only
    print('PASS SQL07 FULL JOIN retains flows-only agencies with zero headcount')
    try:
        with conn.transaction():
            conn.execute('UPDATE mart.workforce_monthly SET headcount=headcount+1 WHERE month_key=202504')
            reconciliation(conn, '202504', directory/'expected-failure')
    except ValueError as error:
        assert 'reconciliation failed' in str(error)
    else:
        raise AssertionError('J06 accepted corrupted Mart')
    print('PASS J06 rejects a corrupted Mart and transaction rollback preserves it')
    conn.execute("INSERT INTO ref.label_review VALUES "
                 "('agency','202504','OLD','ABBREVIATION','Previous snapshot')")
    previous = conn.execute('SELECT * FROM ref.label_review').fetchall()
    columns = ('relation','report_month','code','review_result','proposed_display_label')
    record = dict(zip(columns, ('agency','202504','DUP','ABBREVIATION','Duplicate'),strict=True))
    try:
        replace_table(conn, sql.Identifier('ref','label_review'), columns, [record, record])
    except Exception as error:
        assert getattr(error, 'sqlstate', None)=='23505', error
    else:
        raise AssertionError('Reference duplicate key unexpectedly accepted')
    assert conn.execute('SELECT * FROM ref.label_review').fetchall() == previous
    print('PASS reference replacement rolls back the entire snapshot on duplicate keys')


def ddl_guard(directory):
    g2_transfer.check_transfer_ddl()
    original = g2_transfer.TRANSFER_DDL.read_text(encoding='utf-8')
    assert 'headcount bigint' in original
    altered = directory/'altered-transfer.sql'
    altered.write_text(original.replace('headcount bigint', 'headcount numeric', 1),encoding='utf-8')
    with patch.object(g2_transfer, 'TRANSFER_DDL', altered):
        try:
            g2_transfer.check_transfer_ddl()
        except ValueError as error:
            assert 'mart.workforce_monthly' in str(error), error
        else:
            raise AssertionError('DDL mismatch accepted')
    print('PASS transfer DDL guard accepts aligned schema and rejects changed headcount type')


with TemporaryDirectory(prefix='tv3-review-probes-') as name:
    directory = Path(name)
    with temporary_database(args.config) as conn:
        label_boundary(conn)
    with temporary_database(args.config) as conn:
        time_and_flows(conn, directory)
    ddl_guard(directory)
print('PASS all additional review probes; disposable databases and fixture files removed')
