"""Compare SQL with values visibly supplied by TV4 in historical MVP screenshots.

These are manual transcriptions of inspected source images, not a new DAX run.
They never fill the pending table for the new D1-D3 report or certify TV5 QA.
"""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'etl'))
from g2_pipeline import rows, write_csv
from sql_dax_checks import case_id, reconcile

SOURCE = 'a9f1b78791196ef1f5ad56cc05ce8c43fbced3ec'
REPORT_VERSION = 'Historical workforce_mvp_g3 screenshots at ' + SOURCE
URL = 'https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/' + SOURCE + '/evidence/TV4_week3/'
DATA_VERSION = 'G3:3b467c0049ac56ba973ebea4952486d4052631cb71baf99d421c456c9b66dbd7'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, default=ROOT / 'reports/week4/sql_dax_reference.csv')
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    refs = {r['case_id']: r for r in rows(args.reference)}
    actuals = []
    images = {}

    def add(kpi, scope, value, image, unit='count', decimals=0):
        key = case_id(kpi, scope)
        if key not in refs or refs[key]['data_version'] != DATA_VERSION:
            raise ValueError('Missing or different SQL data version: ' + key)
        images.setdefault(image, hashlib.sha256(subprocess.check_output([
            'git', 'show', SOURCE + ':evidence/TV4_week3/' + image], cwd=ROOT)).hexdigest())
        actuals.append(dict(case_id=key, dax_value='' if value is None else str(value),
                            dax_is_blank=str(value is None).lower(), value_unit=unit, display_decimals=str(decimals),
                            operator='TV4 supplied screenshot; TV3 transcribed',
                            report_version=REPORT_VERSION,
                            data_version=DATA_VERSION, evidence=URL + image))

    # DAX query screenshot includes the exact filter expressions and all four rows.
    for month, headcount, change, accessions, separations in [
        (202503,171750,None,72,1867), (202504,170447,-1303,270,1269),
        (202505,170024,-423,255,1390), (202506,169002,-1022,350,1179),
    ]:
        for kpi, value in [('K01',headcount),('K02',change),('K06',accessions),('K07',separations)]:
            add(kpi,dict(month=month,agency_code='AF'),value,'06_g3_dax_AF_202504.png')
    # Report screenshot makes both the month slicer and formatted MoM visible.
    for kpi, value in [('K01',2271969),('K02',-17223),('K06',7153),('K07',24088),('K08',-16935)]:
        add(kpi,dict(month=202504,agency='ALL'),value,'21b_g3_report_k10_202504.png')
    add('K03',dict(month=202504,agency='ALL'),'-0.75','21b_g3_report_k10_202504.png','percent',2)
    for kpi, value in [('K01',2289192),('K02',None),('K03',None),('K06',4862),('K07',22061),('K08',-17199)]:
        add(kpi,dict(month=202503,agency='ALL'),value,'15_g3_report_total_202503.png',
            'ratio' if kpi=='K03' else 'count', 2 if kpi=='K03' else 0)
    add('K06',dict(month=202504,family='accessions',category_code='AC'),3899,'21b_g3_report_k10_202504.png')
    add('K07',dict(month=202504,family='separations',category_code='SC'),8806,'21b_g3_report_k10_202504.png')
    selected = [refs[r['case_id']] for r in actuals]
    compared = reconcile(selected, actuals, REPORT_VERSION)
    if len(compared) != 30 or any(r['status'] != 'PASS' for r in compared):
        raise ValueError('Historical screenshot values differ from SQL')
    # The K10 cards do not expose family/lookup_field filters, so they are
    # intentionally excluded rather than inferred as per-field actuals.
    checksum_image = '01_g3_checksum_restore.png'
    images[checksum_image] = hashlib.sha256(subprocess.check_output([
        'git','show',SOURCE+':evidence/TV4_week3/'+checksum_image],cwd=ROOT)).hexdigest()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    write_csv(args.output_dir/'observed_actuals.csv',actuals)
    write_csv(args.output_dir/'comparison.csv',compared)
    meta = dict(status='30_MATCH_HISTORICAL_TV4_SCREENSHOTS',source_commit=SOURCE,source_images_sha256=images,
                data_version=DATA_VERSION,observation_method='Manual transcription after visual inspection of full screenshots',
                scope='Prior workforce_mvp_g3 only, not the new D1-D3 report at PR71',
                independent_qa='PENDING_TV5',new_report_acceptance='PENDING_TV4_TV5',
                excluded='K10 screenshot lacks family/lookup_field filter provenance; no per-field value inferred')
    (args.output_dir/'manifest.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('PASS 30 historical TV4 observations match SQL; new report/independent QA remain pending')


if __name__=='__main__':
    main()
