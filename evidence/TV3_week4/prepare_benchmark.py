"""Copy a validated full G3 database into a new, explicitly marked benchmark sandbox."""
import argparse
import hashlib
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

import psycopg
from dotenv import dotenv_values
from psycopg import sql

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'etl'))
from g2_pipeline import rows
MARKER='TV3 isolated benchmark sandbox'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--source',required=True,help='full DB, including Facts; requires no active clients when copied')
    parser.add_argument('--target',required=True,help='new database; existing databases are refused')
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if args.source==args.target: parser.error('Source and target must differ')
    if not args.config.is_file(): parser.error('Config file is missing')
    config=dotenv_values(args.config,interpolate=False)
    settings={key[2:].lower():config[key] for key in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if config.get(key)}
    with psycopg.connect(dbname=args.source,autocommit=True,**settings) as source:
        inventory=rows(ROOT/'docs/03_source_inventory.csv')
        expected=sorted((r['family'],r['report_month'],r['filename'],r['sha256'],int(r['row_count'])) for r in inventory)
        actual=source.execute("SELECT family,report_month,filename,sha256,row_count FROM raw_meta.source_file WHERE is_active AND status='LOADED' ORDER BY 1,2,3").fetchall()
        if actual!=expected: raise ValueError('Source identity does not match the 12-file baseline')
        script='\n'.join(line for line in (ROOT/'sql/tests/08_g3_full_baseline.sql').read_text(encoding='utf-8').splitlines() if not line.startswith('\\'))
        source.execute(script)
    with psycopg.connect(dbname='postgres',autocommit=True,**settings) as admin:
        if admin.execute('SELECT 1 FROM pg_database WHERE datname=%s',(args.target,)).fetchone():
            raise ValueError('Benchmark target exists; choose a new database name')
        admin.execute(sql.SQL('CREATE DATABASE {} TEMPLATE {} STRATEGY FILE_COPY').format(sql.Identifier(args.target),sql.Identifier(args.source)))
        admin.execute(sql.SQL('COMMENT ON DATABASE {} IS {}').format(sql.Identifier(args.target),sql.Literal(MARKER)))
    result=dict(source=args.source,target=args.target,created_at=datetime.now(UTC).isoformat(),marker=MARKER,
                inventory_sha256=hashlib.sha256((ROOT/'docs/03_source_inventory.csv').read_bytes()).hexdigest(),source_baseline='PASS')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('PASS full source validated; fresh benchmark sandbox created:',args.target,flush=True)


if __name__=='__main__': main()
