"""Create editable C06–C07 technical chapters from verified week-5 facts."""
import json
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.enum.table import WD_TABLE_ALIGNMENT

ROOT=Path(__file__).resolve().parents[2]
D=json.loads((ROOT/'reports/week5/final_data.json').read_text())
assert D['status']=='TV3_TECHNICAL_REVIEW' and D['source_rows']==11436134
doc=Document();sec=doc.sections[0]
doc.core_properties.title='TV3 tuần 5 — C06 Thiết kế kho và C07 Kiểm chứng'
doc.core_properties.author='TV3 - Nhóm 13'
doc.core_properties.subject='G5 03–07/2025; TV3 kỹ thuật REVIEW, nghiệm thu nhóm còn chờ'
sec.page_width,sec.page_height=Inches(8.5),Inches(11)
sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Inches(1)
sec.header_distance=sec.footer_distance=Inches(.45)
for name,size in [('Normal',12),('Title',18),('Heading 1',15),('Heading 2',12),('Header',10),('Footer',10),('Normal Table',12)]:
    s=doc.styles[name];s.font.name='Times New Roman';s.font.size=Pt(size);s.font.color.rgb=RGBColor(0,0,0)
    fonts=s.element.get_or_add_rPr().get_or_add_rFonts()
    for a in ('ascii','hAnsi','eastAsia','cs'):fonts.set(qn('w:'+a),'Times New Roman')
    for a in ('asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme'):fonts.attrib.pop(qn('w:'+a),None)
for name in ['Normal','Body Text']:
    pf=doc.styles[name].paragraph_format;pf.line_spacing=1.05;pf.space_after=Pt(6)
for name in ['Heading 1','Heading 2']:
    pf=doc.styles[name].paragraph_format;pf.space_before=Pt(9);pf.space_after=Pt(5);pf.keep_with_next=True
sec.header.paragraphs[0].text='NHÓM 13  /  PHẦN BÁO CÁO TV3  /  TUẦN 5'
foot=sec.footer.paragraphs[0];foot.add_run('Cập nhật '+D['report_date']+'  •  TV3 kỹ thuật: REVIEW   |   Trang ')
f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),'PAGE');foot._p.append(f)
BASE='https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week5-delivery/'
def p(text):return doc.add_paragraph(text)
def h(text,level=1):return doc.add_heading(text,level)
def ref(label,file):
    par=doc.add_paragraph();rid=par.part.relate_to(BASE+file,RT.HYPERLINK,is_external=True)
    el=OxmlElement('w:hyperlink');el.set(qn('r:id'),rid);run=OxmlElement('w:r');pr=OxmlElement('w:rPr')
    c=OxmlElement('w:color');c.set(qn('w:val'),'1F4E79');pr.append(c)
    u=OxmlElement('w:u');u.set(qn('w:val'),'single');pr.append(u)
    run.append(pr);t=OxmlElement('w:t');t.text=label;run.append(t);el.append(run);par._p.append(el)
def table(headers,rows,widths):
    t=doc.add_table(rows=1,cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
    for col,w in zip(t.columns,widths):col.width=Inches(w)
    for c,v in zip(t.rows[0].cells,headers):c.text=v
    for vals in rows:
        for c,v in zip(t.add_row().cells,vals):c.text=str(v)
    t.style='Table Grid'
    for i,row in enumerate(t.rows):
        pr=row._tr.get_or_add_trPr();pr.append(OxmlElement('w:cantSplit'))
        if not i:pr.append(OxmlElement('w:tblHeader'))
        for c,w in zip(row.cells,widths):
            c.width=Inches(w)
            if not i:
                sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'E7E6E6');c._tc.get_or_add_tcPr().append(sh)
            for par in c.paragraphs:
                par.paragraph_format.line_spacing=1;par.paragraph_format.space_after=Pt(3)
                for r in par.runs:r.bold=not i
    return t
def page():doc.add_page_break()

h('C06. THIẾT KẾ VÀ VẬN HÀNH KHO DỮ LIỆU',0)
p('Tác giả phần kỹ thuật: TV3. Bản này cung cấp nội dung có thể ghép vào báo cáo chung C06–C07; các kết luận dưới đây gắn với lượt TV3 tự chạy, chưa thay thế nghiệm thu độc lập của TV5 hoặc bản demo do TV1 chốt.')
h('6.1. Phạm vi và phiên bản',1)
p('Kho dựng từ dữ liệu công khai OPM/EHRI, giữ nguyên baseline 12 file của bốn kỳ 03–06/2025 và bổ sung ba file kỳ 07/2025 qua P1. Tổng cộng 15 file, 11.436.134 dòng nguồn: Employment 11.282.441; Accessions 38.542; Separations 115.151. Tổng qua nhiều kỳ không phải số người duy nhất.')
p('Mã gốc được chốt tại G5 c569c4cbb9354f39b80d58043ff0ee97334bb583. Mapping TV2 dùng đúng bản a51177452aac0db9ecc735723b681446aacaa49e: 228 dòng mapping, 50/50 cột DW có đích vật lý và SQL kiểm hợp lệ. Ba tệp mapping, quy tắc và sơ đồ nguồn được so byte; generator mapping không được chạy trong lượt này.')
table(['Phạm vi','Dòng nguồn','Tệp'],[['Baseline 03–06/2025','9.181.290','12'],['Bổ sung July qua P1','2.254.844','3'],['G5 03–07/2025','11.436.134','15']],[3.7,1.8,1.0])
h('6.2. Kiến trúc và lineage',1)
p('Bảy schema tách metadata nguồn, Staging, reference, ODS, DW, Mart và audit. Staging giữ raw text; ODS chuẩn hóa kiểu cùng cờ chất lượng; DW chứa ba Fact và ba Dimension; năm Mart phục vụ Power BI. Bản catalog thực đo có 23 bảng, một view, 22 khóa chính và 35 khóa ngoại; DW/Mart có 92 cột.')
p('Lineage (file_id, source_row_ordinal) đi xuyên Staging → ODS → Fact. Không suy diễn mã nhân viên từ ordinal, không nối các Fact theo cá nhân và không xem ERD nhóm dựng lại là lược đồ hệ thống nghiệp vụ gốc của OPM.')
ref('Sơ đồ kiến trúc có thể sửa (.drawio)','diagrams/TV3_week5_architecture_components.drawio')
ref('Biên bản đối chiếu mapping TV2','reports/week5/mapping_receipt.json')

page();h('6.3. Grain, thời gian và Dimension')
table(['Đối tượng','Grain / khóa nghiệp vụ','Thời gian'],[['Employment Fact','Một dòng Employment nguồn','Report + snapshot'],['Accessions / Separations','Một dòng sự kiện nguồn','Report + effective'],['Agency Dimension','month + agency_code','Theo tháng'],['Category Dimension','month + family + code','Theo tháng']],[1.7,3.0,1.8])
p('Agency và Category dùng surrogate key; Month dùng YYYYMM. Nhãn cập nhật Type 1 trong cùng khóa tháng, chưa triển khai SCD2. Dòng không map giữ key 0 để không mất khỏi tổng. Lookup dẫn xuất giữ provenance và trạng thái PARTIAL; tỷ lệ khớp trong DW không đồng nghĩa coverage chính thức đã đủ.')
p('K01 tổng hợp Employment theo snapshot month; K06/K07 theo report month. K08 là số sự kiện vào trừ ra, không bằng chênh lệch headcount giữa hai snapshot. Trên toàn bộ năm kỳ, 725/153.693 sự kiện khác report/effective month (khoảng 0,47%). July có 132 sự kiện effective 07/2023; dữ liệu được giữ nguyên và nguyên nhân chưa xác định.')
h('6.4. Năm Mart xuất bản')
table(['Mart','Grain'],[['workforce_monthly','month + agency'],['personnel_flows_monthly','month + agency'],['personnel_flows_category_monthly','month + agency + family + category'],['dq_coverage_monthly','month + family + lookup_field'],['personnel_action_timing_monthly','report month + effective month + family']],[3.25,3.25])
p('Mỗi Fact được aggregate riêng trước khi ghép, tránh nhân bản dòng khi nối sự kiện với snapshot. Mart coverage phân biệt mẫu số hợp lệ, Unknown, NULL, empty và redacted; K10 chỉ công bố khi reference đủ điều kiện. July chưa có coverage chính thức đủ điều kiện nên trả NULL/BLANK, không thay bằng 0.')
ref('Sơ đồ vật lý đủ 35 FK và 92 cột DW/Mart','diagrams/TV3_week5_dw_physical.drawio')
ref('SQL định nghĩa Mart','sql/04_create_marts.sql')

page();h('6.5. Chuỗi ETL và cập nhật P1')
table(['Job','Thao tác và điểm kiểm'],[['J00','Kiểm tên, tháng, version, SHA-256, schema, count nguồn'],['J01–J02','COPY theo lô; giữ raw, lineage; chuẩn hóa kiểu ở ODS'],['J03–J04','Dựng Dimension theo tháng và ba Fact, kiểm khóa'],['J05–J06','Dựng năm Mart, đối soát tổng/KPI, ghi audit'],['P1','Discover catalog OPM → preflight → apply kỳ đủ ba họ']],[1.0,5.5])
p('P1 là lệnh CLI được người vận hành gọi. Nguồn thiếu một họ hoặc version/checksum cần review không được công bố. Ba họ của kỳ mới nằm trong cùng giao dịch: lỗi khi xử lý file thứ hai phải rollback cả kỳ. Lượt July thật nạp 2.254.844 dòng; lần lặp trả NO_NEW_MONTH và nạp thêm 0.')
p('Trước khi bổ sung July, kiểm fingerprint có thứ tự trên 18 phạm vi của baseline; sau bổ sung vẫn giữ nguyên dữ liệu đã chốt. May rerun và P1 lặp so count + digest của định danh nguồn, lineage Staging/ODS và toàn bộ cột nghiệp vụ Dim/Fact/Mart. SHA file raw được kiểm riêng. Các DB fixture được tách khỏi DB chứa dữ liệu demo.')
h('6.6. Sao lưu và phục hồi')
p('Gói aggregate chỉ gồm ba Dimension và năm Mart. TV3 tạo dump, restore sang DB mới rồi so chính xác từng dòng, khóa, KPI của năm kỳ. Schema-only chứa toàn bộ 23 bảng, một view, một function và bốn sequence, không có dữ liệu. Schema restore cũng được so cấu trúc. Muốn kho đầy đủ phải chạy lại từ Parquet hoặc dùng full backup riêng.')
p('Dump được tạo bằng PostgreSQL 18.7; môi trường nhận phải có công cụ đọc dump tương thích, ưu tiên cùng major 18 đã kiểm. Runbook từ chối ghi đè DB có sẵn, có hướng dẫn cấu hình local, kiểm SHA, dựng sạch và phục hồi sang DB mới. Raw và mật khẩu không nằm trong gói Git.')
ref('Luồng ETL có thể chỉnh sửa','diagrams/TV3_week5_etl_data_flow.drawio')
ref('Runbook dựng sạch, restore và phục hồi','docs/TV3_week5_runbook.md')

page();h('C07. KIỂM CHỨNG VÀ HIỆU NĂNG',0)
h('7.1. Kết quả TV3 tự chạy')
table(['Nhóm kiểm','Kết quả','Bằng chứng'],[['Chất lượng G5','190/190 PASS','Quality CSV'],['Kiểm nối bổ sung','55/55 PASS','Join cardinality'],['J06 kỹ thuật','105 PASS','15 DAX còn PENDING'],['May / P1 lặp','18/18 không đổi mỗi lượt','Count + digest'],['Ca P1 trong DB fixture','10/10 PASS','Log và JSON riêng']],[2.4,1.8,2.3])
p('Mười ca P1 kiểm thiếu họ, version cần review, count khác một, tháng sai định dạng, snapshot sai kỳ, schema drift, checksum của file đã đăng ký bị đổi, lỗi ở họ thứ hai rollback toàn bộ kỳ, kỳ hợp lệ xuất bản timing và chạy lặp giữ tám bảng aggregate. SQL 10–13 và sáu bộ regression của repo đều thoát mã 0.')
h('7.2. SQL–DAX và giới hạn bằng chứng')
p('Bộ tham chiếu mới có 332 ca: 329 PENDING_TV4 và ba SQL_ONLY. Mỗi ca có case_id, filter, đơn vị và data_version gắn SHA dump mới; giữ đúng 0/BLANK, K04 bỏ lọc agency ở mẫu số và các ca thiếu tháng trước. Query DAX được phát sinh để TV4/TV5 thao tác trên Desktop; Mac hiện tại chưa chạy DAX hoặc đo refresh PostgreSQL–Power BI trực tiếp.')
p('Đối chiếu riêng hồ sơ v18 tại G5 c569c4c cho thấy tám bảng aggregate dựng mới khớp mọi cột nghiệp vụ theo khóa tự nhiên và 34 giá trị ghi sẵn khớp SQL (gồm hai ca nhãn tháng). Source SHA của manifest dump và hồ sơ DAX v18 cùng d1598d02…; JSON gốc không ghi người thao tác. Vì vậy trạng thái là SQL_MATCHES_RECORDED_V18, không gán thành QA độc lập TV5 hoặc kết quả DAX mới.')
ref('332 ca SQL và trạng thái actual hiện tại','reports/week5/sql_dax_manifest.json')
ref('34 giá trị đối chiếu hồ sơ v18, có nguồn và giới hạn','reports/week5/v18_comparison.json')
ref('Biên bản lượt dựng sạch hoàn chỉnh','evidence/TV3_week5/run_20261213/replay_manifest.json')

page();h('7.3. Benchmark SQL trên máy TV3')
p('Máy Apple M3 Pro, 11 logical CPU, 18 GiB RAM, macOS 27.0; PostgreSQL '+D['postgres']+'. Đo trên DB clone riêng chứa đủ 15 file. Mỗi biến thể có một warm-up và ba lượt EXPLAIN ANALYZE BUFFERS; bảng ghi median execution time, không bao gồm refresh Power BI hay network round-trip.')
rows=[]
for label,a,b in [('K01 agency: Fact / Mart','B1/FACT','B1/MART'),('Index Separations','B2-SEP/BEFORE','B2-SEP/AFTER'),('Index Employment','B2-EMP/BEFORE','B2-EMP/AFTER')]:
    x=D['benchmark'][a]['median_ms'];y=D['benchmark'][b]['median_ms']
    rows.append([label,f'{x:.3f}',f'{y:.3f}',f'{x/y:.2f}'])
table(['Phép đo','Trước (ms)','Sau (ms)','Trước/sau'],rows,[2.8,1.2,1.2,1.3])
p('Các cặp query giữ nguyên kết quả bằng EXCEPT hai chiều; toàn bộ index thử nghiệm được gỡ sau đo. Tỷ số lớn hơn 1 chỉ thể hiện nhanh hơn trong lượt đo này; kết quả phụ thuộc cache, máy và plan. Chưa có kết quả TV5 tự đo hoặc số refresh trên máy demo. Raw plan, warm-up, từng lượt đo và pg_settings được lưu cùng manifest.')
ref('Log, plan và manifest benchmark đầy đủ',D['benchmark_directory']+'/benchmark_manifest.json')
h('7.4. Bàn giao và điều kiện nghiệm thu')
table(['Hạng mục','Trạng thái / người xác nhận'],[['Mã, mapping, SQL, kiểm và restore TV3','Đã kiểm kỹ thuật; sẵn sàng REVIEW'],['8 slide và phần C06–C07 TV3','Bàn giao riêng, chờ ghép bài chung'],['PostgreSQL → Power BI refresh/live DAX','Chờ TV4 trên máy demo'],['Replay của người nhận và QA/benchmark độc lập','Chờ người nhận / TV5'],['Máy demo, link slide chung, freeze','Chờ nhóm chọn và TV1 xác nhận']],[3.25,3.25])
p('Người dùng xác nhận chưa chốt máy demo và chưa có link slide chung hoặc kết quả TV5. TV3 cung cấp lệnh chạy lại, kết quả kỳ vọng và mẫu biên bản để nhóm hoàn tất các bước này; không tự đánh dấu DONE cho #57/#58 hoặc freeze thay thành viên phụ trách.')
ref('Danh mục bàn giao tuần 5','handoff/TV3_WEEK5/README.md')
out=ROOT/'handoff/TV3_WEEK5/TV3_C06_C07_week5.docx';out.parent.mkdir(parents=True,exist_ok=True);doc.save(out)
print(json.dumps(dict(output=str(out),tables=len(doc.tables),paragraphs=len(doc.paragraphs),hyperlinks=sum(r.reltype==RT.HYPERLINK for r in doc.part.rels.values()))))
