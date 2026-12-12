"""Rebuild the pinned baseline in a new database; record actual operator and scope.

This is technical evidence from the machine on which it runs. It never grants
TV5 acceptance, designates the final demo machine, or freezes the group release.
"""
import argparse
from datetime import UTC, datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
from time import perf_counter

import psycopg
from psycopg import sql
from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[2]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config', type=Path, required=True)
    p.add_argument('--raw-dir', type=Path, required=True)
    p.add_argument('--database', required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--operator', required=True)
    a = p.parse_args()
    a.config, a.raw_dir, a.output = a.config.resolve(), a.raw_dir.resolve(), a.output.resolve()
    if not a.config.is_file() or not a.raw_dir.is_dir():
        p.error('Existing config and raw directory are required')
    if a.output.exists() or not a.database.startswith('tv3_w5_'):
        p.error('Choose a new output directory and a new tv3_w5_ database')
    cfg = dotenv_values(a.config, interpolate=False)
    settings = {k[2:].lower(): cfg[k] for k in ('PGHOST','PGPORT','PGUSER','PGPASSWORD') if cfg.get(k)}
    a.output.mkdir(parents=True)
    manifest = {
        'scope': 'BASELINE_12_FILES_202503_202506', 'status': 'RUNNING',
        'operator': a.operator, 'purpose': 'TV3_LOCAL_TECHNICAL_REPLAY',
        'machine': platform.platform(), 'python': sys.version, 'database': a.database,
        'started_at': datetime.now(UTC).isoformat(), 'steps': [],
        'code_commit': subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip(),
        'code_sha256': {str(f.relative_to(ROOT)): hashlib.sha256(f.read_bytes()).hexdigest()
                        for directory in ('etl','sql','tests') for f in (ROOT/directory).rglob('*')
                        if f.is_file() and f.suffix in ('.py','.sql')},
        'runner_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'independent_tv5_acceptance': 'PENDING_TV5',
        'demo_machine': 'NOT_SELECTED_BY_GROUP', 'freeze': 'PENDING_TV1',
    }
    def save():
        (a.output/'baseline_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    def run(label, args):
        print('RUN', label, flush=True)
        start = perf_counter()
        with (a.output/(label+'.log')).open('w') as stream:
            result = subprocess.run(args, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
        manifest['steps'].append({'step':label, 'args':args, 'exit_code':result.returncode,
                                  'seconds':round(perf_counter()-start, 3)})
        save()
        print('RESULT', label, result.returncode, flush=True)
        if result.returncode:
            raise RuntimeError(label+' failed; inspect its retained log')
    save()
    try:
        with psycopg.connect(dbname='postgres', autocommit=True, connect_timeout=5, **settings) as admin:
            if admin.execute('SELECT 1 FROM pg_database WHERE datname=%s', (a.database,)).fetchone():
                raise ValueError('Database exists; no data was reset')
            manifest['postgres'] = admin.execute('SELECT version()').fetchone()[0]
            admin.execute(sql.SQL('CREATE DATABASE {}').format(sql.Identifier(a.database)))
        py = sys.executable
        run('00_sources', [py,'-u','etl/fetch_baseline.py','--raw-dir',str(a.raw_dir)])
        for test in ('g2_source_checks','g2_model_checks','g2_replay_checks','g3_full_checks','g2_coverage_checks','tv3_week4_checks'):
            run(test, [py,'-u','tests/'+test+'.py','--config',str(a.config)])
        run('01_pipeline', [py,'-u','etl/g3_pipeline.py','--config',str(a.config),'--database',a.database,
                            '--raw-dir',str(a.raw_dir),'--report-dir',str(a.output/'reports'),
                            '--verify-rerun','--quality-check'])
        run('02_baseline_audit', [py,'-u','handoff/G5_TECHNICAL/audit_warehouse.py',
                                 '--config',str(a.config),'--database',a.database,'--raw-dir',str(a.raw_dir),
                                 '--operator',a.operator,'--output',str(a.output/'audit')])
        manifest['status'] = 'PASS'
    except BaseException as e:
        manifest.update(status='FAIL', error=type(e).__name__+': '+str(e))
        raise
    finally:
        manifest['finished_at'] = datetime.now(UTC).isoformat()
        save()
    print('PASS baseline technical replay; independent acceptance remains separately recorded', flush=True)


if __name__ == '__main__':
    main()
