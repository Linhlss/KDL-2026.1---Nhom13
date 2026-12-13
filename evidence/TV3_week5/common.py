"""Shared provenance and read-only checks for the TV3 G5 delivery."""
from datetime import UTC, datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

from dotenv import dotenv_values
import psycopg
from psycopg import sql

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT/'etl'), str(ROOT/'tests'), str(ROOT/'evidence/TV3_week4')]

AGGREGATES = (
    'dw.dim_month', 'dw.dim_agency', 'dw.dim_action_category',
    'mart.workforce_monthly', 'mart.personnel_flows_monthly',
    'mart.personnel_flows_category_monthly', 'mart.dq_coverage_monthly',
    'mart.personnel_action_timing_monthly',
)
MONTH_TOTALS = [
    (202503, 2289192, 4862, 22061), (202504, 2271969, 7153, 24088),
    (202505, 2255056, 8813, 26415), (202506, 2241780, 9954, 19947),
    (202507, 2224444, 7760, 22640),
]


def save(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, default=str)+'\n')


def digest(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def settings(config):
    c = dotenv_values(config, interpolate=False)
    return {k[2:].lower(): c[k] for k in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if c.get(k)}


def pg_env(config):
    env = dict(os.environ)
    c = dotenv_values(config, interpolate=False)
    env.update({k: c[k] for k in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if c.get(k)})
    return env


def connect(config, database):
    return psycopg.connect(dbname=database, autocommit=True, connect_timeout=5, **settings(config))


def provenance(operator, script):
    return dict(operator=operator, purpose='TV3_LOCAL_TECHNICAL_VALIDATION',
                independent_tv5_acceptance='PENDING_TV5', demo_machine='NOT_SELECTED_BY_GROUP',
                freeze='PENDING_TV1', machine=platform.platform(), python=sys.version,
                started_at=datetime.now(UTC).isoformat(),
                code_commit=subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip(),
                script_sha256=digest(script),
                code_sha256={str(p.relative_to(ROOT)):digest(p) for directory in ('etl','sql')
                             for p in (ROOT/directory).rglob('*') if p.is_file() and p.suffix in ('.py','.sql')})


def fingerprint(conn, table, *, filter_column=None, filter_values=None, columns='*'):
    schema, name = table.split('.')
    keys = [r[0] for r in conn.execute('''
        SELECT a.attname FROM pg_index i
        JOIN pg_attribute a ON a.attrelid=i.indrelid AND a.attnum=ANY(i.indkey)
        WHERE i.indrelid=%s::regclass AND i.indisprimary
        ORDER BY array_position(i.indkey::smallint[], a.attnum)
    ''', (table,))]
    if not keys:
        raise ValueError('Stable primary-key order required for '+table)
    where = sql.SQL('')
    if filter_column is not None:
        if not filter_values: raise ValueError('Empty snapshot selection')
        where = sql.SQL(' WHERE {} IN ({})').format(sql.Identifier(filter_column),
                    sql.SQL(',').join(sql.Literal(v) for v in filter_values))
    selected = sql.SQL('*') if columns=='*' else sql.SQL(',').join(map(sql.Identifier,columns))
    query = sql.SQL('COPY (SELECT {} FROM {}{} ORDER BY {}) TO STDOUT (FORMAT BINARY)').format(
        selected, sql.Identifier(schema, name), where, sql.SQL(',').join(map(sql.Identifier, keys)))
    h = hashlib.sha256()
    with conn.cursor().copy(query) as reader:
        for block in reader: h.update(block)
    n = conn.execute(sql.SQL('SELECT count(*) FROM {}{}').format(sql.Identifier(schema,name),where)).fetchone()[0]
    return dict(rows=n, sha256=h.hexdigest(), ordering=keys, columns='ALL' if columns=='*' else columns,
                format='PostgreSQL typed binary COPY')


def baseline_selection(conn):
    result={}
    ids=[r[0] for r in conn.execute("SELECT file_id FROM raw_meta.source_file WHERE report_month BETWEEN '202503' AND '202506' ORDER BY file_id")]
    source_columns='file_id,family,report_month,version,filename,sha256,schema_hash,size_bytes,row_count,column_count,is_active,status'.split(',')
    result['raw_meta.source_file']=dict(filter_column='file_id',filter_values=ids,columns=source_columns)
    for family,fact in (('employment','fact_employment_snapshot'),('accessions','fact_accessions'),('separations','fact_separations')):
        for schema,table in (('staging',family+'_record'),('ods','ods_'+family+'_record'),('dw',fact)):
            result[schema+'.'+table]=dict(filter_column='file_id',filter_values=ids,
                columns=['file_id','source_row_ordinal'] if schema!='dw' else '*')
    for table,key in (('dw.dim_month','month_key'),('dw.dim_agency','agency_key'),('dw.dim_action_category','category_key')):
        values=[r[0] for r in conn.execute(sql.SQL('SELECT {} FROM {} ORDER BY {}').format(
            sql.Identifier(key),sql.Identifier(*table.split('.')),sql.Identifier(key)))]
        result[table]=dict(filter_column=key,filter_values=values)
    for table in AGGREGATES[3:]:
        result[table]=dict(filter_column='report_month_key' if table.endswith('timing_monthly') else 'month_key',
                          filter_values=[202503,202504,202505,202506])
    return result


def selected_snapshot(conn, selection):
    with conn.transaction():
        conn.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
        return {t:fingerprint(conn,t,**kwargs) for t,kwargs in selection.items()}


def business_snapshot(conn):
    from g3_pipeline import snapshot
    result = snapshot(conn)
    with conn.transaction():
        conn.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
        value = fingerprint(conn, 'mart.personnel_action_timing_monthly')
        result['mart.personnel_action_timing_monthly'] = {k:value[k] for k in ('rows','sha256')}
    return result


def monthly_kpis(conn):
    return conn.execute('''
        SELECT w.month_key,sum(w.headcount)::bigint,
          (SELECT sum(accessions)::bigint FROM mart.personnel_flows_monthly f WHERE f.month_key=w.month_key),
          (SELECT sum(separations)::bigint FROM mart.personnel_flows_monthly f WHERE f.month_key=w.month_key)
        FROM mart.workforce_monthly w GROUP BY w.month_key ORDER BY w.month_key
    ''').fetchall()


def schema_structure(conn):
    from verify_schema import structure
    result = structure(conn)
    result['functions'] = conn.execute('''
        SELECT n.nspname,p.proname,pg_get_function_identity_arguments(p.oid),pg_get_functiondef(p.oid)
        FROM pg_proc p JOIN pg_namespace n ON n.oid=p.pronamespace
        WHERE n.nspname IN ('raw_meta','staging','ref','ods','dw','mart','audit')
        ORDER BY 1,2,3
    ''').fetchall()
    result['sequences'] = conn.execute('''
        SELECT schemaname,sequencename,data_type,start_value,min_value,max_value,increment_by,cycle,cache_size
        FROM pg_sequences WHERE schemaname IN ('raw_meta','staging','ref','ods','dw','mart','audit')
        ORDER BY 1,2
    ''').fetchall()
    return result
