"""Add evidence-backed week-1 TV2/TV3 QA to the existing private dashboard."""
from pathlib import Path
import hashlib
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from update_review import tracker_cells

ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/'dashboard_tv5/dist'


def main():
    data=json.loads((DIST/'data.json').read_text())
    review=json.loads((ROOT/'evidence/TV5_week1/upstream_review_20261129/results.json').read_text())
    cells=tracker_cells(ROOT/data['source'])
    assert review['passed']==8 and review['failed']==1 and len(review['tasks'])==9
    followup=ROOT/'evidence/PR_review_606162/acceptance.json'
    if followup.is_file():
        acceptance=json.loads(followup.read_text())
        artifact=json.loads((followup.parent/'artifact_results.json').read_text())
        assert acceptance['task_acceptance']=={'L2-02':'DONE/PASS'} and artifact['status']=='PASS'
        assert artifact['duty_stations']['unique_codes']==47803
        task=next(t for t in review['tasks'] if t['id']=='L2-02')
        task['historicalResult']=task['result']
        task['historicalFinding']=task['finding']
        task.update(result='PASS',formalStatus='DONE · TV1 chốt qua Codex',
                    finding='PR #62 đã bổ sung Duty Stations: 47.803 mã text duy nhất, SHA/provenance khớp. Codex kiểm độc lập theo yêu cầu TV1; thiếu sót lưu trữ đã khắc phục.',
                    nextAction='Không cần làm lại L2-02; tiếp tục kiểm miền mã lịch sử 2025 còn PARTIAL.')
        task['evidence'].append('reports/PR_60_61_62_review_20261129.md')
        check=next(c for c in task['checks'] if c['result']=='FAIL')
        check.update(actual=True,result='PASS',evidence='evidence/PR_review_606162/artifact_results.json',reviewer='Codex theo yêu cầu TV1; kiểm bổ sung PR #62')
        review.update(historicalPassed=8,historicalFailed=1,passed=9,failed=0,passedPercent=100,
                      historicalReviewedAt=review['reviewedAt'],reviewedAt=datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).isoformat(),
                      reviewer='TV5/Codex: kiểm ban đầu; TV1/Codex: kiểm bổ sung L2-02',
                      report='reports/PR_60_61_62_review_20261129.md',
                      taskAcceptance='Chín task tuần 1 upstream đã chốt DONE; L2-02 chốt bổ sung sau PR #62. Không nghiệm thu full pipeline.',
                      referenceIssue='Bản lưu Duty Stations đã kiểm đạt; hiệu lực mã lịch sử 2025 vẫn PARTIAL.')
    for task in review['tasks']:
        row=task['row']
        assert cells[f'A{row}']['value']==task['id']
        assert cells[f'Q{row}']['value']==task['result']
        assert cells[f'R{row}']['value'], 'Reviewer/confirmation is required'
        if cells[f'M{row}']['value']=='DONE': assert task['result']=='PASS'
        task['rawCells']={f'{c}{row}':cells[f'{c}{row}'] for c in 'ABCDEFGHIJKLMNOPQRSTUVW' if f'{c}{row}' in cells}
        for key,col in [('status','M'),('selfProgress','N'),('reviewerExpected','J')]:task[key]=cells.get(f'{col}{row}',{}).get('value')
        task['checksCount']=len(task.pop('checks'))
    data['upstreamReview']=review
    data['sourceSha256']=hashlib.sha256((ROOT/data['source']).read_bytes()).hexdigest()
    selected=[('final-decisions','Kết luận toàn bộ TV5 và issue đã chốt','reports/TV5_status_review_20261129.md'),
              ('issue-sync','10 issue đã đóng và 5 issue giữ mở','evidence/TV5_week1/final_review_20261129/github_issue_sync.json'),
              ('upstream-review','Kết quả TV5 kiểm tuần 1 của TV2 và TV3','reports/TV5_upstream_week1_review.md'),
              ('upstream-source-checks','Chi tiết kiểm nguồn và tài liệu','evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv'),
              ('upstream-db-checks','Chi tiết 32 kiểm tra PostgreSQL','evidence/TV5_week1/upstream_review_20261129/database_replay_checks.csv')]
    old={r['id']:r for r in data['sources']}
    for id,title,path in selected:
        file=ROOT/path
        old[id]=dict(id=id,title=title,path=path,meaning='Hồ sơ ban đầu 8/9 đạt. L2-02 được kiểm bổ sung và chốt sau PR #62; xem kết luận mới nhất.',text=file.read_text(),sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    if followup.is_file():
        file=ROOT/'reports/PR_60_61_62_review_20261129.md'
        old['pr-review-followup']=dict(id='pr-review-followup',title='Review PR #60/#61/#62 và chốt L2-02',path=str(file.relative_to(ROOT)),meaning='Kết luận hiện tại; giữ nguyên bằng chứng QA trước đó.',text=file.read_text(),sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    data['sources']=list(old.values())
    text=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
    (DIST/'data.json').write_text(text)
    (DIST/'data.js').write_text('window.PROGRESS_DATA = '+text.rstrip()+';\n')
    print(json.dumps(dict(reviewed=review['total'],passed=review['passed'],failed=review['failed'],sources=len(data['sources'])),ensure_ascii=False))


if __name__=='__main__':main()
