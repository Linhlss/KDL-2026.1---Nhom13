"""Build TV5 handoff documents from the retained independent audit results."""
from collections import Counter
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
EV = ROOT / 'evidence/TV5_week1'
if (EV/'TV1_acceptance_20261129.json').is_file():
    raise SystemExit('Hồ sơ tuần 1 đã được TV1 nghiệm thu. Giữ snapshot đã chốt; tái kiểm nguồn bằng run-id mới và cập nhật biểu đồ bằng dashboard_tv5/update_review.py. Không ghi đè hồ sơ đã nghiệm thu bằng bản CHUA_REVIEW.')
pointer = json.loads((EV/'LATEST_RUN.json').read_text())
RUN = ROOT / pointer['path']
run_rel = pointer['path']
summary = json.loads((RUN/'summary.json').read_text())
assert summary['measurement_status'] == 'PASS', 'Resolve actual audit failures before issuing a passing measurement report'
NOW = datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).isoformat()
DATE = NOW[:10]
FWD = EV/'reference/FWD_Data_Dictionary_20261129.xlsx'
NS = {'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

def digest(p):
    with Path(p).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def read_csv(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def write_csv(p, rows):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)

def md(p, text):
    p=ROOT/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.strip()+'\n',encoding='utf-8')

def fmt(v): return f'{int(v):,}'.replace(',','.')

with zipfile.ZipFile(FWD) as z:
    strings=[''.join(t.text or '' for t in si.findall('.//s:t',NS)) for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',NS)] if 'xl/sharedStrings.xml' in z.namelist() else []
    official={}
    for row in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('s:sheetData/s:row',NS):
        cells={}
        for cell in row:
            col=''.join(c for c in cell.get('r') if c.isalpha())
            v=cell.find('s:v',NS);val=v.text if v is not None else ''
            if cell.get('t')=='s' and val: val=strings[int(val)]
            elif cell.get('t')=='inlineStr': val=''.join(t.text or '' for t in cell.findall('.//s:t',NS))
            cells[col]=val
        if cells.get('A') and cells['A']!='Field Name':
            official[cells['A']]=dict(field=cells['A'],definition=cells.get('B',''),row=int(row.get('r')),employment=cells.get('D','')=='X',accessions=cells.get('E','')=='X',separations=cells.get('F','')=='X')

# Meanings below are authored after comparing each source definition to the
# Vietnamese dictionary. Automated checks establish presence/family applicability;
# the semantic judgement and its limits are explicitly separate from code validity.
nuances={
 'count':'Giá trị 1 để đếm/tổng hợp; không phải khóa người và không phải tiền lương.',
 'snapshot_yyyymm':'Kỳ snapshot; chỉ cộng trong cùng một kỳ khi tính headcount.',
 'personnel_action_effective_date_yyyymm':'Tháng hành động có hiệu lực, có thể khác tháng báo cáo trong tên file.',
 'report_month':'Trường dẫn xuất theo hợp đồng pipeline từ tên file/manifest; không trình bày là cột raw do OPM cấp.',
 'agency_code':'Mã cơ quan cấp cao theo FWD; không tự coi tập hai ký tự EHRI mẫu là miền đầy đủ.',
 'agency':'Tên hiển thị cơ quan cấp cao; khác nhãn không tự chứng minh mã sai.',
 'agency_subelement_code':'Mã phân khu hành chính của cơ quan; giữ nguyên mã gốc và ngoại lệ.',
 'agency_subelement':'Nhãn phân khu hành chính, không phải một khóa nhân viên.',
 'department_code':'Mã department theo nguồn; không suy ra một FK đã VERIFIED chỉ từ định nghĩa.',
 'department':'Tên department theo nguồn, tách biệt định nghĩa với xác minh quan hệ phân cấp.',
 'occupational_group_code':'Mã nhóm các series nghề tương tự; miền lịch sử và quan hệ series–group cần audit riêng.',
 'occupational_group':'Tên nhóm các series nghề tương tự.',
 'occupational_series_code':'Mã phân loại vị trí theo nhiệm vụ/điều kiện; giữ số 0 đầu, không ép thành số.',
 'occupational_series':'Tên loại công việc theo nhiệm vụ và yêu cầu vị trí.',
 'duty_station_code':'Mã địa điểm làm việc chính thức; bản danh mục hiện hành không tự chứng minh phạm vi 03–06/2025.',
 'duty_station_city':'Tên thành phố của địa điểm làm việc chính thức; định nghĩa cũng có tại FWD Sheet1.',
 'pay_plan_code':'Mã bảng/hệ thống mức lương được quy định theo nguồn có thẩm quyền.',
 'pay_plan':'Tên hệ thống mức lương; không phải mức lương của một người.',
 'grade':'Cấp bậc trong CÙNG pay plan/system; không thiết lập FK Grade toàn cục.',
 'age_bracket':'Khoảng tuổi công bố, không phải tuổi chính xác.',
 'annualized_adjusted_basic_pay':'Basic pay cộng basic-pay supplement, áp dụng pay cap và quy đổi năm; không gọi là toàn bộ tổng thu nhập. NULL/REDACTED không biến thành 0.',
 'accession_category_code':'Mã loại hành động dẫn tới tiếp nhận; đơn vị KPI là lượt bản ghi công bố.',
 'accession_category':'Tên loại hành động dẫn tới tiếp nhận.',
 'separation_category_code':'Mã loại hành động dẫn tới rời cơ quan; không suy ra người đã match với Accessions.',
 'separation_category':'Tên loại hành động dẫn tới rời cơ quan.',
}
dictionary=read_csv(ROOT/'docs/03_data_dictionary.csv')
measured={(r['dataset'],r['raw_field']):r for r in read_csv(RUN/'dictionary_data_review.csv')}
semantics=[]
for r in dictionary:
    field,family=r['raw_field'],r['dataset'];derived=field=='report_month';off=official.get(field)
    assert derived or (off and off[family] and off['definition']), (family,field)
    assert field in nuances, field
    data=measured[family,field]
    semantics.append(dict(dataset=family,raw_field=field,meaning_vi_in_tv2=r['meaning_vi'],reviewed_interpretation=nuances[field],
                          definition_result='PASS_DERIVED_CONTRACT' if derived else 'PASS_DEFINITION_ONLY',
                          official_field_found='DERIVED' if derived else 'YES',family_applicable='DERIVED' if derived else 'YES',
                          definition_locator='filename/manifest contract' if derived else f'Sheet1!A{off["row"]}:F{off["row"]}',
                          official_definition='' if derived else off['definition'],
                          historical_domain_result='UNSUPPORTED_STANDALONE_GRADE' if field=='grade' else 'NOT_APPLICABLE' if derived or not field.endswith('_code') else 'PARTIAL_NOT_VERIFIED',
                          data_review=data['data_review'],denominator=data['denominator'],missing_pct=data['missing_pct'],redacted_pct=data['redacted_pct'],
                          source_reference='docs/03_source_inventory.csv' if derived else 'https://data.opm.gov/FWD%20Data%20Dictionary.xlsx',
                          evidence='docs/03_source_inventory.csv' if derived else str(FWD.relative_to(ROOT)),
                          source_sha256=digest(ROOT/'docs/03_source_inventory.csv') if derived else digest(FWD),
                          reviewer='TV5 - assistant-executed review; TV1 acceptance pending',tested_at=NOW))
write_csv(ROOT/'reports/qa_dictionary_semantics_review.csv',semantics)
write_csv(EV/'reference/FWD_definitions_reviewed.csv',semantics)
semantic_index={(r['dataset'],r['raw_field']):r for r in semantics}
data_review=read_csv(RUN/'dictionary_data_review.csv')
for row in data_review:
    row['semantic_review']=semantic_index[row['dataset'],row['raw_field']]['definition_result']
    row['semantic_evidence']='reports/qa_dictionary_semantics_review.csv'
write_csv(ROOT/'reports/qa_dictionary_data_review.csv',data_review)
(EV/'reference/provenance.json').write_text(json.dumps(dict(url='https://data.opm.gov/FWD%20Data%20Dictionary.xlsx',local_file=str(FWD.relative_to(ROOT)),sha256=digest(FWD),size_bytes=FWD.stat().st_size,retrieved_date='2026-11-29',reviewed_at=NOW,locators='Sheet1 A:F; exact row per field in FWD_definitions_reviewed.csv',scope='Current official definitions only; not evidence of complete historical allowed values for March–June 2025.'),ensure_ascii=False,indent=2)+'\n')

plan_rows=[
 ('Q01','L5-02','C03','12 file / baseline','TV5','TV2','Tuần 1','python tests/tv5_source_audit.py --raw Group13_HR_Management_Dataset --run-id <NEW_RUN_ID>', 'Đủ 3 family × 4 kỳ 202503–202506; Employment v4, event v5; metadata/schema/SHA-256 khớp inventory, manifest, TV1; không có file thừa/trùng.', f'12/12 file, {fmt(summary["bytes"])} byte; SHA-256 và schema khớp; đã quét trực tiếp toàn file.','PASS',f'{run_rel}/inventory_crosscheck.csv'),
 ('Q02','L5-02','C03;C07','Row count / count','TV5','TV2;TV3','Tuần 1','Cùng lệnh audit Q01; đọc checks.csv có test_id Q02.', 'Employment 9057997; Accessions 30782; Separations 92511; tổng 9181290; SUM(count)=số dòng, count parse được và bằng 1.', '9057997 + 30782 + 92511 = 9181290; count chỉ bằng 1 trong cả 12 file.','PASS',f'{run_rel}/checks.csv'),
 ('Q03','L5-02','C03','Data Dictionary / nghĩa và miền mã','TV5','TV1;TV2','Tuần 1, kiểm miền lịch sử tiếp ở tuần 2','Chạy audit Q01; đối chiếu từng field/family/definition với FWD workbook; kiểm reports/qa_dictionary_semantics_review.csv; đối chiếu manifest codebook theo kỳ.', '64 mục khớp kiểu, mẫu số, tỷ lệ và ví dụ; nghĩa có locator; mã chỉ VERIFIED khi có miền đúng kỳ và audit đầy đủ.', '64/64 mục dữ liệu khớp; 61 mục raw có định nghĩa và family đúng trong FWD; 3 report_month là derived. Miền mã lịch sử vẫn PARTIAL, Grade độc lập UNSUPPORTED.','PARTIAL', 'reports/qa_dictionary_semantics_review.csv'),
 ('Q04','L5-05','C04','Source PK/FK','TV5','TV1;TV2;TV3','Tuần 2','Trên DB QA đã nạp: SELECT file_id,source_row_ordinal,count(*) FROM ods.ods_accessions_record GROUP BY 1,2 HAVING count(*)<>1; lặp cho employment/separations. Với từng ref, LEFT JOIN theo đúng key và kỳ, đếm NULL/orphan/trùng ref và số dòng trước/sau; ghi CSV VERIFIED/PARTIAL/UNSUPPORTED.', 'Không trùng source identity; ref key unique đúng scope; không mất/nhân dòng; exception có log và không tự công nhận R01 thay audit.', 'Chưa chạy DB QA trong gói tuần 1.','NOT_RUN','docs/04_relationship_audit.csv; docs/04_source_model_handoff.md'),
 ('Q05','L5-02;L5-05','C04;C09','Không tạo quan hệ nhân viên giả','TV5','TV1;TV3','Nguồn tuần 1, model tuần 2','Audit Q01 kiểm schema không có employee_id. Tiếp theo review source→target, DDL và diagram; rà JOIN Fact–Fact theo agency/month; so grain và SQL trước/sau JOIN.', 'Không phát minh employee_id; không dùng agency để match người; event aggregate riêng trước JOIN.', '12 schema nguồn không có employee_id. Chưa review toàn bộ mô hình và câu JOIN trong gói này.','PARTIAL',f'{run_rel}/checks.csv'),
 ('Q06','L5-06','C07;C10','Headcount end-to-end','TV5','TV3;TV4','Tuần 2','Tại 202504 và cùng agency_code: đọc Parquet, ODS, Fact; SELECT SUM(headcount) FROM mart.workforce_monthly WHERE month_key=202504; so DAX K01 cùng filter; ghi actual/delta và ảnh SQL/DAX.', 'K01 toàn kỳ 2271969; từng agency và Unknown cùng filter khớp, không SUM bốn snapshot thành người duy nhất.', 'Chưa chạy đối soát end-to-end TV5.','NOT_RUN','reports/07_mvp_reconciliation.csv (sẽ tạo tuần 2)'),
 ('Q07','L5-02;L5-09','C07;C10','Report month / effective month','TV5','TV2;TV3','Nguồn tuần 1, DB/BI tuần 3','Audit Q01 so time_field với tháng tên file. Sau này kiểm Fact report_month_key và effective_month_key rồi DAX từng vai trò tháng; đối chiếu SQL 202504 K06/K07 và toàn 4 kỳ.', 'Nguồn có 269 Accessions + 324 Separations lệch kỳ; giữ đủ 593 dòng và cả hai time roles; K06/K07 mặc định report month.', 'Đã đo trực tiếp 593 dòng nguồn lệch kỳ. Chưa kiểm bảo toàn qua DB/BI trong lượt này.','PARTIAL',f'{run_rel}/inventory_crosscheck.csv'),
 ('Q08','L5-08','C07','Rerun / version','TV5','TV2;TV3','Tuần 3','Theo docs/TV3_week3_runbook.md, chạy vào DB QA riêng và --report-dir .qa/TV5_G3/<run>; lưu count/digest/KPI/FK trước; rerun 3 file 202505; so sau; thử mismatch version/hash trên fixture riêng.', 'Count/digest/KPI/FK không đổi cho mọi kỳ; run log SKIPPED; mismatch bị reject và rollback; replacement nguồn thật chỉ PASS khi đã thử đúng file republish.', 'Chưa chạy lại pipeline TV5; không lấy 17 PASS tự kiểm TV3 thay kết quả của TV5.','NOT_RUN','tests/idempotence_results.md (sẽ tạo tuần 3)'),
 ('Q09','L5-02;L5-04','C03;C07','NULL / empty / REDACTED','TV5','TV2;TV3','Nguồn tuần 1, ETL tuần 2','Audit Q01 phân loại NULL riêng; trim ASCII space để đếm empty; upper(trim)=REDACTED; mẫu số đúng family/file. Sau này đối chiếu raw flags, numeric NULL và Unknown trong ODS/Fact; không ép pay redacted thành 0.', 'Mọi tỷ lệ dùng đúng số dòng; ba trạng thái rời nhau; raw và ảnh hưởng KPI giữ được; không tự điền lương.', 'Đã so toàn bộ 804 file-field và 201 family-field với TV2, đồng thời 64 mục Dictionary. Chưa kiểm ETL/Unknown trong DB.','PARTIAL',f'{run_rel}/column_profile.csv; {run_rel}/column_quality_aggregated.csv'),
 ('Q10','L5-09','C07;C09','Data Mart thật','TV5','TV3','Tuần 3','Trên DB QA: SELECT table_name FROM information_schema.tables WHERE table_schema=\'mart\'; kiểm SQL DDL và SUM(headcount/accessions/separations) theo từng kỳ/agency ở hai Mart chính; so Fact đã aggregate riêng.', 'Ít nhất workforce_monthly và personnel_flows_monthly có dữ liệu, đúng grain và tổng; không JOIN raw event facts.', 'Chưa kiểm database trong lượt tuần 1.','NOT_RUN','sql/04_create_marts.sql; sql/tests/08_g3_full_baseline.sql'),
 ('Q11','L5-05;L5-09','C06;C08;C09','Mô hình vật lý / keys / hierarchy','TV5','TV3;TV4','Tuần 2–3','So diagrams/09_dw_physical_overall.drawio với DDL; SELECT conrelid::regclass,contype,convalidated FROM pg_constraint WHERE connamespace IN (SELECT oid FROM pg_namespace WHERE nspname IN (\'ods\',\'dw\',\'mart\')); so grain, Unknown, role dates và catalog.', 'Diagram, catalog, schema, Fact grain, PK/FK và Mart nhất quán; hierarchy chỉ có khi kiểm chứng; schema PROPOSED chưa tự thành approved.', 'Chưa chạy kiểm model/database TV5 trong gói tuần 1.','NOT_RUN','docs/09_bus_matrix.md; docs/08_dimension_catalog.csv; sql/03_dw_ddl.sql'),
 ('Q12','L5-11','C02;C10','3 dashboard / 10 SQL–DAX cases','TV5','TV1;TV4','Tuần 4','Lập >=10 case: toàn kỳ từng tháng, agency thật, Unknown, occupation khi model hỗ trợ, thiếu prior month, prior=0, reset filter, drill, tooltip, đơn vị. Mỗi case ghi filter/value SQL/value DAX/delta/ảnh và story D1–D3.', '>=10 case khớp, BLANK/0 đúng nghĩa; 3 dashboard và 3 story; không đo chiều chưa có trong Mart.', 'Chưa kiểm D1–D3 và slicer TV5.','NOT_RUN','reports/10_sql_dax_reconciliation.csv (sẽ tạo tuần 4)'),
 ('Q13','L5-03;L5-12','C10','Public model / anonymous / export','TV5','TV1;TV4','Cuối dự án theo quyết định người dùng 29/11/2026','Khi sản phẩm hoàn tất: nhận URL public từ TV4; kiểm model chỉ chứa aggregate; mở cửa sổ ẩn danh/thiết bị không đăng nhập; kiểm truy cập, show data, export và tải file; lưu URL/thời gian/ảnh/expected/actual.', 'Link anonymous hoạt động hoặc phương án khác được giảng viên chấp thuận; không raw/record-level/lương. Không suy FAIL từ đuôi email hay thiếu quyền admin của tài khoản khác.', 'HOÃN THEO QUYẾT ĐỊNH NGƯỜI DÙNG. Không kiểm publish bây giờ; không phải blocker tuần 1 và không đánh dấu PASS.','DEFERRED_BY_USER','reports/qa_powerbi_publish.md; tests/publication_precheck.md'),
 ('Q14','L5-10','C11','Benchmark công bằng','TV5','TV1;TV3','Tuần 4','Dùng DB benchmark riêng: đối chiếu kết quả hai truy vấn tương đương trước; EXPLAIN (ANALYZE,BUFFERS,FORMAT JSON) cho mỗi biến thể; 1 warm-up + >=3 đo, ghi CPU/RAM/DB/cache/index/median; giữ cùng baseline/filter.', 'Kết quả tương đương; >=3 mẫu/biến thể và median; không nhận kết quả tự kiểm TV3 thành test TV5.', 'Chưa benchmark TV5 trong tuần 1.','NOT_RUN','sql/tests/09_benchmark.sql; reports/11_benchmark_results.csv (sẽ tạo tuần 4)'),
 ('Q15','L5-15;L5-16','C01;C02;C11','Hồ sơ / 5 chữ ký / backup','TV5','TV1','Cuối dự án','Kiểm manifest/hashes của báo cáo, slide, PBIX, SQL, ETL, dump và evidence C01–C11; render báo cáo đọc font/layout; xác nhận 3 phần, TNR12, phiếu 5 chữ ký thật; demo offline và lỗi mạng/DB/BI.', 'Đúng phiên bản demo và nộp; đủ chữ ký thật; bản backup mở được; không tạo chữ ký hay ghi đã duyệt thay thành viên.', 'Chưa nghiệm thu gói nộp cuối kỳ.','NOT_RUN','reports/11_release_checklist.md (sẽ tạo cuối dự án)'),
]
cases=[]
for q,task,criteria,name,owner,coord,phase,steps,expected,actual,status,evidence in plan_rows:
    cases.append(dict(test_id=q,task_id=task,criterion_Cxx=criteria,name=name,owner=owner,coordinator=coord,phase=phase,
                      input_version='Employment v4; Accessions/Separations v5; 202503–202506; SHA-256 per inventory',
                      script_or_steps=steps,expected=expected,actual=actual,status=status,evidence_link=evidence,
                      reviewer='TV5 execution; TV1 formal acceptance pending',tested_at=summary['completed_at'] if status in ('PASS','PARTIAL') else DATE if status=='DEFERRED_BY_USER' else 'NOT_RUN'))
write_csv(ROOT/'tests/test_cases_q01_q15.csv',cases)

md('tests/test_plan.md',f'''
# Kế hoạch kiểm thử TV5 — Q01 đến Q15

Ngày lập/cập nhật: **{DATE}**, múi giờ Asia/Ho_Chi_Minh. Owner: **TV5**. Reviewer nghiệm thu hồ sơ: **TV1**. TV2/TV3/TV4 nhận phát hiện theo sản phẩm mình sở hữu.

## Phạm vi và quyết định áp dụng

- Bản phân công V3, mục 10 xác định Q01–Q15. Kế hoạch thực thi mục 6 yêu cầu mỗi test có owner, thao tác, expected, actual, status, evidence, reviewer và thời gian.
- **Tuần 1:** hoàn thiện L5-01, kiểm nguồn/Dictionary L5-02. Không cần chạy trước các phép DB/BI của tuần 2–4 để hoàn thành test plan.
- **Quyết định trực tiếp của người dùng ngày 29/11/2026:** bỏ qua công bố công khai của TV4 lúc này, chỉ public sau khi làm xong toàn bộ. Vì vậy Q13/L5-03 được **DEFERRED_BY_USER đến cuối dự án**, không gắn FAIL/BLOCKED cho tuần 1. Yêu cầu kiểm an toàn và anonymous vẫn giữ ở giai đoạn công bố.
- Chạy độc lập bằng PyArrow; không import hoặc chạy mã đo của TV1/TV2/TV3. Hồ sơ các thành viên chỉ là giá trị đối chiếu. Raw, báo cáo gốc và Dictionary của TV2 không bị sửa.
- Kết quả của trợ lý thực thi theo yêu cầu TV5 được ghi đúng nguồn. Không ghi chữ ký của Minh Châu/TV1 hoặc tự chuyển nghiệm thu thành DONE/PASS.

## Baseline và cách chạy đã kiểm

12 Parquet, ba family, bốn kỳ 202503–202506; Employment **v4**, Accessions và Separations **v5**. Mọi so sánh phải giữ cùng version/hash/kỳ/filter.

```sh
python -m venv .qa/tv5_week1_venv
.qa/tv5_week1_venv/bin/python -m pip install -r evidence/TV5_week1/requirements-qa.txt
.qa/tv5_week1_venv/bin/python tests/tv5_source_audit.py \\
  --raw Group13_HR_Management_Dataset --run-id run_20261129_recheck01
python evidence/TV5_week1/build_week1_package.py
python tests/verify_tv5_week1_package.py
```

Trên Windows dùng `py -m venv .qa\\tv5_week1_venv`, thay Python bằng `.qa\\tv5_week1_venv\\Scripts\\python.exe`. `--raw` trỏ tới thư mục gồm `employment/`, `accessions/`, `separations/`. Mỗi lần chạy dùng run-id mới; script từ chối ghi đè lượt cũ. `LATEST_RUN.json` chỉ tới lượt mới nhất. Script đo chỉ đọc nguồn, ghi đầu ra của TV5.

Lượt đã chạy: **{summary['run_id']}**, {summary['started_at']} → {summary['completed_at']}. Quét **{fmt(summary['rows'])} dòng**, **{fmt(summary['check_count'])} kiểm tra PASS / 0 FAIL** trong {summary['duration_seconds']} giây. Đây là số phép so sánh đo nguồn, không phải {fmt(summary['check_count'])} kịch bản end-to-end hoặc Q01–Q15 đều PASS.

## Quy ước kết quả

| Status | Ý nghĩa |
|---|---|
| PASS | Đã thực thi đúng phạm vi của test và có actual/evidence phù hợp expected. |
| PARTIAL | Chỉ phần nguồn/định nghĩa đã kiểm; phần DB/BI hoặc miền mã lịch sử chưa đủ. |
| FAIL | Đã chạy và expected khác actual; mở phát hiện, không sửa nguồn của thành viên khác để khớp. |
| NOT_RUN | Chưa thực thi; dữ liệu mẫu và kết quả tự kiểm của owner không thay QA TV5. |
| DEFERRED_BY_USER | Hoãn theo quyết định người dùng; không phải PASS, FAIL hoặc blocker tuần 1. |

## Danh sách 15 kịch bản

File máy đọc đầy đủ trường bắt buộc: [test_cases_q01_q15.csv](test_cases_q01_q15.csv). Tóm tắt phạm vi:

| ID | Kiểm tra | Owner | Kỳ thực hiện | Kết quả hiện tại |
|---|---|---|---|---|
'''+'\n'.join(f'| {r["test_id"]} | {r["name"]} | TV5; phối hợp {r["coordinator"]} | {r["phase"]} | {r["status"]} |' for r in cases)+'''

## Thao tác, expected, actual và evidence

'''+ '\n\n'.join(f'''### {r['test_id']} — {r['name']}

- Task / tiêu chí: **{r['task_id']} / {r['criterion_Cxx']}**; owner TV5, phối hợp {r['coordinator']}.
- SQL / script / bước chạy: {r['script_or_steps']}
- Expected: {r['expected']}
- Actual: {r['actual']}
- Status: **{r['status']}**. Evidence: `{r['evidence_link']}`.
- Thời điểm kiểm: {r['tested_at']}. Nghiệm thu chính thức: **chờ TV1**.''' for r in cases)+'''

## Ghi nhận lỗi và điều kiện đóng

Sổ theo dõi cục bộ: [qa_issue_log.csv](../reports/qa_issue_log.csv). Mỗi phát hiện có owner, severity, expected/actual, bước tái hiện, hạn/điều kiện xử lý, evidence và retest. Không tạo/sửa issue GitHub hoặc gửi tin nhắn thay nhóm trong gói này.

Chỉ đóng lỗi sau khi owner trả sản phẩm và TV5 chạy lại đúng case. Trước nghiệm thu cổng, người xác nhận đối chiếu version, scope và expected/actual. Công bố public, chữ ký, phê duyệt giảng viên và kết quả tự kiểm của owner được ghi riêng, không dùng thay nhau.
''')

files=read_csv(RUN/'inventory_crosscheck.csv')
pay= [r for r in read_csv(RUN/'column_quality_aggregated.csv') if r['field']=='annualized_adjusted_basic_pay']
family_quality_table='\n'.join(f'| {r["family"]} | {fmt(r["rows"])} | {fmt(r["null_rows"])} | {fmt(r["empty_rows"])} | {fmt(r["redacted_rows"])} | {float(r["redacted_pct"]):.6f}% |' for r in pay)
md('reports/qa_tv2_profiling_review.md',f'''
# QA độc lập nguồn và Data Dictionary — TV5 tuần 1

**Kết luận trong phạm vi L5-02: PASS phép đo nguồn; miền mã lịch sử còn PARTIAL.** Đủ minh chứng để gửi TV1 review. Không có kết luận thay cho QA DB/ETL/Power BI tuần 2–3 hoặc nghiệm thu toàn bộ Q03.

## Lượt chạy thực tế

Owner: TV5. Thực thi: trợ lý theo yêu cầu TV5, không gán chữ ký cho cá nhân. Reviewer nghiệm thu: TV1, **chưa ký**.

- Run: `{summary['run_id']}`.
- Thời gian: `{summary['started_at']}` → `{summary['completed_at']}`; {summary['duration_seconds']} giây.
- Môi trường: Python {summary['python'].split()[0]}, PyArrow {summary['pyarrow']}, `{summary['platform']}`. Đây là lượt chạy **macOS**, không ghi là đã chạy trên Windows.
- Lệnh và stdout thực: [{run_rel}/command_output.txt](../{run_rel}/command_output.txt).
- Manifest môi trường, input/script SHA-256: [summary.json](../{run_rel}/summary.json).

```sh
.qa/tv5_week1_venv/bin/python tests/tv5_source_audit.py \\
  --raw Group13_HR_Management_Dataset --run-id {summary['run_id']}
```

Khi chạy lại, đổi run-id. Không lấy stdout lượt cũ làm minh chứng lượt mới.

## Phương pháp độc lập

Tự tính SHA-256 và schema hash, quét mọi batch của mọi cột trong 12 file bằng PyArrow, so số dòng quét với footer. Không dùng SQL/code đo của TV2 và không dùng metadata TV1 làm actual. Sau khi đo mới so với `docs/03_source_inventory.csv`, manifest, crosscheck TV1, file/column profile và quality tổng hợp của TV2, cùng 64 mục Dictionary.

Phân loại rời nhau: NULL; chuỗi rỗng sau trim ASCII space; REDACTED sau trim và không phân biệt hoa thường. Mẫu số tỷ lệ là số dòng của đúng file/family, không lấy tổng ba family. `count` được kiểm parse và giá trị thực, không đoán từ tên cột. Mã giữ kiểu string và được đếm riêng khi có số 0 đầu.

## Inventory và tổng kiểm

| Family | File | Số dòng quét | Version | Lệch kỳ |
|---|---:|---:|---|---:|
| Employment | 4 | 9.057.997 | v4 | 0 |
| Accessions | 4 | 30.782 | v5 | 269 |
| Separations | 4 | 92.511 | v5 | 324 |
| Tổng | 12 | 9.181.290 | baseline cố định | 593 |

Tổng **301.504.795 byte**. 9.181.290 là tổng bản ghi qua bốn kỳ, không phải người duy nhất.

| File | Dòng quét | Cột | Khác tháng file | SHA-256 so manifest/TV1 |
|---|---:|---:|---:|---|
'''+'\n'.join(f'| {r["filename"]} | {fmt(r["scanned_rows"])} | {r["column_count"]} | {r["different_month_rows"]} | Khớp |' for r in files)+f'''

Toàn bộ 12 file có `count = 1`, không có count sai/NULL/REDACTED và SUM(count) bằng số dòng quét. Mọi chuỗi tháng hợp lệ; 593 event lệch kỳ được giữ trong nguồn. Không sửa/xóa các dòng này.

**{fmt(summary['check_count'])}/{fmt(summary['check_count'])} phép đối chiếu đo nguồn PASS, 0 FAIL.** Có 804 file-field, 201 family-field và 64 mục Dictionary được đo/đối chiếu. Xem [checks.csv](../{run_rel}/checks.csv); các test source của Q05/Q07/Q09 chỉ là phạm vi nguồn, không bao trùm toàn bộ mô hình/ETL/BI.

## NULL, rỗng và REDACTED — ví dụ trường pay

| Family | Mẫu số | NULL | Rỗng | REDACTED | REDACTED / mẫu số |
|---|---:|---:|---:|---:|---:|
{family_quality_table}

Các trường khác nằm trong [column_profile.csv](../{run_rel}/column_profile.csv) và [column_quality_aggregated.csv](../{run_rel}/column_quality_aggregated.csv). Tỷ lệ TV2 làm tròn 4 chữ số được so với tolerance 0,000051 điểm phần trăm; Dictionary 6 chữ số với 0,00000051. Các số đếm nguyên được so chính xác.

## Review nghĩa trường

Đã tải và đọc workbook [FWD Data Dictionary chính thức](https://data.opm.gov/FWD%20Data%20Dictionary.xlsx). [Provenance + SHA-256](../evidence/TV5_week1/reference/provenance.json) và [64 dòng review](qa_dictionary_semantics_review.csv) có locator từng dòng Sheet1, nghĩa nguồn, diễn giải và trạng thái.

- 61 mục raw (tính cả cùng field ở các family) có định nghĩa và họ áp dụng phù hợp; 3 `report_month` là derived theo tên file/manifest.
- `count`: giá trị 1 để đếm; snapshot không cộng nhiều kỳ để suy người duy nhất.
- `personnel_action_effective_date_yyyymm`: tháng có hiệu lực, không ghi đè bằng report month.
- `annualized_adjusted_basic_pay`: basic pay cùng supplement, áp pay cap, annualized; không tự gọi là toàn bộ thu nhập, không điền 0 cho REDACTED.
- `grade`: quan hệ cấp bậc trong cùng pay plan; không chấp nhận FK Grade toàn cục.
- Agency cấp cao của FWD không được tự coi đã có miền đầy đủ từ mẫu Agency EHRI; code definitions không thay miền giá trị theo kỳ.

**Giới hạn:** FWD tải ngày 29/11/2026 xác minh định nghĩa hiện công bố, không chứng minh mọi mã có hiệu lực ở 03–06/2025. Trạng thái PARTIAL/UNSUPPORTED trong manifest codebook vẫn được giữ. Đây là phát hiện/giới hạn bàn giao TV2; không sửa nguồn TV2 để biến thành VERIFIED.

## Đầu ra và tính toàn vẹn

- [Inventory TV5](03_inventory_crosscheck.csv), [review số liệu Dictionary](qa_dictionary_data_review.csv), [review ngữ nghĩa](qa_dictionary_semantics_review.csv).
- [Raw immutability](../{run_rel}/raw_immutability.csv): SHA-256, size, mtime trước/sau quét đều giữ nguyên cho 12 file.
- Input và script hash ở summary. [Sổ phát hiện](qa_issue_log.csv) giữ giới hạn codebook và quyết định hoãn công bố.

**Trạng thái bàn giao L5-02: REVIEW, tự báo phần hồ sơ 100%, chờ TV1 nghiệm thu.** Đầy đủ lệnh/actual/evidence không đồng nghĩa được tự điền DONE, PASS hoặc người xác nhận trong tracker.
''')

md('tests/publication_precheck.md',f'''
# Precheck công bố Power BI — thực hiện cuối dự án

**Trạng thái: DEFERRED_BY_USER, {DATE}.** Người dùng quyết định bỏ qua việc công bố công khai của TV4 ở giai đoạn hiện tại; chỉ public khi hoàn tất toàn bộ. Không coi việc này là lỗi hoặc blocker tuần 1.

## Phân biệt chứng cứ

1. `docs/10_publish_feasibility.md` và `evidence/TV4_week1/` là hồ sơ cũ do TV4 tạo. Ảnh lỗi nói quản trị viên chưa cho tạo mã nhúng tại lần thử đó; không suy rằng mọi tài khoản trường đều bị chặn.
2. Lần kiểm trình duyệt trong cuộc hội thoại chỉ xác nhận tài khoản đang đăng nhập không có quyền quản trị Tenant settings. Đó không phải kết quả thử Publish to web của TV4 hoặc bằng chứng quyền publish hiện tại của mọi tài khoản.
3. Gói tuần 1 không xuất bản lại Power BI, không thay quyền tenant, không dùng website dashboard tiến độ thay yêu cầu Power BI public.

## Danh sách kiểm khi nhóm quyết định công bố

| ID | Bước | Expected | Actual hiện tại |
|---|---|---|---|
| PUB-01 | TV4 gửi version/hash PBIX và danh sách bảng/cột của public semantic model | Chỉ aggregate được phép; không raw/ODS/Fact mức bản ghi, lương hoặc dữ liệu riêng tư | DEFERRED |
| PUB-02 | Kiểm tenant/account cho phép tạo mã nhúng mới; nếu cần admin cấp đúng nhóm | Có quyền thực tế; không dựa vào đuôi email | DEFERRED |
| PUB-03 | TV4 tạo URL Publish to web cho đúng bản đã audit | URL public dùng được, đúng báo cáo | DEFERRED |
| PUB-04 | TV5 mở URL ở cửa sổ ẩn danh/thiết bị chưa đăng nhập | Báo cáo tải được, không yêu cầu login | DEFERRED |
| PUB-05 | Kiểm show data, export, download và dữ liệu model | Không lộ bảng/cột chi tiết không được phép; không coi ẩn visual là bảo vệ model | DEFERRED |
| PUB-06 | Lưu URL, thời gian, version, expected/actual, ảnh và kết luận | Có hồ sơ độc lập đủ để TV1 review | DEFERRED |

Khi chạy PUB-04, người thực hiện tự mở chế độ ẩn danh bằng UI và kiểm thực tế. Không ghi PASS chỉ vì URL mở được trong trình duyệt đã đăng nhập. Không chế tạo screenshot hoặc gán lại ngày cho ảnh cũ.

Nguồn hướng dẫn: [Microsoft Publish to web](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-publish-to-web), [Tenant export and sharing](https://learn.microsoft.com/en-us/fabric/admin/service-admin-portal-export-sharing#publish-to-web). Chỉ dùng các bước này lúc tới giai đoạn công bố, không yêu cầu mở quyền bây giờ.
''')
md('reports/qa_powerbi_publish.md',f'''
# TV5 — Ghi nhận phạm vi kiểm công bố Power BI

Ngày: **{DATE}**. Task: **L5-03**, liên quan **Q13/L5-12**. Owner: TV5 phối hợp TV4. Reviewer chính thức: TV1.

## Quyết định hiện hành

**DEFERRED_BY_USER — chuyển công bố công khai đến sau khi nhóm hoàn tất toàn bộ sản phẩm.** Đây là quyết định trực tiếp của người dùng trong cuộc hội thoại ngày 29/11/2026: “hãy bỏ qua việc publish công khai của TV4 ... làm xong hết mới cần phải public”. Quyết định này ưu tiên hơn lịch kiểm publish tuần 1 trong kế hoạch cũ.

Vì vậy, không cần giải quyết quyền tenant hoặc URL public để đóng gói hồ sơ QA nguồn tuần 1. **Không ghi FAIL/BLOCKED cho tuần 1 và không ghi PASS cho công bố.** Yêu cầu môn học về công bố cuối kỳ vẫn giữ; đây là đổi thời điểm, không phải xin miễn công bố hoặc xác nhận giảng viên chấp thuận phương án thay thế.

## Kết quả đã có và giới hạn

| Nguồn | Điều có thể xác nhận | Điều chưa thể suy ra |
|---|---|---|
| Tài liệu/ảnh TV4 cũ | TV4 ghi từng gặp thông báo quản trị viên phải bật tạo mã nhúng | Không kết luận mọi tài khoản trường đều bị chặn; không xác nhận trạng thái tenant hiện tại |
| Kiểm tài khoản trên Chrome trong hội thoại | Tài khoản đang đăng nhập chỉ thấy Support trong OneLake Govern Configurations, không có Tenant settings | Không đồng nghĩa tài khoản đó không được Publish to web; không phải test anonymous hoặc test tài khoản TV4 |
| Hồ sơ tuần 1 TV5 lần này | Đã lưu quyết định hoãn và checklist phải chạy cuối dự án | Chưa tạo URL mới, chưa kiểm anonymous/export/model public thực tế |

Không tái dùng ảnh cũ làm bằng chứng chạy mới. Không gán chữ ký cá nhân hoặc gọi dashboard tiến độ riêng tư là Power BI public.

## Kế hoạch khi sản phẩm hoàn tất

Thực hiện PUB-01…PUB-06 trong [publication_precheck.md](../tests/publication_precheck.md). TV4 chuẩn bị bản model aggregate và URL; TV5 kiểm độc lập anonymous/export; TV1 chốt nghiệm thu. Nếu lần thử sau vẫn bị chặn, khi đó mới ghi FAIL có ảnh/lệnh/thời gian thực và đề xuất admin hoặc phương án được giảng viên chấp thuận.

**Trạng thái L5-03 hiện tại:** chưa thực hiện public test, hoãn theo người dùng; không phải việc còn thiếu phải xử lý trong gói tuần 1 này.
''')

criteria_data=[
 ('C01','Quy trình nghiệp vụ','TV1','Q15','Sơ đồ/quy trình, A01–A10 → KPI → source; phân biệt thực tế với thiết kế nhóm.','docs/01_business_scope.md; docs/01_touchpoint_mapping.csv','NOT_RUN','Hồ sơ tồn tại; chưa kiểm đủ nội dung C01 trong gói QA nguồn tuần 1.'),
 ('C02','Requirement','TV1;TV4','Q12;Q15','Persona, FR/NFR, KPI Dictionary và cây yêu cầu D1–D3, mỗi KPI có field/grain/kỳ.','docs/02_requirements.md; docs/02_kpi_dictionary.csv','NOT_RUN','Chưa nghiệm thu yêu cầu và dashboard thực tế.'),
 ('C03','Nguồn/quy mô/Dictionary','TV2','Q01;Q02;Q03;Q09','12 file >100 MB, inventory/checksum, taxonomy/dataflow và Dictionary đủ provenance.','reports/qa_tv2_profiling_review.md; reports/qa_dictionary_semantics_review.csv','PARTIAL','Đã audit 12 file và nghĩa/đo 64 mục; codebook lịch sử và taxonomy/dataflow toàn bộ chưa nghiệm thu.'),
 ('C04','ERD nguồn/PK/FK','TV2;TV3','Q04;Q05','ERD/mapping có grain, key scope, orphan, exception; không quan hệ nhân viên giả; phản hồi thầy có nguồn.','docs/04_source_model_handoff.md; docs/04_relationship_audit.csv','NOT_RUN','Chỉ kiểm nguồn không có employee_id; DB và mỗi quan hệ chờ QA tuần 2.'),
 ('C05','EDA','TV2','Q03;Q09','DQ, Pareto, bảng chéo, Chi-square/Cramér V có công thức, phạm vi và giới hạn bốn kỳ.','reports/05_eda_findings.md; notebooks/01_eda.ipynb','PARTIAL','DQ nguồn đã so độc lập; thống kê EDA/association chưa được TV5 kiểm lại.'),
 ('C06','Kiến trúc DW','TV3','Q11','Architecture/deployment/dataflow khác nhau, công nghệ và máy chạy đúng thực tế.','diagrams/06_architecture_components.drawio; docs/06_environment_setup.md','NOT_RUN','Chưa đối chiếu toàn bộ sơ đồ với deployment đang chạy.'),
 ('C07','ETL','TV3','Q02;Q06;Q07;Q08;Q09;Q10','Pipeline J00–J06 full, đối soát, before–after, log lỗi, rerun/version không mất/nhân dòng.','docs/07_runbook.md; reports/week3/07_reconciliation.csv','PARTIAL','Nguồn đã có số kỳ vọng độc lập; chưa chạy ETL TV5 trong tuần 1.'),
 ('C08','Dimension','TV4;TV3','Q11','Catalog có row count, key, Unknown, hierarchy đã xác minh, mẫu thật.','docs/08_dimension_catalog.csv; reports/week3/08_dimension_observed.csv','NOT_RUN','Chưa nghiệm thu Dimension TV5.'),
 ('C09','Mô hình OLAP','TV4;TV3','Q05;Q10;Q11','Bus matrix, grain, logic/physical overall và >=2 Mart SQL thật không Fact–Fact fanout.','docs/09_bus_matrix.md; sql/03_dw_ddl.sql; sql/04_create_marts.sql','NOT_RUN','Chưa kiểm mô hình/database TV5.'),
 ('C10','Dashboard/BI','TV4','Q06;Q07;Q12;Q13','3 dashboard/story, DAX/slicer/drill/tooltip/đơn vị, >=10 SQL–DAX cases; công bố cuối dự án.','docs/10_dashboard_specs.md; tests/publication_precheck.md','NOT_RUN','Công bố hoãn theo người dùng; không phải FAIL tuần 1. BI/DAX vẫn chờ giai đoạn tương ứng.'),
 ('C11','Tổng kết/hiệu năng/hồ sơ','TV5','Q14;Q15','Benchmark >=3 lần/biến thể, query plan/median, lessons/report/slide/backup có bằng chứng.','tests/test_plan.md; reports/qa_issue_log.csv','NOT_RUN','Test plan và sổ lỗi đã tạo; chưa benchmark hay nghiệm thu gói nộp cuối kỳ.'),
]
matrix=[dict(criterion_Cxx=c,name=n,product_owner=o,qa_owner='TV5',acceptance_reviewer='TV1; relevant owner',test_ids=q,pass_criteria=p,evidence=e,current_status=s,gap=g,reviewed_at=NOW) for c,n,o,q,p,e,s,g in criteria_data]
write_csv(ROOT/'reports/qa_acceptance_matrix.csv',matrix)
md('reports/11_criteria_readiness.md',f'''
# Ma trận nghiệm thu C01–C11 — TV5

Cập nhật {NOW}. **Ma trận được lập đầy đủ không có nghĩa 11 tiêu chí đã đạt.** Cxx là cách nhóm tổ chức minh chứng, không phải điểm do giảng viên chấm. Owner QA: TV5; người chốt: TV1 với các owner liên quan.

Nguồn: Đề cương V3 mục 3/15, phân công V3 mục 10, test plan Q01–Q15. Dữ liệu máy đọc đủ điều kiện/owner/evidence/gap: [qa_acceptance_matrix.csv](qa_acceptance_matrix.csv).

| Mã | Nội dung / owner sản phẩm | Test | Trạng thái hiện tại | Phần chưa đủ |
|---|---|---|---|---|
'''+'\n'.join(f'| {r["criterion_Cxx"]} | {r["name"]} / {r["product_owner"]} | {r["test_ids"]} | {r["current_status"]} | {r["gap"]} |' for r in matrix)+'''

## Điều kiện chuyển PASS

Mỗi tiêu chí cần test đã thực chạy đúng phạm vi, expected/actual, hash/kỳ/filter, evidence và reviewer. File hiện diện hoặc chủ task tự báo 100% không tự được tính nghiệm thu. Không ký thay TV1, không tự sửa kết quả owner.

L5-01 là **sản phẩm kế hoạch QA**, được bàn giao REVIEW sau khi đủ 15 test và 11 tiêu chí. C11 của toàn môn còn benchmark/lessons/release, nên không được đổi C11 thành PASS chỉ vì test plan đã xong.

Q13/L5-03 chuyển tới cuối dự án theo quyết định người dùng. Công bố chưa PASS; thay đổi lịch không làm ảnh hưởng việc bàn giao tuần 1.
''')

issues=[
 dict(issue_id='QA-W1-001',type='PLANNING_DECISION',task_id='L5-03;L5-12',criterion_Cxx='C10',owner='TV4;TV5',severity='INFO',status='DEFERRED_BY_USER',expected='Công bố khi hoàn tất toàn bộ, rồi TV5 kiểm anonymous/model/export.',actual='Người dùng yêu cầu bỏ qua public ở giai đoạn hiện tại; chưa chạy public test mới.',steps_to_reproduce='Đọc quyết định người dùng trích trong reports/qa_powerbi_publish.md; xem PUB-01…06.',deadline='Cuối dự án, sau khi hoàn tất sản phẩm; trước nghiệm thu công bố cuối kỳ.',evidence_link='reports/qa_powerbi_publish.md; tests/publication_precheck.md',opened_at=DATE,resolution='Không là blocker tuần 1; giữ điều kiện kiểm ở cuối dự án.',retest='Chỉ đóng khi PUB-01…06 thực chạy và TV1 review.',reviewer='TV1 acceptance pending'),
 dict(issue_id='QA-W1-002',type='KNOWN_SCOPE_LIMIT',task_id='L2-02;L2-07;L5-02;L5-05',criterion_Cxx='C03;C04',owner='TV2',severity='P1',status='OPEN',expected='Miền mã chính thức đầy đủ/đúng kỳ trước khi gọi FK business VERIFIED hoặc tính coverage toàn miền.',actual='Definitions được đối chiếu FWD; verified_codebook_manifest vẫn PARTIAL cho nhiều miền và UNSUPPORTED cho Grade đơn lẻ.',steps_to_reproduce='Đọc reports/qa_dictionary_semantics_review.csv và data/reference/verified_codebook_manifest.csv; tách field definition khỏi historical allowed values.',deadline='Trước nghiệm thu quan hệ và các KPI dùng coverage/hierarchy; phối hợp tuần 2.',evidence_link='reports/qa_dictionary_semantics_review.csv; data/reference/verified_codebook_manifest.csv',opened_at=DATE,resolution='Không sửa nhãn trạng thái TV2; giữ PARTIAL/UNSUPPORTED và bàn giao giới hạn.',retest='Khi có codebook đúng kỳ, QA độc lập key/orphan/duplicate/row-preservation.',reviewer='TV1 acceptance pending'),
]
write_csv(ROOT/'reports/qa_issue_log.csv',issues)
md('reports/TV5_week1_summary.md',f'''
# Bàn giao tuần 1 — TV5

**Hai đầu việc thực hiện tuần 1 đã có sản phẩm và bằng chứng để gửi REVIEW; công bố công khai được người dùng hoãn đến cuối dự án.** Không ghi DONE/PASS thay TV1. Cập nhật {NOW}.

| Task | Việc đã làm | Kết quả / trạng thái |
|---|---|---|
| L5-01 | Test plan Q01–Q15 có owner, input, bước/SQL, expected/actual/status/evidence; ma trận C01–C11; sổ phát hiện | Hồ sơ đủ; REVIEW, chờ TV1 |
| L5-02 | Tự viết/chạy scanner PyArrow trên 12 Parquet; đo {fmt(summary['rows'])} dòng, 804 file-field; review 64 mục Dictionary với định nghĩa OPM | {fmt(summary['check_count'])} phép đo PASS, 0 FAIL; nghĩa và dữ liệu có bằng chứng; miền mã lịch sử còn PARTIAL; REVIEW, chờ TV1 |
| L5-03 | Ghi quyết định người dùng và checklist cuối dự án; phân biệt hồ sơ TV4 cũ với kiểm tài khoản hiện tại | DEFERRED_BY_USER; không chặn tuần 1; công bố chưa được test/PASS |

## Tài liệu chính

- [Test plan](../tests/test_plan.md) và [15 test cases CSV](../tests/test_cases_q01_q15.csv).
- [Ma trận 11 tiêu chí](11_criteria_readiness.md), [matrix CSV](qa_acceptance_matrix.csv), [sổ phát hiện](qa_issue_log.csv).
- [Review độc lập nguồn](qa_tv2_profiling_review.md), [inventory](03_inventory_crosscheck.csv), [review nghĩa trường](qa_dictionary_semantics_review.csv).
- [Ghi nhận hoãn public](qa_powerbi_publish.md) và [checklist khi công bố](../tests/publication_precheck.md).
- [Evidence index](../evidence/TV5_week1/README.md); run `{summary['run_id']}`.

## Cách đọc tiến độ

L5-01/L5-02: **100% phần sản phẩm bàn giao**, nghiệm thu chính thức vẫn **chờ TV1**. Hai task đang trong phạm vi phải làm của tuần 1 đã được chuẩn bị đầy đủ; L5-03 chuyển cuối dự án theo người dùng, không tính là việc thiếu chặn tuần 1 và cũng không tính là task đã PASS. Nếu giữ mẫu số ba task gốc, cần hiển thị riêng “2 đã bàn giao, 1 hoãn”, tránh tự quy đổi thành 100% nghiệm thu.

Các test DB/ETL/SQL–DAX/benchmark/release trong plan vẫn NOT_RUN hoặc PARTIAL đúng phạm vi; tuần 2–3 không được đánh dấu hoàn thành chỉ vì nguồn tuần 1 đã audit.

## Handoff cho TV1/TV2

TV1 review test plan, matrix, số liệu và bằng chứng trước khi điền xác nhận trong tracker. TV2 nhận QA-W1-002 về miền mã lịch sử; dữ liệu profiling/Dictionary gốc của TV2 được giữ nguyên. Không mở issue GitHub hoặc gửi tin nhắn thay nhóm trong lượt này.
''')

md('evidence/TV5_week1/README.md',f'''
# Hồ sơ bằng chứng TV5 — tuần 1

Ngày cập nhật {NOW}. Lượt đo nguồn: **{summary['run_id']}**. Owner TV5, trợ lý thực thi; reviewer nghiệm thu TV1 **chưa ký**. Public hoãn tới cuối dự án theo quyết định người dùng.

## Bằng chứng đã chạy

| File | Nội dung |
|---|---|
| [{summary['run_id']}/command_output.txt]({summary['run_id']}/command_output.txt) | Lệnh, Python/PyArrow/OS, thời gian và output mỗi file |
| [{summary['run_id']}/summary.json]({summary['run_id']}/summary.json) | {fmt(summary['check_count'])} PASS/0 FAIL, tổng nguồn và input/script SHA-256 |
| [{summary['run_id']}/inventory_crosscheck.csv]({summary['run_id']}/inventory_crosscheck.csv) | 12 hash, version, rows, schema, count/time đo trực tiếp |
| [{summary['run_id']}/checks.csv]({summary['run_id']}/checks.csv) | Expected/actual/status từng phép kiểm |
| [{summary['run_id']}/column_profile.csv]({summary['run_id']}/column_profile.csv) | 804 file-field; NULL/rỗng/REDACTED và số 0 đầu |
| [{summary['run_id']}/column_quality_aggregated.csv]({summary['run_id']}/column_quality_aggregated.csv) | 201 family-field, mẫu số đúng family |
| [{summary['run_id']}/dictionary_data_review.csv]({summary['run_id']}/dictionary_data_review.csv) | 64 mục Dictionary: kiểu, ví dụ, số đếm và tỷ lệ |
| [{summary['run_id']}/raw_immutability.csv]({summary['run_id']}/raw_immutability.csv) | Hash/size/mtime trước–sau cho 12 raw |
| [reference/FWD_Data_Dictionary_20261129.xlsx](reference/FWD_Data_Dictionary_20261129.xlsx) | Bản workbook định nghĩa chính thức OPM đã tải |
| [reference/provenance.json](reference/provenance.json) | URL, ngày tải, SHA-256 và giới hạn phạm vi definitions |
| [reference/FWD_definitions_reviewed.csv](reference/FWD_definitions_reviewed.csv) | Đối chiếu định nghĩa từng field/family; locator Sheet1 |
| [L1-03_review.md](L1-03_review.md) | Biên bản hỗ trợ TV1 có từ trước; không dùng thay L5-01/L5-02 |

`LATEST_RUN.json` xác định lượt mới nhất. Lượt cũ không bị ghi đè. `release_manifest.csv` sẽ được tạo sau kiểm tra gói để kiểm hash các tài liệu/đầu ra; manifest không bao gồm chính nó để tránh vòng lặp.

## Tái lập

Môi trường chỉ cần Python >=3.11 và PyArrow phiên bản ghim ở [requirements-qa.txt](requirements-qa.txt). Chạy lệnh tại [test_plan.md](../../tests/test_plan.md), đổi run-id. Muốn chỉ kiểm hồ sơ đã tạo: `python tests/verify_tv5_week1_package.py`.

Scanner không import mã TV1/TV2/TV3, không tải lại raw baseline, không sửa sản phẩm owner và không chạy ETL vào DB chính. Defintion review dùng bản OPM hiện hành; lịch sử mã/FK chưa tự thành VERIFIED.

## Công bố cuối dự án

[Quyết định hoãn và phạm vi chứng cứ](../../reports/qa_powerbi_publish.md) ghi đúng chỉ đạo người dùng. Không có ảnh public test mới vì người dùng yêu cầu hoãn. Khi đến giai đoạn công bố, thực hiện PUB-01…06 và lưu evidence mới.
''')
md('evidence/TV5_week1/requirements-qa.txt','pyarrow==26.0.1')
print(json.dumps(dict(run_id=summary['run_id'],checks=summary['check_count'],semantics=len(semantics),test_cases=len(cases),criteria=len(matrix),issue_count=len(issues),publication='DEFERRED_BY_USER'),ensure_ascii=False))
