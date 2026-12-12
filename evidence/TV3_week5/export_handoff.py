"""Export G5's eight aggregate tables and full schema, then restore and compare.

Only the aggregate dump is suitable for the repository. The full source database
is reconstructed from Parquet; its row-level records are never exported here.
"""
import argparse
from datetime import UTC, datetime
from pathlib import Path
import subprocess

from psycopg import sql

from common import (AGGREGATES, MONTH_TOTALS, ROOT, connect, digest, fingerprint,
                    monthly_kpis, pg_env, provenance, save, schema_structure)
from g2_transfer import table_blocks
from g2_test_support import temporary_database


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',type=Path,required=True)
    p.add_argument('--database',required=True)
    p.add_argument('--target',required=True,help='new aggregate-only DB, must start tv3_w5_')
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--operator',required=True)
    a=p.parse_args()
    if a.target==a.database or not a.target.startswith('tv3_w5_'):
        p.error('Choose a distinct new tv3_w5_ aggregate target')
    if a.output.exists(): p.error('Output exists; preserve it and choose a new directory')
    a.output.mkdir(parents=True)
    report=provenance(a.operator,__file__)
    report.update(status='RUNNING',source_database=a.database,aggregate_database=a.target,
                  aggregate_scope=list(AGGREGATES),full_data_exported=False)
    env=pg_env(a.config)
    try:
        with connect(a.config,'postgres') as admin:
            if admin.execute('SELECT 1 FROM pg_database WHERE datname=%s',(a.target,)).fetchone():
                raise ValueError('Target exists; no existing database was reset')
            admin.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(a.target)))
        definitions={}
        for path in ('sql/03_dw_ddl.sql','sql/04_create_marts.sql'):
            definitions.update(table_blocks((ROOT/path).read_text()))
        if set(AGGREGATES)-definitions.keys(): raise ValueError('Missing aggregate DDL')
        with connect(a.config,a.database) as source, connect(a.config,a.target) as target:
            with source.transaction(), target.transaction():
                source.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
                target.execute('CREATE SCHEMA dw; CREATE SCHEMA mart')
                for table in AGGREGATES:
                    # Reuse exact checked DDL, including the P2 Mart and its two month FKs.
                    target.execute('CREATE TABLE IF NOT EXISTS '+table+' '+definitions[table])
                    ident=sql.Identifier(*table.split('.'))
                    with source.cursor().copy(sql.SQL('COPY {} TO STDOUT (FORMAT BINARY)').format(ident)) as reader:
                        with target.cursor().copy(sql.SQL('COPY {} FROM STDIN (FORMAT BINARY)').format(ident)) as writer:
                            for block in reader: writer.write(block)
                report['source_aggregates']={t:fingerprint(source,t) for t in AGGREGATES}
                report['copied_aggregates']={t:fingerprint(target,t) for t in AGGREGATES}
                if report['source_aggregates']!=report['copied_aggregates']:
                    raise ValueError('Aggregate transfer changed counts or typed business values')
                if monthly_kpis(target)!=MONTH_TOTALS:
                    raise ValueError('Five-period KPI totals differ from the pinned G5 baseline')
                target.execute("COMMENT ON SCHEMA mart IS 'TV3 G5 aggregate handoff, 03-07/2025; no raw/ODS/Fact data'")
        dump=a.output/'workforce_g5_aggregate.dump'
        schema=a.output/'workforce_g5_schema.sql'
        subprocess.run(['pg_dump','-d',a.target,'-Fc','--no-owner','--no-acl','-f',str(dump)],env=env,check=True)
        subprocess.run(['pg_dump','-d',a.database,'--schema-only','--no-owner','--no-acl','-f',str(schema)],env=env,check=True)
        for path in (dump,schema):
            path.with_suffix(path.suffix+'.sha256').write_text(digest(path)+'  '+path.name+'\n')
        with connect(a.config,a.database) as source, temporary_database(a.config) as restored:
            subprocess.run(['pg_restore','--exit-on-error','--no-owner','--no-acl','-d',restored.info.dbname,str(dump)],
                           env=env,check=True)
            tables={s+'.'+t for s,t in restored.execute("SELECT schemaname,tablename FROM pg_tables WHERE schemaname NOT IN ('pg_catalog','information_schema')")}
            if tables!=set(AGGREGATES): raise ValueError('Dump scope is not exactly the approved eight aggregate tables')
            report['restored_aggregates']={t:fingerprint(restored,t) for t in AGGREGATES}
            if report['source_aggregates']!=report['restored_aggregates']:
                raise ValueError('Dump restore changed typed rows, columns or keys')
            if monthly_kpis(restored)!=MONTH_TOTALS: raise ValueError('Restored monthly KPIs differ')
            report['monthly_kpis']=monthly_kpis(restored)
            report['aggregate_foreign_keys']=restored.execute("SELECT count(*) FROM pg_constraint WHERE contype='f' AND connamespace IN ('dw'::regnamespace,'mart'::regnamespace)").fetchone()[0]
            if restored.execute("SELECT count(*) FROM pg_constraint WHERE NOT convalidated").fetchone()[0]:
                raise ValueError('Restored constraints are not validated')
        with connect(a.config,a.database) as source, temporary_database(a.config) as restored:
            subprocess.run(['psql','-X','-v','ON_ERROR_STOP=1','-d',restored.info.dbname,'-f',str(schema)],
                           env=env,check=True,stdout=subprocess.DEVNULL)
            expected,actual=schema_structure(source),schema_structure(restored)
            differences=[k for k in expected if expected[k]!=actual[k]]
            report['schema_counts']={k:len(v) for k,v in expected.items()}
            report['schema_differences']=differences
            if differences: raise ValueError('Full schema restore differs: '+', '.join(differences))
        report.update(status='PASS',dump_sha256=digest(dump),schema_sha256=digest(schema),
                      aggregate_restore='EXACT_TYPED_ROWS_AND_KEYS',schema_restore='EXACT_DEFINITIONS',
                      recipient_replay='PENDING_RECIPIENT',postgres_version=subprocess.check_output(['pg_dump','--version'],text=True).strip())
    except BaseException as e:
        report.update(status='FAIL',error=type(e).__name__+': '+str(e));raise
    finally:
        report['finished_at']=datetime.now(UTC).isoformat()
        save(a.output/'handoff_check.json',report)
    print('PASS eight-table aggregate dump and complete schema restored in separate disposable databases')


if __name__=='__main__': main()
