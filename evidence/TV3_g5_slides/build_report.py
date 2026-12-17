"""Update the existing C06–C07 chapter while preserving its native formatting."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from docx import Document
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ROOT=Path(__file__).resolve().parents[2]
SKILL=Path(__import__('os').environ['DOCUMENTS_SKILL_DIR'])
sys.path.insert(0,str(SKILL/'scripts'))
from docx_ooxml_patch import replace_plain_text
doc=Document(ROOT/'handoff/TV3_WEEK5/TV3_C06_C07_week5.docx')
data=json.loads((ROOT/'reports/TV3_G5_20261216/technical_evidence.json').read_text())
assert data['status']=='PASS'
for paragraph in doc.paragraphs:
    text=paragraph.text
    if 'Mã gốc được chốt tại G5' in text:
        replace_plain_text(paragraph._p,text,'Lượt dựng sạch TV3 ngày 13/12 dùng nền G5 c569c4c và giữ checksum mã ETL/DDL trong manifest. Bản báo cáo này cập nhật theo main 00c4c6e, dàn ý 110 slide ngày 14/12 và đối chiếu dump G5 N17 ngày 16/12. Mapping TV2 a511774 có 228 dòng, đủ 50/50 cột DW; generator mapping không được chạy trong lượt nhận bản.')
    elif text.startswith('Máy Apple M3 Pro'):
        replace_plain_text(paragraph._p,'Máy Apple M3 Pro','Benchmark TV3 đo ngày 13/12/2026 trên Apple M3 Pro')
    elif text.startswith('Người dùng xác nhận chưa chốt máy demo'):
        replace_plain_text(paragraph._p,text,'Máy demo, actual Refresh Windows, lượt kiểm độc lập TV5, ghép slide chung và freeze vẫn cần người phụ trách xác nhận. Bản này bổ sung kết quả đối chiếu G5 và phần trình bày 25 slide; các trạng thái PENDING chưa có bằng chứng tiếp nhận được giữ nguyên.')
for row in doc.tables[-1].rows:
    for cell in row.cells:
        for par in cell.paragraphs:
            if '8 slide và phần C06–C07 TV3' in par.text:
                replace_plain_text(par._p,'8 slide và phần C06–C07 TV3','25 slide 45–69 và phần C06–C07 TV3')
for sec in doc.sections:
    for par in sec.header.paragraphs:
        if 'TUẦN 5' in par.text:replace_plain_text(par._p,'TUẦN 5','G5, SLIDE 45–69')
    for par in sec.footer.paragraphs:
        for run in par.runs:
            if '13/12/2026' in run.text:run.text=run.text.replace('13/12/2026','16/12/2026')
for rel in doc.part.rels.values():
    if rel.reltype==RT.HYPERLINK and '/blob/tv3/week5-delivery/' in rel.target_ref:
        rel._target=rel.target_ref.replace('/blob/tv3/week5-delivery/','/blob/'+data['code_commit']+'/')
def para(t):return doc.add_paragraph(t)
def heading(t):return doc.add_heading(t,1)
def table(headers,rows,widths):
    # Reuse the original report's table properties and header treatment.
    ref=doc.tables[-1]
    t=doc.add_table(rows=1,cols=len(headers));t.autofit=False
    t._tbl.tblPr.getparent().replace(t._tbl.tblPr,deepcopy(ref._tbl.tblPr))
    for c,w in zip(t.columns,widths):c.width=Inches(w)
    for c,v in zip(t.rows[0].cells,headers):c.text=v
    for values in rows:
        for c,v in zip(t.add_row().cells,values):c.text=str(v)
    for i,row in enumerate(t.rows):
        tr=row._tr.get_or_add_trPr();tr.append(OxmlElement('w:cantSplit'))
        if i==0:tr.append(OxmlElement('w:tblHeader'))
        for c,w in zip(row.cells,widths):
            c.width=Inches(w)
            if not i:
                sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'E7E6E6');c._tc.get_or_add_tcPr().append(sh)
            for p in c.paragraphs:
                p.paragraph_format.space_after=Pt(3);p.paragraph_format.line_spacing=1
                for r in p.runs:r.bold=i==0
    return t
def link(label,path):
    p=doc.add_paragraph();url='https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/g5-slides-45-69/'+path
    rid=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
    h=OxmlElement('w:hyperlink');h.set(qn('r:id'),rid);r=OxmlElement('w:r');pr=OxmlElement('w:rPr')
    color=OxmlElement('w:color');color.set(qn('w:val'),'1F4E79');pr.append(color)
    u=OxmlElement('w:u');u.set(qn('w:val'),'single');pr.append(u);r.append(pr)
    text=OxmlElement('w:t');text.text=label;r.append(text);h.append(r);p._p.append(h)

doc.add_page_break();heading('7.5. Đối chiếu G5 N17 ngày 16/12/2026')
para('TV3 đọc lại kho tv3_w5_release_20261213 và restore dump G5 hiện hành vào một DB tạm riêng. Tám bảng aggregate khớp mọi cột nghiệp vụ theo khóa tự nhiên; surrogate agency/category được bỏ khi so giữa hai gói. Khóa và FK trong từng gói vẫn được giữ nhất quán. Kết quả này xác nhận dữ liệu cấp cho model, chưa xác nhận DAX hoặc Refresh của cửa sổ Power BI trên máy demo.')
table(['Phạm vi','Bản dùng','Kết quả'],[
 ['Kho TV3 đầy đủ','Lượt dựng sạch 13/12','15 file, 11.436.134 dòng'],
 ['Dump G5 N17','SHA 0ec477644e93…','Restore và so 8 bảng PASS'],
 ['Dump TV3 tuần 5','SHA 839bfe85a314…','Cùng dữ liệu nghiệp vụ 8 bảng'],
 ['Model PostgreSQL N17','127.0.0.1:55413; workforce_g5_extensions','Cần TV4 Refresh thật'],
 ['Lượt kiểm 16/12','TV3, local Mac/PostgreSQL 18.7','Không thay nghiệm thu TV5']],[1.9,2.5,2.1])
para('Dump G5 hiện hành là dạng chọn bảng và không chứa CREATE SCHEMA. Lệnh tiếp nhận phải tạo dw và mart trước pg_restore. TV3 đã thực hiện đúng bước này trong DB tạm. Hướng dẫn mới yêu cầu chạy từng lệnh, dừng nếu DB đã tồn tại và chọn đúng port/server của máy nhận.')
para('Mẫu truy vết thật: Employment tháng 04, AF, file_id 4 và ordinal 26. count nguồn là chuỗi “1”, count_value ở ODS là số nguyên 1, snapshot_month_key ở Fact là 202504. Mẫu Separations file_id 15, ordinal 837 có report 202507 và effective 202307; dòng được giữ với cờ TIME_DIFFERS_FROM_REPORT.')
link('Bằng chứng truy vết, số dòng và restore G5 ngày 16/12','reports/TV3_G5_20261216/technical_evidence.json')
link('Runbook demo đúng bản G5 N17','docs/TV3_g5_demo_runbook.md')

doc.add_page_break();heading('7.6. Phần trình bày 45–69 và nghiệm thu')
para('Theo dàn ý ngày 14/12, TV3 phụ trách 25 slide trong bộ 110 slide của nhóm. Bản PowerPoint giữ mẫu A xanh navy, Arial và khung 16:9. Bảy slide chính đánh dấu ★ là 45, 48, 50, 55, 59, 63, 66; thời lượng mục tiêu cộng 480 giây. Các slide còn lại phục vụ đọc thêm và trả lời câu hỏi. Thời lượng này là kịch bản, chưa phải kết quả người trình bày đã tập.')
table(['Slide','Nội dung','Bằng chứng'],[
 ['45–49','Kiến trúc, triển khai, Staging/ODS, manifest','Sơ đồ và mẫu lineage thật'],
 ['50–58','Grain, vật lý, Fact/Mart, index, truy vết','DDL, catalog, query, benchmark'],
 ['59–64','J00–J06, trước–sau, ngoại lệ, rerun','Count, quality và fingerprint'],
 ['65–69','P1, rollback, restore/Refresh và T07','Receipt thật, fixture, runbook']],[.8,3.4,2.3])
para('Hai trang 68–69 còn ghi chú chờ máy demo và actual Refresh từ TV4. Bộ benchmark và 34 giá trị DAX v18 giữ ngày, người chạy và phạm vi gốc. TV5 cần cung cấp QA/benchmark riêng và người nhận cần tự dựng lại, ghi actual theo mẫu tiếp nhận.')
table(['Cổng nghiệm thu','Người xác nhận','Trạng thái'],[
 ['Máy demo và cấu hình','TV1/nhóm','PENDING'],['Refresh/DAX trực tiếp','TV4','PENDING'],
 ['QA, benchmark và replay độc lập','TV5/người nhận','PENDING'],['Ghép slide và tập hai lượt','TV3/TV1','PENDING'],
 ['Bản cuối và freeze','TV1','PENDING']],[2.9,1.6,2.0])
link('Bộ 25 slide, kịch bản 8 phút và checklist nhận','handoff/TV3_G5_SLIDES/README.md')
doc.core_properties.title='TV3 G5 — C06, C07 và P1, slide 45–69'
out=ROOT/'handoff/TV3_G5_SLIDES/TV3_C06_C07_G5_20261216.docx';doc.save(out)
print('PASS updated C06–C07 with current G5 equivalence and 25-slide handoff')
