"""Independent, read-only TV5 week-1 audit of the twelve baseline Parquet files.

Uses PyArrow only. Never imports or runs TV1/TV2/TV3 measurement code. Existing
team reports are comparison targets, not inputs to measured values.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform
import re
import sys
import time
from zoneinfo import ZoneInfo

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[1]
TZ = ZoneInfo('Asia/Ho_Chi_Minh')
VERSIONS = {'employment': 'v4', 'accessions': 'v5', 'separations': 'v5'}
MONTHS = ('202503', '202504', '202505', '202506')
EXPECTED_TOTALS = {'employment': 9057997, 'accessions': 30782, 'separations': 92511}
EXPECTED_MISMATCH = {'employment': 0, 'accessions': 269, 'separations': 324}


def read_csv(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows: return
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def true_count(mask):
    return int(pc.sum(pc.cast(pc.fill_null(mask, False), pa.int64())).as_py() or 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', type=Path, required=True)
    parser.add_argument('--run-id', default=datetime.now(TZ).strftime('run_%Y%m%dT%H%M%S%z'))
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_+\-]+', args.run_id):
        parser.error('run-id must be a single safe directory name')
    raw = args.raw.resolve()
    out = ROOT / 'evidence/TV5_week1' / args.run_id
    out.mkdir(parents=True, exist_ok=False)
    start = datetime.now(TZ)
    started = time.monotonic()
    log_file = (out / 'command_output.txt').open('w', encoding='utf-8')

    def log(message):
        print(message, flush=True)
        log_file.write(message + '\n')
        log_file.flush()

    log('TV5 WEEK-1 INDEPENDENT SOURCE AUDIT')
    log('COMMAND: ' + ' '.join(sys.argv))
    log('START: ' + start.isoformat())
    log('ENVIRONMENT: ' + sys.version.split()[0] + '; PyArrow ' + pa.__version__ + '; ' + platform.platform())
    inventory = {r['filename']: r for r in read_csv(ROOT / 'docs/03_source_inventory.csv')}
    tv1 = {r['filename']: r for r in read_csv(ROOT / 'evidence/TV1_week2/baseline_crosscheck.csv')}
    tv2files = {r['file']: r for r in read_csv(ROOT / 'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/file_summary.csv')}
    tv2profile = {(r['file'], r['column']): r for r in read_csv(ROOT / 'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_profile.csv')}
    tv2quality = {(r['dataset'], r['column']): r for r in read_csv(ROOT / 'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_quality_aggregated.csv')}
    dictionary = read_csv(ROOT / 'docs/03_data_dictionary.csv')
    manifest = {}
    for line in (ROOT / 'data/manifest/sha256.txt').read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        manifest[Path(name.strip().lstrip('*')).name] = digest
    checks, files, profiles = [], [], []

    def check(test, scope, expected, actual, tolerance=0):
        ok = abs(float(expected) - float(actual)) <= tolerance if tolerance else str(expected) == str(actual)
        checks.append(dict(check_id=f'W1-{len(checks)+1:04d}', test_id=test, scope=scope, expected=expected, actual=actual,
                           status='PASS' if ok else 'FAIL', tolerance=tolerance, reviewer='TV5 assisted audit; pending TV1 acceptance', tested_at=datetime.now(TZ).isoformat()))
        return ok

    expected_names = {f'{fam}_{month}_{ver}.parquet' for fam, ver in VERSIONS.items() for month in MONTHS}
    actual_paths = list(raw.rglob('*.parquet'))
    check('Q01', '12 exact baseline names, no duplicates or __MACOSX files', sorted(expected_names), sorted(p.name for p in actual_paths))
    check('Q01', 'inventory filename coverage', sorted(expected_names), sorted(inventory))
    check('Q01', 'manifest filename coverage', sorted(expected_names), sorted(manifest))
    example_counts = Counter()
    schemas = {}
    before_after = []
    for family, version in VERSIONS.items():
        for month in MONTHS:
            path = raw / family / f'{family}_{month}_{version}.parquet'
            if not path.is_file():
                check('Q01', str(path.relative_to(raw)), 'present', 'MISSING')
                continue
            stat_before = path.stat()
            digest = sha(path)
            pf = pq.ParquetFile(path)
            schema = pf.schema_arrow
            schemas[path.name] = {f.name: str(f.type) for f in schema}
            schema_hash = hashlib.sha256('|'.join(f'{f.name}:{f.type}' for f in schema).encode()).hexdigest()[:16]
            check('Q01', path.name + ': all raw types are string', True, all(pa.types.is_string(f.type) for f in schema))
            check('Q05-SOURCE', path.name + ': no employee_id in source schema', False, 'employee_id' in schema.names)
            stats = {name: Counter() for name in schema.names}
            count_values = set()
            count_sum = 0.0
            count_invalid = 0
            time_invalid = time_null = time_mismatch = time_empty = 0
            rows = 0
            time_col = 'snapshot_yyyymm' if family == 'employment' else 'personnel_action_effective_date_yyyymm'
            relevant_examples = [r for r in dictionary if r['example_file'] == path.name and r['raw_field'] in schema.names]
            for batch in pf.iter_batches(batch_size=65536):
                rows += batch.num_rows
                trimmed = {}
                for name, arr in zip(batch.schema.names, batch.columns):
                    trimmed[name] = text = pc.utf8_trim(arr, characters=' ')
                    s = stats[name]
                    s['rows'] += len(arr)
                    s['null_rows'] += arr.null_count
                    s['empty_rows'] += true_count(pc.equal(text, ''))
                    s['redacted_rows'] += true_count(pc.equal(pc.utf8_upper(text), 'REDACTED'))
                    if name.endswith('_code') or name == 'grade':
                        zero_mask = pc.match_substring_regex(text, r'^0[0-9]+$')
                        s['leading_zero_rows'] += true_count(zero_mask)
                counts = trimmed['count']
                values = pc.unique(counts).to_pylist()
                count_values.update(values)
                valid = pc.match_substring_regex(counts, r'^[-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)$')
                nvalid = true_count(valid)
                count_invalid += len(counts) - nvalid
                if nvalid:
                    numeric = pc.cast(pc.filter(counts, pc.fill_null(valid, False)), pa.float64())
                    count_sum += float(pc.sum(numeric).as_py() or 0)
                months = trimmed[time_col]
                valid_month = pc.match_substring_regex(months, r'^[12][0-9]{3}(0[1-9]|1[0-2])$')
                time_null += months.null_count
                time_empty += true_count(pc.equal(months, ''))
                time_invalid += len(months) - true_count(valid_month)
                time_mismatch += true_count(pc.and_(pc.fill_null(valid_month, False), pc.not_equal(months, month)))
                for r in relevant_examples:
                    example_counts[(family, r['raw_field'])] += true_count(pc.equal(batch.column(batch.schema.get_field_index(r['raw_field'])), r['real_example']))

            measured = dict(family=family, report_month=month, version=version, filename=path.name,
                            size_bytes=stat_before.st_size, scanned_rows=rows, footer_rows=pf.metadata.num_rows,
                            column_count=len(schema), schema_hash=schema_hash, sha256=digest,
                            count_values=';'.join(sorted(str(v) for v in count_values)), count_sum=int(count_sum),
                            count_invalid=count_invalid, time_field=time_col, invalid_month_rows=time_invalid,
                            null_month_rows=time_null, empty_month_rows=time_empty, different_month_rows=time_mismatch)
            files.append(measured)
            check('Q02', path.name + ': scanned rows vs footer', pf.metadata.num_rows, rows)
            check('Q02', path.name + ': count is numeric', 0, count_invalid)
            check('Q02', path.name + ': count values', '1', measured['count_values'])
            check('Q02', path.name + ': SUM(count) vs scanned rows', rows, measured['count_sum'])
            check('Q07-SOURCE', path.name + ': valid source month strings', 0, time_invalid)
            references = [('inventory', inventory[path.name], {'size_bytes':'size_bytes', 'row_count':'scanned_rows', 'column_count':'column_count', 'schema_hash':'schema_hash', 'sha256':'sha256', 'version':'version'}),
                          ('TV1', tv1[path.name], {'size_bytes':'size_bytes','row_count':'scanned_rows','column_count':'column_count','schema_hash16':'schema_hash','sha256':'sha256','rows_time_field_ne_file_month':'different_month_rows','version':'version'}),
                          ('TV2_file_summary', tv2files[path.name], {'rows':'scanned_rows','columns':'column_count'})]
            for label, ref, fields in references:
                for source_field, measured_field in fields.items():
                    check('Q01' if measured_field in ('sha256','version','size_bytes','schema_hash','column_count') else 'Q02', path.name + ':' + label + ':' + source_field, ref[source_field], measured[measured_field])
            check('Q01', path.name + ': SHA-256 manifest', manifest[path.name], digest)
            digest_after = sha(path)
            stat_after = path.stat()
            check('RAW-IMMUTABLE', path.name + ': size/mtime unchanged during read', [stat_before.st_size,stat_before.st_mtime_ns], [stat_after.st_size,stat_after.st_mtime_ns])
            check('RAW-IMMUTABLE', path.name + ': SHA-256 unchanged after scan', digest, digest_after)
            before_after.append(dict(filename=path.name, sha256_before=digest, sha256_after=digest_after, size_before=stat_before.st_size, mtime_ns_before=stat_before.st_mtime_ns, size_after=stat_after.st_size, mtime_ns_after=stat_after.st_mtime_ns))
            for name, s in stats.items():
                profile = dict(family=family, report_month=month, filename=path.name, field=name, raw_type=schemas[path.name][name],
                               rows=s['rows'], null_rows=s['null_rows'], empty_rows=s['empty_rows'], redacted_rows=s['redacted_rows'],
                               null_pct=100*s['null_rows']/rows, empty_pct=100*s['empty_rows']/rows, redacted_pct=100*s['redacted_rows']/rows,
                               leading_zero_rows=s['leading_zero_rows'])
                profiles.append(profile)
                ref = tv2profile.get((path.name, name))
                if ref is None:
                    check('DQ-PROFILE', path.name + '.' + name + ': TV2 coverage', 'present', 'MISSING')
                    continue
                for field, target in [('total_rows','rows'),('null_count','null_rows'),('empty_string_count','empty_rows'),('redacted_count','redacted_rows')]:
                    check('DQ-PROFILE', path.name + '.' + name + ':' + field, ref[field], profile[target])
                for field in ('null_pct','redacted_pct'):
                    check('DQ-PROFILE', path.name + '.' + name + ':' + field, float(ref[field]), profile[field], tolerance=0.000051)
            log(f'{path.name}: rows={rows:,}; columns={len(schema)}; SHA256={digest}; count={measured["count_values"]}; different_month={time_mismatch}')

    aggregated = defaultdict(Counter)
    for p in profiles:
        for key in ('rows','null_rows','empty_rows','redacted_rows','leading_zero_rows'):
            aggregated[p['family'],p['field']][key] += p[key]
    quality_rows = []
    for (family, field), s in sorted(aggregated.items()):
        s = dict(s)
        s.update(family=family, field=field, missing_pct=100*(s['null_rows']+s['empty_rows'])/s['rows'],redacted_pct=100*s['redacted_rows']/s['rows'])
        quality_rows.append(s)
        ref = tv2quality.get((family,field))
        check('DQ-AGG', family+'.'+field+': TV2 profile exists', True, ref is not None)
        if ref:
            for source, target in [('rows','rows'),('null_count','null_rows'),('empty_count','empty_rows'),('redacted_count','redacted_rows')]:
                check('DQ-AGG', family+'.'+field+':'+source,ref[source],s[target])
            check('DQ-AGG',family+'.'+field+':redacted_pct',float(ref['redacted_pct']),s['redacted_pct'],0.000051)

    dictionary_rows = []
    for r in dictionary:
        key = r['dataset'],r['raw_field']
        total = sum(f['scanned_rows'] for f in files if f['family']==r['dataset'])
        is_derived = r['raw_field']=='report_month'
        s = dict(rows=total,null_rows=0,empty_rows=0,redacted_rows=0,missing_pct=0.0,redacted_pct=0.0,leading_zero_rows=0) if is_derived else dict(aggregated.get(key, {}))
        if not is_derived:
            check('Q03-DATA', '.'.join(key)+': field exists', True, bool(s))
            s.update(missing_pct=100*(s.get('null_rows',0)+s.get('empty_rows',0))/total,redacted_pct=100*s.get('redacted_rows',0)/total)
            check('Q03-DATA','.'.join(key)+': example appears in specified file',True, example_counts[key]>0)
            check('Q03-DATA','.'.join(key)+': raw string type', 'string', schemas[r['example_file']][r['raw_field']])
        for source, target in [('denominator','rows'),('null_rows','null_rows'),('empty_rows','empty_rows')]:
            check('Q03-DATA','.'.join(key)+':'+source,int(r[source]),int(s.get(target,0)))
        for field in ('missing_pct','redacted_pct'):
            check('Q03-DATA','.'.join(key)+':'+field,float(r[field]),s[field],0.00000051)
        if is_derived:
            check('Q03-DATA','.'.join(key)+': report month matches manifest',True,all(f['report_month'] in MONTHS for f in files if f['family']==r['dataset']))
        dictionary_rows.append(dict(dataset=key[0],raw_field=key[1],raw_type='derived' if is_derived else 'string',denominator=total,
                                    missing_pct=s['missing_pct'],redacted_pct=s['redacted_pct'],example_observed='DERIVED_FROM_MANIFEST' if is_derived else example_counts[key],
                                    meaning_vi=r['meaning_vi'],source_reference=r['source_reference'],original_verified_status=r['verified_status'],
                                    data_review='PASS' if not any(c['status']=='FAIL' and c['scope'].startswith('.'.join(key)+':') for c in checks) else 'FAIL',
                                    semantic_review='PENDING_OFFICIAL_DEFINITION_REVIEW',reviewer='TV5 assisted independent scan; not TV1 acceptance'))
    totals = {fam:sum(f['scanned_rows'] for f in files if f['family']==fam) for fam in VERSIONS}
    mismatches = {fam:sum(f['different_month_rows'] for f in files if f['family']==fam) for fam in VERSIONS}
    for family in VERSIONS:
        check('Q02',family+': baseline rows',EXPECTED_TOTALS[family],totals[family])
        check('Q07-SOURCE',family+': differing months retained in source',EXPECTED_MISMATCH[family],mismatches[family])
    check('Q02','total baseline rows',9181290,sum(totals.values()))
    check('Q01','total baseline bytes',301504795,sum(f['size_bytes'] for f in files))
    check('DQ-PROFILE','all TV2 per-file columns covered', len(tv2profile),len(profiles))
    failures = [c for c in checks if c['status']=='FAIL']
    input_paths = [ROOT / p for p in ['docs/03_source_inventory.csv','data/manifest/sha256.txt','docs/03_data_dictionary.csv','evidence/TV1_week2/baseline_crosscheck.csv','evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/file_summary.csv','evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_profile.csv','evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_quality_aggregated.csv','tests/tv5_source_audit.py']]
    summary = dict(run_id=args.run_id,started_at=start.isoformat(),completed_at=datetime.now(TZ).isoformat(),duration_seconds=round(time.monotonic()-started,3),
                   python=sys.version,pyarrow=pa.__version__,platform=platform.platform(),command=sys.argv,raw_root=str(raw),files=len(files),rows=sum(totals.values()),bytes=sum(f['size_bytes'] for f in files),
                   family_rows=totals,differing_month_rows=mismatches,profile_rows=len(profiles),dictionary_rows=len(dictionary_rows),
                   check_count=len(checks),pass_count=len(checks)-len(failures),fail_count=len(failures),
                   measurement_status='PASS' if not failures else 'FAIL',scope='Source Parquet and comparison to team reports only; no database/Power BI, historical reference-code validity or formal acceptance tested.',
                   input_sha256={str(p.relative_to(ROOT)):sha(p) for p in input_paths})
    write_csv(out/'inventory_crosscheck.csv',files)
    write_csv(out/'column_profile.csv',profiles)
    write_csv(out/'column_quality_aggregated.csv',quality_rows)
    write_csv(out/'dictionary_data_review.csv',dictionary_rows)
    write_csv(out/'checks.csv',checks)
    write_csv(out/'failures.csv',failures if failures else [dict(check_id='',test_id='',scope='No mismatches in executed measurement checks',expected='',actual='',status='NONE',tolerance='',reviewer='',tested_at='')])
    write_csv(out/'raw_immutability.csv',before_after)
    (out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    write_csv(ROOT/'reports/03_inventory_crosscheck.csv',files)
    write_csv(ROOT/'reports/qa_dictionary_data_review.csv',dictionary_rows)
    pointer=dict(run_id=args.run_id,path=str(out.relative_to(ROOT)),summary_sha256=sha(out/'summary.json'))
    (ROOT/'evidence/TV5_week1/LATEST_RUN.json').write_text(json.dumps(pointer,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    log(json.dumps({k:summary[k] for k in ('files','rows','bytes','family_rows','differing_month_rows','profile_rows','dictionary_rows','check_count','pass_count','fail_count','measurement_status','duration_seconds')},ensure_ascii=False,indent=2))
    log('OUTPUT: '+str(out.relative_to(ROOT)))
    log_file.close()
    return 1 if failures else 0


if __name__=='__main__':
    raise SystemExit(main())
