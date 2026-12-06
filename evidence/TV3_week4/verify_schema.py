"""Restore the shipped schema in a disposable DB and compare structural definitions."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT/'etl'), str(ROOT/'tests')]
from dotenv import dotenv_values
from g2_pipeline import connect
from g2_test_support import temporary_database


def structure(conn):
    scope = "n.nspname IN ('raw_meta','staging','ref','ods','dw','mart','audit')"
    queries = {
        'relations': f"SELECT n.nspname,c.relname,c.relkind FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE {scope} AND c.relkind IN ('r','v') ORDER BY 1,2",
        'columns': f"SELECT n.nspname,c.relname,a.attname,format_type(a.atttypid,a.atttypmod),a.attnotnull,a.attidentity,pg_get_expr(d.adbin,d.adrelid) FROM pg_attribute a JOIN pg_class c ON c.oid=a.attrelid JOIN pg_namespace n ON n.oid=c.relnamespace LEFT JOIN pg_attrdef d ON d.adrelid=c.oid AND d.adnum=a.attnum WHERE {scope} AND c.relkind IN ('r','v') AND a.attnum>0 AND NOT a.attisdropped ORDER BY 1,2,a.attnum",
        'constraints': f"SELECT n.nspname,c.relname,k.conname,k.contype,k.convalidated,pg_get_constraintdef(k.oid) FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_namespace n ON n.oid=c.relnamespace WHERE {scope} ORDER BY 1,2,3",
        'indexes': f"SELECT n.nspname,c.relname,i.relname,pg_get_indexdef(i.oid) FROM pg_index x JOIN pg_class c ON c.oid=x.indrelid JOIN pg_class i ON i.oid=x.indexrelid JOIN pg_namespace n ON n.oid=c.relnamespace WHERE {scope} ORDER BY 1,2,3",
        'views': f"SELECT n.nspname,c.relname,pg_get_viewdef(c.oid) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE {scope} AND c.relkind='v' ORDER BY 1,2",
    }
    return {key: [list(row) for row in conn.execute(query)] for key,query in queries.items()}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--database',required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    schema=ROOT/'handoff/TV3_schema/workforce_schema.sql'
    digest=hashlib.sha256(schema.read_bytes()).hexdigest()
    expected=schema.with_suffix('.sql.sha256').read_text(encoding='utf-8').split()[0]
    if digest!=expected: raise ValueError('Shipped schema SHA-256 differs')
    config=dotenv_values(args.config,interpolate=False)
    env=dict(os.environ)
    env.update({key:config[key] for key in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if config.get(key)})
    with connect(args) as source, temporary_database(args.config) as restored:
        subprocess.run(['psql','-X','-v','ON_ERROR_STOP=1','-d',restored.info.dbname,'-f',str(schema)],env=env,check=True,stdout=subprocess.DEVNULL)
        before,after=structure(source),structure(restored)
        differences={key:dict(source=before[key],restored=after[key]) for key in before if before[key]!=after[key]}
        result=dict(status='FAIL' if differences else 'PASS',schema_sha256=digest,database=args.database,
                    counts={key:len(value) for key,value in before.items()},differences=differences)
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        if differences: raise ValueError('Schema definitions differ: '+', '.join(differences))
    print('PASS shipped schema checksum and exact relation/column/constraint/index/view definitions',flush=True)


if __name__=='__main__': main()
