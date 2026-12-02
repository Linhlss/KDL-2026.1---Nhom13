"""Reproduce week-1 measurements without overwriting TV5's submitted evidence."""
from collections import Counter
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
INPUTS = [
    'docs/03_source_inventory.csv', 'data/manifest/sha256.txt',
    'docs/03_data_dictionary.csv', 'evidence/TV1_week2/baseline_crosscheck.csv',
    'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/file_summary.csv',
    'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_profile.csv',
    'evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_quality_aggregated.csv',
    'tests/tv5_source_audit.py',
]

def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))

def main():
    started = datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).isoformat()
    findings = []
    def check(name, ok, actual):
        findings.append(dict(check=name, result='PASS' if ok else 'FAIL', actual=actual))

    pointer = json.loads((ROOT/'evidence/TV5_week1/LATEST_RUN.json').read_text())
    submitted = ROOT/pointer['path']
    protected = [ROOT/p for p in INPUTS]
    protected += list((ROOT/'Group13_HR_Management_Dataset').rglob('*.parquet'))
    protected += list(submitted.iterdir())
    before = {str(p.relative_to(ROOT)): sha(p) for p in protected if p.is_file()}
    cases = rows(ROOT/'tests/test_cases_q01_q15.csv')
    check('Test plan covers Q01-Q15 exactly once', len(cases)==15 and {r['test_id'] for r in cases}=={f'Q{i:02}' for i in range(1,16)}, len(cases))
    required = ['owner','reviewer','script_or_steps','input_version','expected','actual','status','evidence_link','tested_at']
    check('Each planned case identifies input, steps, expected, actual, owner, evidence and state', all(all(r.get(k,'').strip() for k in required) for r in cases), required)
    check('Only executed full-scope source cases marked PASS', {r['test_id'] for r in cases if r['status']=='PASS'}=={'Q01','Q02'}, {r['test_id']:r['status'] for r in cases})
    matrix = rows(ROOT/'reports/qa_acceptance_matrix.csv')
    check('Acceptance matrix covers C01-C11 without prematurely passing course criteria', len(matrix)==11 and {r['criterion_Cxx'] for r in matrix}=={f'C{i:02}' for i in range(1,12)} and all(r['current_status']!='PASS' for r in matrix), len(matrix))
    issues = rows(ROOT/'reports/qa_issue_log.csv')
    check('Issue log has owner, expected/actual, reproduction, deadline and retest', bool(issues) and all(all(r.get(k,'').strip() for k in ['owner','expected','actual','steps_to_reproduce','deadline','retest','evidence_link']) for r in issues), [r['issue_id'] for r in issues])

    # The copied audit has its own ROOT and writes only inside a disposable
    # workspace. Neither LATEST_RUN nor submitted reports are overwritten.
    with tempfile.TemporaryDirectory(prefix='tv5-review-', dir=ROOT/'.qa') as temporary:
        shadow = Path(temporary)
        for name in INPUTS:
            target=shadow/name
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(ROOT/name,target)
        command = [str(ROOT/'.qa/tv5_week1_venv/bin/python'), str(shadow/'tests/tv5_source_audit.py'), '--raw', str(ROOT/'Group13_HR_Management_Dataset'), '--run-id', 'reviewer_replay']
        result = subprocess.run(command,cwd=shadow,text=True,capture_output=True)
        (OUT/'replay_stdout.txt').write_text(result.stdout + ('\n'+result.stderr if result.stderr else ''))
        check('Audit re-executes successfully in an isolated workspace', result.returncode==0, result.returncode)
        replay = shadow/'evidence/TV5_week1/reviewer_replay'
        if not (replay/'summary.json').is_file():
            raise RuntimeError('Source audit produced no summary; inspect replay_stdout.txt')
        if (OUT/'replay').exists():
            raise RuntimeError('Review replay already exists; choose a new review folder')
        shutil.copytree(replay, OUT/'replay')
        current = json.loads((replay/'summary.json').read_text())
        original = json.loads((submitted/'summary.json').read_text())
        keys=['files','rows','bytes','family_rows','differing_month_rows','profile_rows','dictionary_rows','check_count','pass_count','fail_count','measurement_status']
        check('Fresh measurements reproduce submitted full-scope totals', all(current[k]==original[k] for k in keys), {k:current[k] for k in keys})
        def measurements(path):
            return [(r['test_id'],r['scope'],r['expected'],r['actual'],r['status'],r['tolerance']) for r in rows(path/'checks.csv')]
        check('Every one of 6848 measurements reproduces, including all 804 file-field profiles', measurements(replay)==measurements(submitted) and current['check_count']==6848 and current['fail_count']==0, current['check_count'])
        inventory=rows(replay/'inventory_crosscheck.csv')
        april={r['family']:int(r['scanned_rows']) for r in inventory if r['report_month']=='202504'}
        march=next(int(r['scanned_rows']) for r in inventory if r['family']=='employment' and r['report_month']=='202503')
        check('April worked example and both different kinds of change agree', april=={'employment':2271969,'accessions':7153,'separations':24088} and april['employment']-march==-17223 and april['accessions']-april['separations']==-16935, dict(april=april,headcount_change=april['employment']-march,event_difference=april['accessions']-april['separations']))

    semantics=rows(ROOT/'reports/qa_dictionary_semantics_review.csv')
    check('64 dictionary entries distinguish raw definitions from three derived report_month fields', len(semantics)==64 and Counter(r['definition_result'] for r in semantics)=={'PASS_DEFINITION_ONLY':61,'PASS_DERIVED_CONTRACT':3}, dict(Counter(r['definition_result'] for r in semantics)))
    check('Historical domain limits remain explicit', all(r['historical_domain_result']=='PARTIAL_NOT_VERIFIED' for r in semantics if r['raw_field'].endswith('_code')) and all(r['historical_domain_result']=='UNSUPPORTED_STANDALONE_GRADE' for r in semantics if r['raw_field']=='grade'), 'Historical code validity and standalone grade FK are not accepted')
    after={p:sha(ROOT/p) for p in before}
    check('Inputs, twelve raw files and all submitted run evidence remain unchanged', before==after, len(before))
    (OUT/'protected_hashes.json').write_text(json.dumps(dict(before=before,after=after),ensure_ascii=False,indent=2)+'\n')
    report=dict(reviewed_at=datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).isoformat(),started_at=started,reviewer='Codex — kiểm tra kỹ thuật theo yêu cầu TV1; không phải chữ ký cá nhân của TV1/TV5',scope='L5-01 planning deliverable and L5-02 week-1 source/definition audit only',result='PASS' if all(r['result']=='PASS' for r in findings) else 'FAIL',task_results={'L5-01':'PASS_TECHNICAL_REVIEW','L5-02':'PASS_TECHNICAL_REVIEW','L5-03':'DEFERRED_NOT_TESTED'},formal_acceptance='PENDING_TV1',checks=findings,limitations=['No QA database/ETL replay or SQL-DAX execution in this review.','Historical reference-code domains remain PARTIAL; no business FK approval.','Public link testing is deferred, not PASS.','Submitted artifacts were present locally but uncommitted at review start; no GitHub completion claimed.'])
    (OUT/'review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(dict(result=report['result'],checks=len(findings),failed=[r['check'] for r in findings if r['result']=='FAIL'],task_results=report['task_results']),ensure_ascii=False))
    return int(report['result']!='PASS')

if __name__=='__main__':
    raise SystemExit(main())
