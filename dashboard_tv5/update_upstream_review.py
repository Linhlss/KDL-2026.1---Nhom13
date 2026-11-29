"""Add evidence-backed week-1 TV2/TV3 QA to the existing private dashboard."""
from pathlib import Path
import hashlib
import json
from update_review import tracker_cells

ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/'dashboard_tv5/dist'


def main():
    data=json.loads((DIST/'data.json').read_text())
    review=json.loads((ROOT/'evidence/TV5_week1/upstream_review_20261129/results.json').read_text())
    cells=tracker_cells(ROOT/data['source'])
    assert review['passed']==8 and review['failed']==1 and len(review['tasks'])==9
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
        old[id]=dict(id=id,title=title,path=path,meaning='8/9 đầu việc đạt QA. L2-02 thiếu bản lưu Duty Stations; TV2 bổ sung. Kết quả QA riêng với nghiệm thu DONE của TV1.',text=file.read_text(),sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    data['sources']=list(old.values())
    text=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
    (DIST/'data.json').write_text(text)
    (DIST/'data.js').write_text('window.PROGRESS_DATA = '+text.rstrip()+';\n')
    print(json.dumps(dict(reviewed=review['total'],passed=review['passed'],failed=review['failed'],sources=len(data['sources'])),ensure_ascii=False))


if __name__=='__main__':main()
