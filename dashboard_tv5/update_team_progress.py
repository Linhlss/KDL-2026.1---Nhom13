"""Refresh accepted team task counts from the tracker, without accepting any task."""
from pathlib import Path
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import json
from update_review import tracker_cells

ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/'dashboard_tv5/dist'

def main():
    data=json.loads((DIST/'data.json').read_text())
    cells=tracker_cells(ROOT/data['source'])
    tasks=[{col:cells.get(f'{col}{row}',{}).get('value') for col in 'ABCDEFGHIJKLMNOPQRSTUVW'} for row in range(6,98)]
    def accepted(task):
        actual=int(task['M']=='DONE' and task['Q']=='PASS' and all(task[c] for c in 'OPR'))
        if actual != task['S']:
            raise ValueError(f"Recalculate tracker first: {task['A']}")
        return actual
    members=[]
    for owner in ('TV1','TV2','TV3','TV4','TV5'):
        own=[t for t in tasks if t['B']==owner]
        count=sum(accepted(t) for t in own)
        members.append(dict(member=owner,total=len(own),accepted=count,percent=100*count/len(own),statuses=dict(Counter(t['M'] for t in own))))
    def week(number):
        own=[t for t in tasks if t['C']==f'Tuần {number}']
        return dict(accepted=sum(accepted(t) for t in own),total=len(own))
    current=data.get('teamProgress',{})
    current.update(date=datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).date().isoformat(),accepted=sum(accepted(t) for t in tasks),total=len(tasks),members=members,week1=week(1),week2=week(2),source=data['source'],sourceSha256=hashlib.sha256((ROOT/data['source']).read_bytes()).hexdigest())
    data['teamProgress']=current
    data['sourceSha256']=current['sourceSha256']
    for source in data['sources']:
        file=ROOT/source['path']
        source.update(text=file.read_text(),sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    text=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
    (DIST/'data.json').write_text(text)
    (DIST/'data.js').write_text('window.PROGRESS_DATA = '+text.rstrip()+';\n')
    percent=100*current['accepted']/current['total']
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="460" viewBox="0 0 1040 460" role="img" aria-labelledby="title desc"><title id="title">Task đã nghiệm thu Nhóm 13</title><desc id="desc">Tiến độ tính trực tiếp từ tracker; mẫu số giữ nguyên theo kế hoạch.</desc><rect width="1040" height="460" rx="18" fill="#f3f7fb"/><g font-family="Arial, sans-serif">',f'<text x="36" y="47" font-size="25" font-weight="700" fill="#173451">TASK ĐÃ NGHIỆM THU · {current["date"]}</text>',f'<text x="36" y="82" font-size="19" fill="#36536b">Toàn nhóm {current["accepted"]}/{current["total"]} ({percent:.1f}%) · Tuần 1: {current["week1"]["accepted"]}/{current["week1"]["total"]} · Tuần 2: {current["week2"]["accepted"]}/{current["week2"]["total"]}</text>']
    for i,m in enumerate(members):
        y=122+54*i
        svg.append(f'<text x="36" y="{y+21}" font-size="19" font-weight="700" fill="#173451">{m["member"]}</text><rect x="112" y="{y}" width="650" height="28" rx="7" fill="#dce7f0"/><rect x="112" y="{y}" width="{650*m["accepted"]/m["total"]:.2f}" height="28" rx="7" fill="#078277"/><text x="792" y="{y+21}" font-size="19" fill="#173451">{m["accepted"]}/{m["total"]} · {m["percent"]:.1f}%</text>')
    svg.append('<text x="36" y="422" font-size="16" fill="#526b7d">Tính theo task DONE/PASS có đủ bằng chứng; chưa phải tỷ lệ công sức. Public tiếp tục hoãn.</text></g></svg>')
    (ROOT/'diagrams/00_progress_20261130.svg').write_text(''.join(svg))
    print(json.dumps(dict(accepted=current['accepted'],total=current['total'],week2=current['week2']),ensure_ascii=False))

if __name__=='__main__':
    main()
