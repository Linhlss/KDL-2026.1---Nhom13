"""Week-4 regression: truthful DAX states, preserved evidence and benchmark isolation.

All submitted DAX values in this test are explicitly synthetic fixtures. They are
never written into the project's real reconciliation table.
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'etl'),str(ROOT/'evidence/TV3_week4'),str(ROOT/'tests')]
from g2_model import build_model
from g2_model_checks import fixture
from g2_test_support import temporary_database
from sql_dax_checks import assess, case_id, reconcile


def read(path):
    with path.open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f))


def write(path,records):
    with path.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(records[0])); writer.writeheader();writer.writerows(records)


def contract():
    ref=dict(case_id='synthetic',kpi='K01',sql_value='0',sql_is_blank='false',value_unit='count',data_version='fixture')
    actual=dict(case_id='synthetic',dax_value='0',dax_is_blank='false',value_unit='count',display_decimals='0',
                operator='TEST_FIXTURE',report_version='synthetic-only',data_version='fixture',evidence='test://synthetic')
    report = 'synthetic-only'
    assert assess(ref,actual,report)[0]=='PASS'
    assert assess(ref,actual,None)[0]=='PENDING_REPORT_VERSION'
    assert assess(ref,actual,'new-report')[0]=='STALE_REPORT_VERSION'
    assert assess(ref,{**actual,'dax_value':'','dax_is_blank':'false'},report)[0]=='PENDING_TV4'
    assert assess({**ref,'sql_value':'','sql_is_blank':'true'},{**actual,'dax_value':'','dax_is_blank':'true'},report)[0]=='PASS'
    assert assess({**ref,'sql_value':'','sql_is_blank':'true'},actual,report)[0]=='FAIL'
    assert assess(ref,{**actual,'dax_value':'','dax_is_blank':'true'},report)[0]=='FAIL'
    assert assess(ref,{**actual,'data_version':'old'},report)[0]=='STALE_VERSION'
    stale=reconcile([ref],[{**actual,'data_version':'old'}],report)[0]
    assert stale['data_version']=='fixture' and stale['dax_data_version']=='old'
    assert assess(ref,{**actual,'evidence':''},report)[0]=='PENDING_EVIDENCE'
    ratio={**ref,'kpi':'K04','sql_value':'0.207644','value_unit':'ratio'}
    assert assess(ratio,{**actual,'dax_value':'20.76','value_unit':'percent','display_decimals':'2'},report)[0]=='PASS'
    assert assess(ratio,{**actual,'dax_value':'20.76','value_unit':'ratio','display_decimals':'2'},report)[0]=='FAIL'
    for value in ('NaN','Infinity','1.5'):
        try: assess(ref,{**actual,'dax_value':value},report)
        except ValueError: pass
        else: raise AssertionError('Invalid count accepted: '+value)
    for records in ([actual,actual],[{**actual,'case_id':'unknown'}]):
        try: reconcile([ref],records,report)
        except ValueError: pass
        else: raise AssertionError('Duplicate/unknown actual accepted')
    assert case_id('K01',{'month':202504,'agency':'AA'})==case_id('K01',{'agency':'AA','month':202504})
    assert case_id('K01',{'month':202504,'agency':'AA'})!=case_id('K01',{'month':202504,'agency':'BB'})
    assert reconcile([ref],[],None)[0]['value_unit']=='count'
    print('PASS zero/BLANK, percent units/precision, metadata/version, invalid values and stable case IDs')


def integration(config):
    with TemporaryDirectory(prefix='tv3-week4-') as directory, temporary_database(config) as conn:
        out=Path(directory)/'reference'; fixture(conn)
        with conn.transaction(): build_model(conn,'202504');build_model(conn,'202505')
        command=[sys.executable,str(ROOT/'evidence/TV3_week4/build_sql_dax_reference.py'),'--config',str(config),
                 '--database',conn.info.dbname,'--output-dir',str(out),'--data-version','fixture','--operator','TEST_FIXTURE']
        subprocess.run(command,check=True)
        data=read(out/'sql_dax_reference.csv')
        assert all(r['value_unit'] in ('count','ratio') for r in data)
        assert all(r['status'] in ('PENDING_TV4','SQL_ONLY') for r in data)
        selected=[next(r for r in data if r['kpi']=='K01'),next(r for r in data if r['kpi']=='K02' and r['sql_is_blank']=='true')]
        first,second=selected
        def actual(row):
            return dict(case_id=row['case_id'],dax_value=row['sql_value'],dax_is_blank=row['sql_is_blank'],value_unit=row['value_unit'],
                        display_decimals='0',operator='TEST_FIXTURE',report_version='synthetic-only',data_version='fixture',evidence='test://synthetic')
        inputs=Path(directory)/'actual.csv'; write(inputs,[actual(first)])
        process=subprocess.run(command+['--actuals',str(inputs)],capture_output=True,text=True)
        assert process.returncode == 2 and '--report-version is required' in process.stderr
        subprocess.run(command+['--actuals',str(inputs),'--report-version','synthetic-only'],check=True)
        template=out/'sql_dax_actuals_template.csv'
        before=template.read_bytes()
        write(inputs,[actual(second)])
        subprocess.run(command+['--actuals',str(inputs)],check=True)
        subprocess.run(command,check=True)
        filled={r['case_id']:r for r in read(out/'sql_dax_reference.csv')}
        assert filled[first['case_id']]['status']=='PASS'
        assert filled[second['case_id']]['status']=='PASS'
        assert template.read_bytes()==before
        # Bumping the report under the same dump must retire all old actuals.
        new_report = 'synthetic-v2'
        write(inputs,[{**actual(first),'report_version':new_report}])
        subprocess.run(command+['--actuals',str(inputs),'--report-version',new_report],check=True)
        subprocess.run(command,check=True)
        retested={r['case_id']:r for r in read(out/'sql_dax_reference.csv')}
        assert retested[first['case_id']]['status']=='PASS'
        assert retested[second['case_id']]['status']=='STALE_REPORT_VERSION'
        assert retested[second['case_id']]['dax_report_version']=='synthetic-only'
        assert json.loads((out/'sql_dax_manifest.json').read_text())['expected_report_version']==new_report
        print('PASS old report evidence stays stale when the dump is unchanged')
        # A refresh must retain the actual's own version, even when the SQL
        # number happens to be identical in two data versions.
        changed_version=command.copy()
        changed_version[changed_version.index('--data-version')+1]='fixture-v2'
        subprocess.run(changed_version,check=True)
        subprocess.run(changed_version,check=True)
        versioned={r['case_id']:r for r in read(out/'sql_dax_reference.csv')}
        for row in selected:
            assert versioned[row['case_id']]['status']=='STALE_VERSION'
            assert versioned[row['case_id']]['data_version']=='fixture-v2'
            assert versioned[row['case_id']]['dax_data_version']=='fixture'
        print('PASS repeated exports never relabel an old actual as the current data version')
        # A SQL-side change must not silently bless or erase a previous actual.
        corrupted=read(out/'sql_dax_reference.csv')
        next(r for r in corrupted if r['case_id']==first['case_id'])['sql_value']='999'
        write(out/'sql_dax_reference.csv',corrupted)
        snapshot=(out/'sql_dax_reference.csv').read_bytes()
        process=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        assert process.returncode!=0 and 'SQL changed for a filled DAX case' in process.stdout
        assert (out/'sql_dax_reference.csv').read_bytes()==snapshot
        print('PASS real SQL export, partial actual import, retained prior evidence/template and stale SQL rejection')
        indexes=conn.execute("SELECT schemaname,indexname,indexdef FROM pg_indexes WHERE schemaname IN ('dw','mart') ORDER BY 1,2").fetchall()
        process=subprocess.run([sys.executable,str(ROOT/'evidence/TV3_week4/run_benchmark.py'),'--config',str(config),
                                '--database',conn.info.dbname,'--operator','TEST_FIXTURE','--output',str(Path(directory)/'unsafe-bench')],
                               stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        assert process.returncode!=0 and 'not a prepared benchmark sandbox' in process.stdout
        assert conn.execute("SELECT schemaname,indexname,indexdef FROM pg_indexes WHERE schemaname IN ('dw','mart') ORDER BY 1,2").fetchall()==indexes
        print('PASS benchmark refuses unmarked database before modifying indexes')
    print('PASS disposable fixtures removed; no real DAX or TV5 sign-off created')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,required=True)
    args=parser.parse_args();contract();integration(args.config.resolve())
