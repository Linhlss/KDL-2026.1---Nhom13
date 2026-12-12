"""P1 failure and atomic-publication regression using tiny isolated fixtures.

Only HTTP transport/catalog responses are substituted. PostgreSQL, Parquet
validation, COPY, transactions, Fact/Mart builds and release decisions are real.
These fixture rows are not HR evidence and never enter the demo database.
"""
import argparse
from datetime import UTC, datetime
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import pyarrow as pa
import pyarrow.parquet as pq

ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'etl'),str(ROOT/'evidence/TV3_week5')]
import opm_update as opm
from g2_pipeline import FAMILIES, initialize, source_load, verify_file
from g2_model import build_model
from g2_test_support import temporary_database
from common import AGGREGATES, digest, fingerprint, save


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    if a.output.exists(): p.error('Choose a new regression output file')
    results=[]
    def passed(case):
        results.append(dict(test_id=case,status='PASS',scope='ISOLATED_FIXTURE',tested_at=datetime.now(UTC).isoformat()))
        print('PASS',case,flush=True)
    with TemporaryDirectory(prefix='tv3-w5-fixtures-') as temporary, temporary_database(a.config) as conn:
        root=Path(temporary); fixtures=root/'http'; fixtures.mkdir()
        cache=root/'raw';cache.mkdir()
        args=SimpleNamespace(config=a.config,database=conn.info.dbname,raw_dir=cache,
                             report_dir=root/'reports',batch_size=1000,through='202507',apply=True)
        initialize(conn)
        def make(family,month,*,count='1',business_month=None,drop_column=None):
            columns=[r[0] for r in conn.execute('''SELECT column_name FROM information_schema.columns
                WHERE table_schema='staging' AND table_name=%s AND data_type='text' ORDER BY ordinal_position''',
                (family+'_record',))]
            data={n:None for n in columns}
            data.update(count=count,agency_code='AA',agency='Fixture Agency')
            if family=='employment': data['snapshot_yyyymm']=business_month or month
            else:
                data['personnel_action_effective_date_yyyymm']=business_month or month
                stem='accession' if family=='accessions' else 'separation'
                data[stem+'_category_code']='AC' if family=='accessions' else 'SC'
                data[stem+'_category']='Fixture Category'
            if drop_column: data.pop(drop_column)
            version='v4' if family=='employment' else 'v5'
            release=dict(family=family,report_month=month,version=version,
                         filename=f'{family}_{month}_{version}.parquet',source_url='fixture://'+family+'/'+month)
            path=fixtures/release['filename']
            pq.write_table(pa.table({n:pa.array([v],type=pa.string()) for n,v in data.items()}),path)
            return path,release,set(columns)
        base=[]
        for family in FAMILIES:
            path,release,columns=make(family,'202504')
            item=opm.inspect_download(path,release,columns)
            (cache/path.name).write_bytes(path.read_bytes())
            source_load(conn,args,item,'FIXTURE_ONLY');base.append(item)
        with conn.transaction():build_model(conn,'202504')
        def snap(): return {t:fingerprint(conn,t) for t in AGGREGATES}
        original=snap()
        def execute(releases,*,fault=False):
            receipt={'code_version':'FIXTURE_ONLY','files':[]}
            def transport(url):
                for month in releases.values():
                    for release in month.values():
                        if url==release['source_url']: return (fixtures/release['filename']).open('rb')
                raise AssertionError('Unexpected HTTP request')
            real_load=opm.source_load; calls=0
            def failing_load(*values,**kwargs):
                nonlocal calls
                calls+=1
                if calls==2: raise RuntimeError('INJECTED_SECOND_FAMILY_FAILURE')
                return real_load(*values,**kwargs)
            with patch.object(opm,'catalog',return_value=releases),patch.object(opm,'open_opm',side_effect=transport):
                if fault:
                    with patch.object(opm,'source_load',side_effect=failing_load): return opm.run(args,receipt),receipt
                return opm.run(args,receipt),receipt
        future={}
        for family in FAMILIES:
            _,release,_=make(family,'202507');future[family]=release
        state,receipt=execute({'202507':{k:v for k,v in future.items() if k!='separations'}})
        assert state=='NO_NEW_MONTH' and receipt['plan'][-1]['status']=='AWAITING_FILES' and snap()==original
        passed('P1_MISSING_FAMILY_PRESERVES_PUBLISHED_DATA')
        revised={r['family']:{**r,'version':'v99'} for r in base}
        state,receipt=execute({'202504':revised})
        assert state=='NO_NEW_MONTH' and receipt['plan'][0]['status']=='VERSION_REVIEW' and snap()==original
        passed('P1_REPUBLISH_REQUIRES_VERSION_REVIEW')
        for case,kwargs in (
            ('P1_COUNT_NOT_ONE_REJECTED',dict(count='2')),
            ('P1_MALFORMED_MONTH_REJECTED',dict(business_month='202513')),
            ('P1_SNAPSHOT_WRONG_PERIOD_REJECTED',dict(business_month='202506')),
            ('P1_SCHEMA_DRIFT_REJECTED',dict(drop_column='agency_code')),
        ):
            path,release,columns=make('employment','202507',**kwargs)
            try: opm.inspect_download(path,release,columns)
            except ValueError: pass
            else: raise AssertionError(case+' falsely accepted')
            assert snap()==original
            passed(case)
        for family in FAMILIES: make(family,'202507')
        # A valid Parquet republished under an existing identity must fail the registered checksum.
        item=base[0];path=cache/item['filename'];old=path.read_bytes()
        altered=pq.read_table(path).set_column(0,pq.read_table(path).schema.field(0),pa.array(['2'],type=pa.string()))
        pq.write_table(altered,path)
        try:
            try: verify_file(path,item)
            except ValueError: pass
            else: raise AssertionError('A changed registered file passed its original SHA-256')
        finally: path.write_bytes(old)
        assert snap()==original
        passed('P1_REGISTERED_CHECKSUM_CHANGE_REJECTED')
        try: execute({'202507':future},fault=True)
        except RuntimeError as e:
            if str(e)!='INJECTED_SECOND_FAMILY_FAILURE': raise
        else: raise AssertionError('Injected second-family failure was swallowed')
        assert conn.execute("SELECT count(*) FROM raw_meta.source_file WHERE report_month='202507'").fetchone()[0]==0
        for family in FAMILIES:
            assert conn.execute('SELECT count(*) FROM ods.ods_'+family+"_record WHERE report_month='202507'").fetchone()[0]==0
        assert snap()==original
        passed('P1_SECOND_FAMILY_FAILURE_ROLLS_BACK_WHOLE_RELEASE')
        state,receipt=execute({'202507':future})
        assert state=='APPLIED' and receipt['applied_month']=='202507'
        assert conn.execute("SELECT count(*) FROM raw_meta.source_file WHERE report_month='202507' AND status='LOADED'").fetchone()[0]==3
        after=snap()
        assert conn.execute('SELECT sum(headcount) FROM mart.workforce_monthly WHERE month_key=202507').fetchone()[0]==1
        assert conn.execute('SELECT sum(actions) FROM mart.personnel_action_timing_monthly WHERE report_month_key=202507').fetchone()[0]==2
        passed('P1_COMPLETE_RELEASE_PUBLISHES_FACT_AND_TIMING_MART')
        state,_=execute({'202507':future})
        assert state=='NO_NEW_MONTH' and snap()==after
        passed('P1_REPEAT_KEEPS_ALL_EIGHT_AGGREGATES_UNCHANGED')
    save(a.output,dict(status='PASS',checks=len(results),results=results,source_sha256=digest(__file__),
                       scope='FIXTURES_ONLY_NOT_DEMO_OR_TV5_ACCEPTANCE'))


if __name__=='__main__':main()
