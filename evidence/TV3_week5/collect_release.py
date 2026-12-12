"""Publish selected non-secret evidence from a complete clean week-5 replay.

Copies only aggregate outputs and metadata. Raw Parquet and local configs are
never selected. Absolute machine paths are normalized with original/published
checksums retained in the publication receipt.
"""
import argparse
from datetime import datetime
import json
from pathlib import Path
import shutil
import sys
from zoneinfo import ZoneInfo

from common import ROOT, digest, save


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',type=Path,required=True)
    p.add_argument('--label',default='20261213')
    a=p.parse_args();a.run=a.run.resolve()
    replay=json.loads((a.run/'replay_manifest.json').read_text())
    final=a.run/'final'
    technical=json.loads((final/'technical_manifest.json').read_text())
    g5=json.loads((final/'g5_verification/g5_verification.json').read_text())
    handoff=json.loads((final/'handoff/handoff_check.json').read_text())
    comparison=json.loads((final/'v18/v18_comparison.json').read_text())
    benchmark=json.loads((final/'benchmark/benchmark_manifest.json').read_text())
    mapping=json.loads((a.run/'mapping/mapping_receipt.json').read_text())
    refs=json.loads((final/'sql_reference/sql_dax_manifest.json').read_text())
    if replay['status']!='PASS_TV3_CLEAN_REPLAY' or technical['status']!='PASS_TECHNICAL_DELIVERY':
        p.error('A complete successful clean replay is required; partial runs are not published')
    if g5['status']!='PASS' or handoff['status']!='PASS' or mapping['status']!='PASS' or comparison['matched']!=34 or benchmark['status']!='PASS':
        p.error('A required technical proof is missing or failed')
    evidence=ROOT/'evidence/TV3_week5'/('run_'+a.label)
    reports=ROOT/'reports/week5';package=ROOT/'handoff/TV3_WEEK5'
    if evidence.exists() or (reports/'final_data.json').exists():p.error('Publication exists; preserve it or choose a new version')
    evidence.mkdir(parents=True);reports.mkdir(parents=True,exist_ok=True);package.mkdir(parents=True,exist_ok=True)
    paths=[]
    replacements=[(str(ROOT.parent/'repo-git/configs/.env'),'${CONFIG_FILE}'),
                  (str(ROOT.parent/'repo-git/data/raw'),'${BASELINE_RAW}'),
                  (str(ROOT),'${REPO}'),(str(ROOT.parent/'repo-git/.venv/bin/python'),'${PYTHON}'),
                  (str(Path.home()),'${HOME}')]
    def copy(source,destination,*,binary=False):
        destination.parent.mkdir(parents=True,exist_ok=True)
        if destination.exists():raise ValueError('Will not overwrite '+str(destination))
        if binary:shutil.copy2(source,destination)
        else:
            text=source.read_text(encoding='utf-8')
            for original,token in sorted(replacements,key=lambda x:-len(x[0])):text=text.replace(original,token)
            destination.write_text(text,encoding='utf-8')
        paths.append(dict(source=str(source.relative_to(a.run)),published=str(destination.relative_to(ROOT)),
                          original_sha256=digest(source),published_sha256=digest(destination),
                          path_normalized=not binary))
    for name in ('replay_manifest.json','01_baseline.log','02_g5.log','03_mapping.log','04_final.log'):
        copy(a.run/name,evidence/name)
    base=a.run/'baseline'
    for name in ('baseline_manifest.json','00_sources.log','g2_source_checks.log','g2_model_checks.log',
                 'g2_replay_checks.log','g3_full_checks.log','g2_coverage_checks.log','tv3_week4_checks.log',
                 '01_pipeline.log','02_baseline_audit.log','audit/audit.json','audit/fact_join_cardinality.csv'):
        copy(base/name,evidence/'baseline'/name)
    for name in ('07_file_counts.csv','07_reconciliation.csv','07_load_log.csv','09_quality_checks.csv',
                 '09_source_quality.csv','TV3_week3_rerun_results.csv','rerun_before.json','rerun_after.json','run_manifest.json'):
        copy(base/'reports'/name,evidence/'baseline/reports'/name)
    for path in sorted((a.run/'g5').glob('*.json')):copy(path,evidence/'g5'/path.name)
    for path in sorted((a.run/'g5').glob('*.log')):copy(path,evidence/'g5'/path.name)
    for path in sorted((a.run/'g5/opm_receipts').glob('*.json')):copy(path,evidence/'g5/opm_receipts'/path.name)
    for path in sorted((a.run/'g5/reports').glob('*.csv')):copy(path,evidence/'g5/reports'/path.name)
    for name in ('technical_manifest.json','p1_regression.json','benchmark_prepare.json','physical_catalog.json'):
        copy(final/name,evidence/name)
    for path in sorted(final.glob('*.log')):copy(path,evidence/'final_logs'/path.name)
    for path in sorted((final/'g5_verification').glob('*')):
        if path.is_file():copy(path,evidence/'g5_verification'/path.name)
    copy(final/'handoff/handoff_check.json',evidence/'handoff_check.json')
    for name in ('workforce_g5_aggregate.dump','workforce_g5_aggregate.dump.sha256','workforce_g5_schema.sql','workforce_g5_schema.sql.sha256'):
        copy(final/'handoff'/name,package/name,binary=name.endswith('.dump'))
    for path in sorted((final/'benchmark').glob('*')):
        if path.is_file():copy(path,reports/'benchmark'/('TV3_'+a.label)/path.name)
    for path in sorted((a.run/'mapping').glob('*')):
        if path.is_file():copy(path,reports/path.name)
    for path in sorted((final/'sql_reference').rglob('*')):
        if path.is_file():copy(path,reports/path.relative_to(final/'sql_reference'))
    copy(final/'v18/sql_dax_final.csv',reports/'sql_dax_final.csv')
    copy(final/'v18/v18_comparison.json',reports/'v18_comparison.json')
    catalog=json.loads((final/'physical_catalog.json').read_text())['relations']
    constraints=[x for t in catalog for x in t['constraints']]
    data=dict(status='TV3_TECHNICAL_REVIEW',baseline_files=12,baseline_rows=9181290,
        source_files=15,source_rows=11436134,months=['202503','202504','202505','202506','202507'],
        family_rows={'employment':11282441,'accessions':38542,'separations':115151},
        july_rows=2254844,july_headcount=2224444,july_accessions=7760,july_separations=22640,
        quality_pass=190,join_pass=55,reconciliation_pass=105,rerun_tables=18,p1_repeat_delta_rows=0,
        fixture_checks=10,mapping_rows=228,dw_mapping_columns=50,sql_reference_rows=refs['reference_rows'],
        sql_reference_status_counts=refs['status_counts'],v18_values_matched=34,v18_label_only_cases=2,
        reused_dax_operator=comparison['actual_operator'],runtime_dax_rerun=False,
        timing_events=153693,timing_mismatches=725,timing_july_2023_effective=132,
        tables=sum(t['kind']=='r' for t in catalog),views=sum(t['kind']=='v' for t in catalog),
        primary_keys=sum(c[1]=='p' for c in constraints),foreign_keys=sum(c[1]=='f' for c in constraints),
        physical_columns=sum(len(t['columns']) for t in catalog if t['kind']=='r'),
        dw_mart_columns=sum(len(t['columns']) for t in catalog if t['schema'] in ('dw','mart')),
        aggregate_tables=8,aggregate_counts=g5['table_counts'],schema_counts=handoff['schema_counts'],
        dump_sha256=handoff['dump_sha256'],schema_sha256=handoff['schema_sha256'],
        machine=benchmark['hardware'],postgres=benchmark['pg_settings']['server_version'],benchmark=benchmark['summary'],
        benchmark_source_files=15,benchmark_source_rows=11436134,
        code_base_commit=replay['code_commit'],replay_started=replay['started_at'],replay_finished=replay['finished_at'],
        report_date=datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).strftime('%d/%m/%Y'),
        evidence_directory=str(evidence.relative_to(ROOT)),benchmark_directory='reports/week5/benchmark/TV3_'+a.label,
        reference_deck='evidence/TV3_week5/assets/TV3_week4_source.pptx',
        external_gates=dict(final_demo_machine='PENDING_GROUP_SELECTION',postgresql_powerbi_refresh='PENDING_TV4_DEMO',
            recipient_replay='PENDING_RECIPIENT',independent_tv5='PENDING_TV5',common_slide_integration='PENDING_TV1_LINK',freeze='PENDING_TV1'))
    def normalized(value):
        if isinstance(value,str):
            for original,token in sorted(replacements,key=lambda x:-len(x[0])):value=value.replace(original,token)
            return value
        if isinstance(value,dict):return {key:normalized(item) for key,item in value.items()}
        if isinstance(value,list):return [normalized(item) for item in value]
        return value
    save(reports/'final_data.json',normalized(data))
    save(evidence/'publication_receipt.json',dict(status='PASS',source_replay_sha256=digest(a.run/'replay_manifest.json'),
        transformations='Absolute local machine paths normalized; text line endings normalized to LF; no data or measurement values changed',files=paths))
    print('PASS selected evidence published locally:',len(paths),'files; raw/config excluded')


if __name__=='__main__':main()
