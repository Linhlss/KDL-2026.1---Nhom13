"""Refresh the existing progress snapshot with the independent technical review.

Does not change workbook acceptance or infer unexecuted week-2/3 work as done.
"""
from pathlib import Path
import hashlib
import json
import csv
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT/'dashboard_tv5/dist'
REVIEW_PATH = 'evidence/TV5_week1/review_20261129/review.json'
REPORT_PATH = 'reports/TV5_week1_technical_review.md'
ACCEPTANCE_PATH = 'evidence/TV5_week1/TV1_acceptance_20261129.json'
ACCEPTANCE_REPORT = 'evidence/TV5_week1/TV1_acceptance_20261129.md'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def tracker_cells(path):
    ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    with zipfile.ZipFile(path) as package:
        strings=[''.join(t.text or '' for t in item.findall('.//s:t',ns)) for item in ET.fromstring(package.read('xl/sharedStrings.xml')).findall('s:si',ns)] if 'xl/sharedStrings.xml' in package.namelist() else []
        result={}
        for cell in ET.fromstring(package.read('xl/worksheets/sheet2.xml')).findall('.//s:sheetData/s:row/s:c',ns):
            value=cell.find('s:v',ns)
            text=value.text if value is not None else ''.join(t.text or '' for t in cell.findall('.//s:is/s:t',ns))
            if cell.get('t')=='s' and text:
                parsed=strings[int(text)]
            elif cell.get('t') in ('str','inlineStr','d','e'):
                parsed=text or None
            elif text:
                number=float(text)
                parsed=int(number) if number.is_integer() else number
            else:
                parsed=None
            formula=cell.find('s:f',ns)
            result[cell.get('r')]=dict(value=parsed,formula=formula.text if formula is not None else None,formulaAttributes=dict(formula.attrib) if formula is not None else None)
        return result

def main():
    data = json.loads((DIST/'data.json').read_text())
    review = json.loads((ROOT/REVIEW_PATH).read_text())
    if review['result'] != 'PASS' or len(review['checks']) != 12 or any(r['result']!='PASS' for r in review['checks']):
        raise ValueError('Do not show verified work without passing review evidence')
    cells=tracker_cells(ROOT/data['source'])
    data['sourceSha256']=sha(ROOT/data['source'])
    acceptance=json.loads((ROOT/ACCEPTANCE_PATH).read_text()) if (ROOT/ACCEPTANCE_PATH).is_file() else None
    if acceptance and (acceptance['confirmed_by']!='TV1' or set(acceptance['tasks'])!={'L5-01','L5-02'}):
        raise ValueError('Unexpected acceptance scope')
    data['formalAcceptance']=dict(result='PASS',confirmedBy='TV1',date=acceptance['recorded_date'],source=ACCEPTANCE_REPORT) if acceptance else None
    data['technicalReview'] = dict(path=REVIEW_PATH,report=REPORT_PATH,result=review['result'],reviewer=review['reviewer'],reviewedAt=review['reviewed_at'],formalAcceptance='PASS_BY_TV1' if acceptance else review['formal_acceptance'])
    for task in data['tasks']:
        row=task['row']
        task['rawCells']={f'{col}{row}':cells[f'{col}{row}'] for col in 'ABCDEFGHIJKLMNOPQRSTUVW' if f'{col}{row}' in cells}
        for key,col in [('status','M'),('selfProgress','N'),('productLink','O'),('evidenceLink','P'),('reviewResult','Q'),('confirmer','R'),('accepted','S'),('note','V')]:
            task[key]=cells.get(f'{col}{row}',{}).get('value')
        task['acceptanceChecks']=[task['status']=='DONE',task['reviewResult']=='PASS',bool(task['confirmer']),bool(task['productLink']),bool(task['evidenceLink'])]
        task['acceptedComputed']=int(all(task['acceptanceChecks']))
        if task['acceptedComputed']!=task['accepted']:
            raise ValueError('Tracker formula cache disagrees with acceptance inputs: '+task['id'])
        task['effectiveStatus']='DEFERRED' if task['id']=='L5-03' else task['status']
        task['technicalVerified'] = review['task_results'].get(task['id']) == 'PASS_TECHNICAL_REVIEW'
        task['technicalReviewSource'] = 'technical-review' if task['technicalVerified'] else None
        if task['id'] in ('L5-04','L5-05') and task['status']=='DOING':
            task['readiness']='Đã kiểm một phần · chưa nghiệm thu'
            task['finding']='Đã kiểm prototype/ERD tuần 1: 32 kiểm PostgreSQL và đối chiếu khóa mẫu. Chưa nghiệm thu pipeline G2 đầy đủ hoặc audit từng quan hệ.'
            task['nextAction']='Tiếp tục #37 kiểm đủ tháng 04 qua Staging/ODS/Fact/Mart; #38 audit từng quan hệ. Không dùng kết quả mẫu làm PASS toàn pipeline.'
        if task['technicalVerified']:
            if acceptance and task['id'] in acceptance['tasks']:
                if not task['acceptedComputed'] or task['confirmer']!='TV1':
                    raise ValueError('Acceptance proof and workbook disagree: '+task['id'])
                task['readiness']='Đã nghiệm thu · TV1'
                task['finding']=('TV1 xác nhận DONE/PASS ngày 29/11/2026. '+('Đủ kế hoạch Q01–Q15, ma trận C01–C11 và sổ phát hiện.' if task['id']=='L5-01' else 'Audit nguồn tái lập đủ 12 file, 9.181.290 dòng, 6.848 phép đo khớp. Miền mã lịch sử vẫn PARTIAL.'))
                task['nextAction']='TV5 chuyển sang L5-04/L5-05: replay trên QA riêng và kiểm quan hệ nguồn.' if task['id']=='L5-01' else 'Bàn giao giới hạn miền mã cho TV2; tiếp tục kiểm DB/ETL theo nhiệm vụ tuần 2.'
            else:
                task['readiness']='Đã kiểm chứng kỹ thuật'
    for week in data['weeks']:
        tasks = [t for t in data['tasks'] if t['week']==week['week']]
        week['verified'] = sum(t['technicalVerified'] for t in tasks)
        week['active'] = sum(t['effectiveStatus']!='DEFERRED' for t in tasks)
        week['verifiedPercent'] = 100*week['verified']/week['active'] if week['active'] else 0
        week['verifiedOriginalPercent'] = 100*week['verified']/len(tasks)
        week['done']=sum(t['acceptedComputed'] for t in tasks)
        week['acceptedPercent']=100*week['done']/len(tasks)
    data['method']['technical'] = 'Đã kiểm chứng kỹ thuật: có review tách biệt và bằng chứng tái lập. Tỷ lệ tuần tính trên số task hiện làm, loại task hoãn; luôn hiển thị số task hoãn và tỷ lệ trên kế hoạch gốc. Nghiệm thu tracker vẫn tách riêng.'
    data['method']['limitation'] = 'L5-01/L5-02 đã nghiệm thu. L5-04/L5-05 có kiểm prototype/ERD và đang làm tiếp; chưa nghiệm thu full G2/G3, business FK, SQL-DAX, benchmark hoặc public.'
    data['filesAuditScope'] = 'Đối chiếu hồ sơ cục bộ và tái chạy audit nguồn trong workspace tách biệt; không coi hồ sơ chưa commit là đã bàn giao trên GitHub.'
    sources=[s for s in data['sources'] if s['id'] not in ('technical-review','formal-acceptance')]
    sources.insert(0,dict(id='technical-review',title='Review kỹ thuật tuần 1 · PASS',path=REPORT_PATH,meaning='Codex tái kiểm 12 điều kiện và 6.848 phép đo; L5-01/L5-02 đạt phạm vi tuần 1.'))
    if acceptance:
        sources.insert(0,dict(id='formal-acceptance',title='TV1 nghiệm thu L5-01/L5-02 · PASS',path=ACCEPTANCE_REPORT,meaning='TV1 trực tiếp xác nhận hai việc tuần 1 đã đạt ngày 29/11/2026. Tracker ghi DONE/PASS; công bố vẫn hoãn.'))
    for source in sources:
        path=ROOT/source['path']
        source.update(text=path.read_text(encoding='utf-8'),sha256=sha(path))
        if acceptance and source['id'] in ('board','week1','qa-check'):
            source['meaning']='L5-01/L5-02 đã được TV1 nghiệm thu DONE/PASS ngày 29/11/2026. L5-03 hoãn; các việc tuần 2–3 giữ trạng thái riêng.'
    data['sources']=sources
    with (ROOT/'reports/week3/07_reconciliation.csv').open() as stream:
        reconciliations=list(csv.DictReader(stream))
    with (ROOT/'reports/week3/TV3_week3_rerun_results.csv').open() as stream:
        reruns=list(csv.DictReader(stream))
    data['upstreamStats']=dict(sqlPass=sum(r['status']=='PASS' for r in reconciliations),daxPending=sum(r['status']=='PENDING' and r['check']=='powerbi_dax' for r in reconciliations),rerunPass=sum(r['status']=='PASS' for r in reruns))
    text=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
    (DIST/'data.json').write_text(text)
    (DIST/'data.js').write_text('window.PROGRESS_DATA = '+text.rstrip()+';\n')
    print(json.dumps(dict(weeks=data['weeks'],review=review['result']),ensure_ascii=False))

if __name__=='__main__':
    main()
