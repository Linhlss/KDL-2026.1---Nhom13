"""Verify the exact shipped 7-table archive against a full G3 DB by business identity."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'etl'),str(ROOT/'tests')]
from dotenv import dotenv_values
from g2_pipeline import connect
from g2_test_support import temporary_database
from g2_transfer import TABLES


def canonical(conn,table):
    if table=='dw.dim_agency':
        query="SELECT to_jsonb(t)-'agency_key' FROM dw.dim_agency t"
    elif table=='dw.dim_action_category':
        query="SELECT to_jsonb(t)-'category_key' FROM dw.dim_action_category t"
    elif table.startswith('mart.') and table!='mart.dq_coverage_monthly':
        query=("SELECT (to_jsonb(t)-'agency_key') || jsonb_build_object('agency_identity',jsonb_build_array(a.month_key,a.agency_code)) "
               "FROM "+table+" t JOIN dw.dim_agency a USING(agency_key)")
        if table=='mart.personnel_flows_category_monthly':
            query=("SELECT (to_jsonb(t)-'agency_key'-'category_key') || jsonb_build_object("
                   "'agency_identity',jsonb_build_array(a.month_key,a.agency_code),"
                   "'category_identity',jsonb_build_array(c.month_key,c.family,c.category_code)) "
                   "FROM "+table+" t JOIN dw.dim_agency a USING(agency_key) JOIN dw.dim_action_category c USING(category_key)")
    else: query='SELECT to_jsonb(t) FROM '+table+' t'
    return sorted(json.dumps(row[0],sort_keys=True,ensure_ascii=False) for row in conn.execute(query))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--database',required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    artifact=ROOT/'handoff/TV3_G3/workforce_g3.dump'
    digest=hashlib.sha256(artifact.read_bytes()).hexdigest()
    if digest!=artifact.with_suffix('.dump.sha256').read_text().split()[0]: raise ValueError('Shipped dump checksum differs')
    settings=dotenv_values(args.config,interpolate=False)
    env=dict(os.environ);env.update({k:settings[k] for k in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if settings.get(k)})
    result=dict(status='PASS',artifact=str(artifact.relative_to(ROOT)),sha256=digest,bytes=artifact.stat().st_size,tables={},
                comparison_scope='Every aggregate field and natural-key relationship; surrogate allocation may differ across independent DBs')
    with connect(args) as source, source.transaction(), temporary_database(args.config) as restored:
        source.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
        subprocess.run(['pg_restore','--no-owner','--no-acl','--exit-on-error','-d',restored.info.dbname,str(artifact)],env=env,check=True)
        actual={schema+'.'+name for schema,name in restored.execute("SELECT schemaname,tablename FROM pg_tables WHERE schemaname NOT IN ('pg_catalog','information_schema')")}
        if actual!=set(TABLES):raise ValueError('Unexpected shipped table scope')
        for table in TABLES:
            before,after=canonical(source,table),canonical(restored,table)
            if before!=after: raise ValueError('Shipped business rows differ: '+table)
            result['tables'][table]=dict(rows=len(after),canonical_sha256=hashlib.sha256('\n'.join(after).encode()).hexdigest())
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('PASS shipped dump checksum, exact table scope and business rows/relationships for all 7 tables')


if __name__=='__main__':main()
