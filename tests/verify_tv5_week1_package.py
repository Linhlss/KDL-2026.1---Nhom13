"""Verify actual coverage, provenance and handoff links for the TV5 week-1 package.

This checks consistency of saved evidence. It does not turn planned tests into
executed ones, re-run the source scan, or issue human acceptance.
"""
from collections import Counter
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[1]
EV=ROOT/'evidence/TV5_week1'

def read_csv(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def sha(p):
    with Path(p).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    messages=[]
    def require(condition,message):
        messages.append(('PASS' if condition else 'FAIL',message))
    required=['tests/test_plan.md','tests/test_cases_q01_q15.csv','reports/11_criteria_readiness.md',
              'reports/qa_acceptance_matrix.csv','reports/qa_issue_log.csv','reports/qa_tv2_profiling_review.md',
              'reports/03_inventory_crosscheck.csv','reports/qa_dictionary_data_review.csv','reports/qa_dictionary_semantics_review.csv',
              'reports/qa_powerbi_publish.md','tests/publication_precheck.md','reports/TV5_week1_summary.md',
              'tests/tv5_source_audit.py','evidence/TV5_week1/README.md','evidence/TV5_week1/requirements-qa.txt',
              'evidence/TV5_week1/reference/provenance.json','evidence/TV5_week1/reference/FWD_Data_Dictionary_20261129.xlsx',
              'evidence/TV5_week1/tracker_update_preservation.json']
    for p in required: require((ROOT/p).is_file() and (ROOT/p).stat().st_size>0,f'Non-empty required file: {p}')
    if any(s=='FAIL' for s,_ in messages):
        for s,m in messages: print(s,m)
        return 1
    pointer=json.loads((EV/'LATEST_RUN.json').read_text());run=ROOT/pointer['path']
    require(sha(run/'summary.json')==pointer['summary_sha256'],'LATEST_RUN points to unchanged summary')
    summary=json.loads((run/'summary.json').read_text())
    checks=read_csv(run/'checks.csv')
    require(len(checks)==summary['check_count'],'Check count reconciles to actual CSV rows')
    require(len({r['check_id'] for r in checks})==len(checks),'Unique check IDs')
    require(sum(r['status']=='PASS' for r in checks)==summary['pass_count'],'PASS count reconciles to CSV')
    require(sum(r['status']=='FAIL' for r in checks)==summary['fail_count']==0,'Executed measurements have zero failures')
    require(summary['files']==12 and summary['rows']==9181290 and summary['bytes']==301504795,'Full scope: 12 files, 9,181,290 rows and 301,504,795 bytes')
    require(summary['family_rows']=={'employment':9057997,'accessions':30782,'separations':92511},'Family totals match baseline')
    require(summary['differing_month_rows']=={'employment':0,'accessions':269,'separations':324},'593 differing event months retained')
    for p,d in summary['input_sha256'].items(): require(sha(ROOT/p)==d,f'Audit input/code unchanged: {p}')
    profiles=read_csv(run/'column_profile.csv')
    require(len(profiles)==804 and len({(r['filename'],r['field']) for r in profiles})==804,'Coverage is all 804 file-field profiles, without duplicates')
    agg=read_csv(run/'column_quality_aggregated.csv')
    require(len(agg)==201,'201 family-field profiles available')
    file_rows=read_csv(run/'inventory_crosscheck.csv')
    require(sum(int(r['scanned_rows']) for r in file_rows)==9181290,'Summed per-file scanned rows')
    require(all(r['count_values']=='1' and int(r['count_invalid'])==0 and r['count_sum']==r['scanned_rows'] for r in file_rows),'Every file count is numeric 1 and sum=counted rows')
    immutable=read_csv(run/'raw_immutability.csv')
    require(len(immutable)==12 and all(r['sha256_before']==r['sha256_after'] and r['size_before']==r['size_after'] and r['mtime_ns_before']==r['mtime_ns_after'] for r in immutable),'12 before/after hashes and metadata prove raw immutability during scan')
    for r in file_rows:
        p=ROOT/'Group13_HR_Management_Dataset'/r['family']/r['filename']
        require(sha(p)==r['sha256'],f'Current raw still matches audited hash: {r["filename"]}')
    semantics=read_csv(ROOT/'reports/qa_dictionary_semantics_review.csv')
    require(len(semantics)==64 and len({(r['dataset'],r['raw_field']) for r in semantics})==64,'64 distinct dictionary review entries')
    require(Counter(r['definition_result'] for r in semantics)=={'PASS_DEFINITION_ONLY':61,'PASS_DERIVED_CONTRACT':3},'61 raw definitions and 3 derived report-month contracts')
    require(all(r['data_review']=='PASS' for r in semantics),'All dictionary data measurements match')
    provenance=json.loads((EV/'reference/provenance.json').read_text())
    require(sha(ROOT/provenance['local_file'])==provenance['sha256'],'Official dictionary snapshot hash is preserved')
    require(all('Sheet1!A' in r['definition_locator'] for r in semantics if r['definition_result']=='PASS_DEFINITION_ONLY'),'Exact official worksheet locators for every raw definition')
    cases=read_csv(ROOT/'tests/test_cases_q01_q15.csv')
    require({r['test_id'] for r in cases}=={f'Q{i:02}' for i in range(1,16)} and len(cases)==15,'Exactly Q01–Q15, no missing or duplicate test')
    fields=['test_id','task_id','criterion_Cxx','input_version','script_or_steps','expected','actual','status','evidence_link','reviewer','tested_at','owner']
    require(all(all(r.get(k,'').strip() for k in fields) for r in cases),'Every test has all mandatory fields, including actual/steps/owner/status/evidence')
    byid={r['test_id']:r for r in cases}
    require({r['test_id'] for r in cases if r['status']=='PASS'}=={'Q01','Q02'},'No unexecuted full-scope tests mislabeled PASS')
    require(byid['Q03']['status']==byid['Q05']['status']==byid['Q07']['status']==byid['Q09']['status']=='PARTIAL','Partial scopes are explicit for dictionary/domain, model, time and ETL')
    require(byid['Q13']['status']=='DEFERRED_BY_USER','Publication deferred by current user instruction')
    matrix=read_csv(ROOT/'reports/qa_acceptance_matrix.csv')
    require(len(matrix)==11 and {r['criterion_Cxx'] for r in matrix}=={f'C{i:02}' for i in range(1,12)},'Exactly C01–C11 with owners, criteria and evidence')
    require(all(r['current_status']!='PASS' for r in matrix),'Course criteria not falsely accepted from plan/source-only results')
    issues=read_csv(ROOT/'reports/qa_issue_log.csv')
    require(all(all(r.get(k,'').strip() for k in ['issue_id','owner','severity','expected','actual','steps_to_reproduce','deadline','evidence_link','status','retest']) for r in issues),'Issue log has complete owner/severity/expected/actual/reproduction/deadline/retest')
    require(next(r for r in issues if r['issue_id']=='QA-W1-001')['status']=='DEFERRED_BY_USER','Publication is not a week-1 FAIL or blocker')
    preservation=json.loads((EV/'tracker_update_preservation.json').read_text())
    require(not preservation['unexpected'] and preservation['cells_checked']>=2300,'Tracker has no unrelated cell/formula changes across all original sheets')
    require(preservation['sheet_order_preserved'] and preservation['feature_counts_preserved'],'Tracker sheet order and native feature counts are preserved')
    dash=json.loads((ROOT/'dashboard_tv5/dist/data.json').read_text())
    require(dash['sourceSha256']==sha(ROOT/dash['source']),'Dashboard source hash matches current tracker')
    tasks={t['id']:t for t in dash['tasks']}
    confirmation=EV/'TV1_acceptance_20261129.json'
    if confirmation.is_file():
        approval=json.loads(confirmation.read_text())
        require(approval['confirmed_by']=='TV1' and set(approval['tasks'])=={'L5-01','L5-02'},'TV1 confirmation covers exactly two week-1 tasks')
        require(all(tasks[q]['status']=='DONE' and tasks[q]['reviewResult']=='PASS' and tasks[q]['selfProgress']==100 and tasks[q]['acceptedComputed']==1 and tasks[q]['confirmer']=='TV1' for q in approval['tasks']),'Confirmed tasks are DONE/PASS with TV1 and matching computed acceptance')
        preservation=json.loads((EV/'acceptance_tracker_preservation.json').read_text())
        require(not preservation['unexpected'] and preservation['formula_texts_preserved'] and preservation['styles_preserved'] and preservation['feature_counts_preserved'],'Acceptance update preserves unrelated cells, native formulas, styles and features')
        current_sha=sha(ROOT/dash['source'])
        upstream_preservation=EV/'upstream_review_20261129/tracker_preservation.json'
        final_sync=EV/'final_review_20261129/tracker_sync.json'
        if final_sync.is_file():
            final=json.loads(final_sync.read_text())
            pr_sync=ROOT/'evidence/PR_review_606162/tracker_sync.json'
            if pr_sync.is_file():
                followup=json.loads(pr_sync.read_text())
                tv4_sync=ROOT/'evidence/TV4_week1/review_20261130/tracker_sync.json'
                if tv4_sync.is_file():
                    tv4=json.loads(tv4_sync.read_text())
                    l1_sync=ROOT/'evidence/TV1_week1/L1_01_review_20261130/tracker_sync.json'
                    if l1_sync.is_file():
                        l1=json.loads(l1_sync.read_text())
                        publication_path=ROOT/'evidence/TV1_week2/publication_20261130_tracker_sync.json'
                        expected_after=l1['after_sha256']
                        if publication_path.is_file():
                            publication=json.loads(publication_path.read_text())
                            chain=publication['authorized_tracker_chain']
                            require(publication['before_sha256']==expected_after and publication['after_sha256']==current_sha and chain[0]['before_sha256']==expected_after and chain[-1]['after_sha256']==current_sha and all(a['after_sha256']==b['before_sha256'] for a,b in zip(chain,chain[1:])),'Week-2 publication preserves the complete authorized tracker hash chain')
                            require(not publication['unexpected'] and publication['formula_texts_preserved'] and publication['native_features_preserved'] and publication['self_report_preserved'] and publication['assigned_reviewers_preserved'],'Week-2 publication preserves native features, formulas, self-reports and assigned reviewers')
                            expected_after=publication['before_sha256']
                        else:
                            require(expected_after==current_sha,'L1-01 snapshot still matches the delivered tracker')
                        require(final['after_sha256']==followup['before_sha256'] and followup['after_sha256']==tv4['before_sha256'] and tv4['after_sha256']==l1['before_sha256'] and l1['after_sha256']==expected_after,'L1-01 review continues the authorized tracker hash chain')
                        require(not l1['unexpected'] and l1['formula_texts_preserved'] and l1['native_features_preserved'] and l1['self_report_preserved'] and l1['assigned_reviewers_preserved'],'L1-01 review preserves unrelated cells, formulas/features, self-reports and assigned reviewers')
                        require(l1['administrative_followup']=={'issue':64,'status':'TODO_NEED_CONFIRMATION'} and l1['publication_status']=='DEFERRED_BY_USER_UNTIL_PROJECT_COMPLETE','Closing L1-01 does not falsely complete official schedule verification or public publication')
                    else:
                        require(final['after_sha256']==followup['before_sha256'] and followup['after_sha256']==tv4['before_sha256'] and tv4['after_sha256']==current_sha,'TV4 week-1 review continues the authorized tracker hash chain')
                    require(not tv4['unexpected'] and tv4['formula_texts_preserved'] and tv4['native_features_preserved'] and tv4['self_report_preserved'] and tv4['assigned_reviewers_preserved'],'TV4 review changes only authorized acceptance fields and preserves formulas/features/self-reports')
                    require(tv4['publication_status']=='DEFERRED_BY_USER_UNTIL_PROJECT_COMPLETE','Accepting TV4 feasibility/design does not accept public publication')
                else:
                    require(final['after_sha256']==followup['before_sha256'] and followup['after_sha256']==current_sha,'PR review tracker update continues the authorized workbook hash chain')
                require(not followup['unexpected'] and followup['formula_texts_preserved'] and followup['native_features_preserved'],'PR review tracker update preserves unrelated cells, formulas and native features')
            else:
                require(final['after_sha256']==current_sha,'Final authorized tracker sync matches the delivered workbook hash')
            require(not final['unexpected'] and final['sheet_order_preserved'] and final['native_features_preserved'] and final['formula_texts_preserved'],'Final Google Sheets sync preserves unrelated values, existing formulas and native workbook features')
        elif preservation['after_sha256']!=current_sha and upstream_preservation.is_file():
            later=json.loads(upstream_preservation.read_text())
            require(later['before_sha256']==preservation['after_sha256'] and later['after_sha256']==current_sha,'Authorized upstream-review edit continues the acceptance workbook hash chain')
            expected_rows={29,30,31,32,33,47,48,49,50}
            expected_cells={f'{col}{row}' for row in expected_rows for col in 'MOPQRUV'}
            require(not later['unexpected'] and set(later['allowed_cells'])==expected_cells and all(r['sheet']=='92_nhiem_vu' and r['cell'] in expected_cells for r in later['changes']),'Later edit is confined to review fields of the nine authorized TV2/TV3 week-1 tasks')
            require(later['sheet_order_preserved'] and later['native_validation_filter_merge_pane_cf_preserved'] and later['self_report_and_assigned_reviewers_preserved'] and not later['formula_errors'],'Later edit preserves native tracker features, self-reports, assigned reviewers and formulas')
        else:
            require(preservation['after_sha256']==current_sha,'Acceptance preservation report matches the delivered workbook')
    else:
        require(all(tasks[q]['status']=='REVIEW' and tasks[q]['selfProgress']==100 and tasks[q]['acceptedComputed']==0 and tasks[q]['confirmer'] is None for q in ('L5-01','L5-02')),'L5-01/L5-02 submitted 100%, formal acceptance remains pending')
    require(tasks['L5-03']['effectiveStatus']=='DEFERRED','Dashboard records publication as deferred, not a blocker')
    final_decision=EV/'final_review_20261129/decision.json'
    partial=set(json.loads(final_decision.read_text())['partial_tv5_tasks']) if final_decision.is_file() else set()
    require(all(tasks[f'L5-{n:02}']['selfProgress']==0 and tasks[f'L5-{n:02}']['status']==('DOING' if f'L5-{n:02}' in partial else 'TODO') and not tasks[f'L5-{n:02}']['acceptedComputed'] for n in range(4,10)),'Partial prototype/ERD reviews do not falsely accept full week-2/3 work')
    # Check all local Markdown hyperlinks in the authored handoff documents,
    # ignoring external URLs and fragment anchors; future artifacts are plain text.
    for name in [p for p in required if p.endswith('.md')]:
        path=ROOT/name
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',path.read_text()):
            if target.startswith(('https:','http:','#')): continue
            resolved=(path.parent/target.split('#')[0]).resolve()
            require(resolved.is_file(),f'Local handoff link resolves: {name} -> {target}')
    statuses=Counter(s for s,_ in messages)
    content='TV5 WEEK-1 PACKAGE VERIFICATION\n'+datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).isoformat()+'\n'+ '\n'.join(s+' '+m for s,m in messages)+f'\nTOTAL {len(messages)}; PASS {statuses["PASS"]}; FAIL {statuses["FAIL"]}\nThis validates retained evidence and handoff coverage, not formal human acceptance.\n'
    (EV/'package_verification.txt').write_text(content)
    print(content)
    return 1 if statuses['FAIL'] else 0

if __name__=='__main__': raise SystemExit(main())
