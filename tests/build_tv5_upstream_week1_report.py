"""Build the task-level TV5 review report from completed QA evidence."""
from pathlib import Path
import csv
from datetime import datetime
import hashlib
import json
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence/TV5_week1/upstream_review_20261129'
REPORT='reports/TV5_upstream_week1_review.md'
REVIEWER='TV5 — Codex kiểm theo yêu cầu người dùng'


def main():
    source=json.loads((OUT/'source_documents.json').read_text())
    database=json.loads((OUT/'database_replay.json').read_text())
    checks=source['checks']+database['checks']
    expected_failures={('L2-02','Downloaded Duty Stations original/snapshot with provenance is retained')}
    assert {(r['task_id'],r['check']) for r in checks if r['result']=='FAIL'}==expected_failures,'Investigate unexpected QA failures before building the task report'
    tasks=[
        dict(id='L2-01',row=29,owner='TV2',title='Inventory và checksum 12 Parquet',result='PASS',
             expected='Đủ 12 file, đúng phiên bản, rows/columns/bytes/schema/hash; prototype TV3 cùng baseline.',
             finding='Đủ 12 file, 9.181.290 dòng. SHA-256, schema và số đo khớp; hai file prototype TV3 thuộc baseline.',
             nextAction='TV1 chốt DONE. Không còn bước kiểm inventory tuần 1 phải chờ TV5.',
             products=['docs/03_source_inventory.csv','data/manifest/sha256.txt'],
             evidence=['evidence/TV5_week1/upstream_review_20261129/source_replay/summary.json','reports/TV5_upstream_week1_review.md'],
             limits='Không xác nhận độ đầy đủ của bảng mã lịch sử hoặc pipeline DB.'),
        dict(id='L2-02',row=30,owner='TV2',title='Tài liệu OPM và bản gốc có provenance',result='FAIL',
             expected='Có FWD Dictionary, nguồn EHRI Current/Past và Duty Stations đã lưu bản gốc/bản chụp; có URL, ngày lấy, phạm vi và giới hạn.',
             finding='Đã có định nghĩa FWD và ZIP EHRI Current/Past. Duty Stations mới có URL/NEED_VERIFY, chưa tìm thấy bản gốc/bản chụp và provenance của dữ liệu đã tải.',
             nextAction='TV2 lưu bản export/bản chụp Duty Stations và cập nhật manifest: URL, ngày lấy, file, SHA-256, phạm vi áp dụng; TV5 kiểm lại.',
             products=['data/reference/README.md','data/reference/reference_manifest.csv'],
             evidence=['evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv','reports/TV5_upstream_week1_review.md'],
             limits='Thiếu bản chụp là thiếu đầu ra lưu trữ của task. Các miền mã lịch sử PARTIAL là giới hạn riêng, không tự coi bảng mã hiện tại đúng kỳ 03–06/2025.'),
        dict(id='L2-03',row=31,owner='TV2',title='Data Dictionary và nghĩa trường',result='PASS',
             expected='64 mục dataset–field: ví dụ thực, dtype, mẫu số, missing/REDACTED và định nghĩa; report_month được nhận diện là metadata dẫn xuất.',
             finding='64/64 mục khớp dữ liệu. Đã kiểm lại 61 locator định nghĩa FWD và 3 hợp đồng report_month; NULL/rỗng/REDACTED được tách riêng.',
             nextAction='TV1 chốt DONE trong phạm vi dictionary tuần 1. TV2/TV5 tiếp tục xác minh miền mã ở các task quan hệ tuần 2.',
             products=['docs/03_data_dictionary.csv'],
             evidence=['evidence/TV5_week1/upstream_review_20261129/definition_locator_checks.csv','evidence/TV5_week1/upstream_review_20261129/source_replay/dictionary_data_review.csv','reports/TV5_upstream_week1_review.md'],
             limits='Đạt định nghĩa và đo chất lượng; không nâng business FK hoặc miền mã lịch sử lên VERIFIED.'),
        dict(id='L2-04',row=32,owner='TV2',title='ERD nguồn v0/v1 và PK/FK dự kiến',result='PASS',
             expected='source_file + ba bảng record, PK kỹ thuật và grain tách biệt; lookup chưa xác minh phải PARTIAL/nét đứt; không có employee_id giả.',
             finding='ERD có PK (file_id, source_row_ordinal), lineage file 1:N, ba grain riêng; ba quan hệ lookup nét đứt/PARTIAL, không nối cá nhân xuyên họ.',
             nextAction='Gửi TV1 chốt bản ERD. TV3/TV5 tiếp tục kiểm FK thực thi ở task tuần 2.',
             products=['diagrams/04_relational_source_erd.drawio','docs/04_source_model_handoff.md'],
             evidence=['evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv','reports/TV5_upstream_week1_review.md'],
             limits='Review phối hợp theo kế hoạch thực thi. Reviewer chính trong tracker vẫn TV1; đây là PASS thiết kế tuần 1, không phải PASS toàn bộ C04 hoặc FK DB.'),
        dict(id='L2-05',row=33,owner='TV2',title='Taxonomy và luồng dữ liệu nguồn',result='PASS',
             expected='Đủ năm nhánh, ví dụ truy được về file/tháng thật; phân biệt quy trình OPM với pipeline nhóm và nhãn dữ liệu trên mũi tên.',
             finding='Đủ năm nhánh; các ví dụ 0301/GS/AC/SC tồn tại. Số 43 Accessions lệch tháng và 24.088 Separations khớp nguồn tháng 04. Sơ đồ tách ranh giới bàn giao.',
             nextAction='TV1 chốt DONE trong phạm vi taxonomy/source flow tuần 1.',
             products=['docs/03_taxonomy.md','diagrams/03_opm_source_flow.drawio'],
             evidence=['evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv','reports/TV5_upstream_week1_review.md'],
             limits='Không nghiệm thu EDA chuyên sâu hoặc mô hình DW từ kết quả này.'),
        dict(id='L3-01',row=47,owner='TV3',title='Môi trường PostgreSQL và cấu hình mẫu',result='PASS',
             expected='Dependencies cài được, cấu hình mẫu không chứa mật khẩu; kết nối được và tạo đủ bảy schema, chạy lại an toàn.',
             finding='Cài đúng requirements, pip check đạt. Chạy SQL tạo đủ 7 schema hai lần trong cụm QA riêng; cấu hình mẫu dùng placeholder.',
             nextAction='TV1 chốt DONE cho nền tảng tuần 1. Ghi nhận môi trường QA PostgreSQL 17.12, khác bản 18.7 TV3 đã tự báo.',
             products=['docs/06_environment_setup.md','configs/.env.example','sql/01_create_schemas.sql','requirements.txt'],
             evidence=['evidence/TV5_week1/upstream_review_20261129/database_replay.json','evidence/TV5_week1/upstream_review_20261129/environment_dependencies.txt','reports/TV5_upstream_week1_review.md'],
             limits='Kiểm trực tiếp trên macOS/PostgreSQL 17.12. Không tuyên bố vừa cài lại trên Windows hay tái tạo chính xác máy TV3.'),
        dict(id='L3-02',row=48,owner='TV3',title='Prototype ingest, đối soát và chạy lại',result='PASS',
             expected='Nạp dữ liệu thật đúng hash, row count, ordinal, kiểu text; chạy lại không tăng dòng; lỗi phải giữ trạng thái đã commit.',
             finding='Nạp 7.153 Accessions, 50.000 Employment và 24.088 Separations. Đối soát 5.348.476 ô, 0 lệch. Rerun, chặn checksum sai và rollback sau COPY đều đạt.',
             nextAction='TV1 chốt DONE cho prototype. Full ETL/ODS/Fact/Mart vẫn cần kiểm riêng tuần 2–3.',
             products=['etl/prototype_ingest.py','reports/TV3_week1_prototype_results.md'],
             evidence=['evidence/TV5_week1/upstream_review_20261129/database_replay.json','evidence/TV5_week1/upstream_review_20261129/prototype_load_log.csv','reports/TV5_upstream_week1_review.md'],
             limits='Employment chỉ kiểm 50.000 dòng đầu. Không dùng kết quả mẫu để nhận toàn kỳ hoặc toàn bộ pipeline.'),
        dict(id='L3-03',row=49,owner='TV3',title='Kiến trúc và phương án TV4 kết nối',result='PASS',
             expected='Có file storage/ETL/DB/BI, địa chỉ vận hành và xác nhận TV4 restore/kết nối/SELECT hoặc bằng chứng lỗi.',
             finding='Có kiến trúc và gói chuyển DB. Bằng chứng TV4 tuần 2 xác nhận Windows workforce_g2_tv4 tại localhost:5432, hash dump khớp, 5 bảng và SELECT 3 KPI đúng.',
             nextAction='TV3 đồng bộ ghi chú “chờ TV4” cũ với bằng chứng mới. TV1 chốt task kiến trúc/kết nối tuần 1.',
             products=['diagrams/06_architecture_components.drawio','docs/06_environment_setup.md','handoff/TV3_G2/README.md'],
             evidence=['docs/11_mvp_k01_result.md','evidence/TV4_week2/01_checksum_restore.png','evidence/TV4_week2/02_row_counts.png','evidence/TV4_week2/03_sql_kpi.png','reports/TV5_upstream_week1_review.md'],
             limits='Đã mở và xem ba ảnh Windows, đối chiếu hash dump hiện có. Đây là review bằng chứng đã bàn giao, không phải TV5 vừa điều khiển Windows, và không nghiệm thu SQL–DAX.'),
        dict(id='L3-04',row=50,owner='TV3',title='Phản biện PK/FK và ERD TV2',result='PASS',
             expected='Biên bản theo từng quan hệ, phiên bản đầu vào rõ, phân biệt khóa kỹ thuật với business lookup; không áp FK chưa xác minh.',
             finding='Bản G2 ngày 21/11 đã có đầu vào TV2 và trạng thái từng quan hệ. Hai bộ thống kê khóa mẫu đã được TV5 tính lại khớp. DDL không áp FK nghiệp vụ ref chưa xác minh.',
             nextAction='Gỡ BLOCKED thiếu ERD cũ, chuyển REVIEW/PASS QA. TV1/TV2 chốt phối hợp; FK thực thi/lineage toàn G2 kiểm riêng tuần 2.',
             products=['docs/TV3_week1_erd_review.md','docs/04_relationship_audit.csv'],
             evidence=['evidence/TV5_week1/upstream_review_20261129/database_replay_checks.csv','evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv','reports/TV5_upstream_week1_review.md'],
             limits='Reviewer phối hợp theo kế hoạch thực thi, không đổi cột phân công J. Không nâng PARTIAL/UNSUPPORTED hay tự nhận toàn bộ C04.'),
    ]
    final_path=ROOT/'evidence/TV5_week1/final_review_20261129/decision.json'
    final=json.loads(final_path.read_text()) if final_path.is_file() else None
    for task in tasks:
        task['checks']=[r for r in checks if r['task_id']==task['id']]
        assert task['checks'] and ('FAIL' if any(r['result']=='FAIL' for r in task['checks']) else 'PASS')==task['result'],task['id']
        accepted=bool(final and task['id'] in final['accepted_upstream_tasks'])
        task['formalStatus']='DONE / PASS · chốt theo yêu cầu TV1' if accepted else 'CHỜ TV1 CHỐT DONE' if task['result']=='PASS' else 'CẦN BỔ SUNG VÀ KIỂM LẠI'
        if accepted: task['nextAction']='Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.'
    assert database['copied_source_cells']==5348476
    result=dict(reviewedAt=datetime.now(ZoneInfo('Asia/Ho_Chi_Minh')).isoformat(),reviewer=REVIEWER,
                report=REPORT,scope='TV2 L2-01…L2-05 và TV3 L3-01…L3-04, chỉ phạm vi tuần 1.',
                passed=8,failed=1,total=9,passedPercent=8/9*100,
                taskAcceptance='Tám task QA PASS đã chốt DONE theo yêu cầu TV1 trong phạm vi tuần 1; L2-02 DOING/FAIL. Không nâng kết quả thành nghiệm thu full pipeline. Phân công gốc giữ nguyên.',
                sourceChecks=dict(passed=6848,failed=0,rows=9181290,files=12),
                databaseChecks=dict(passed=32,failed=0,cells=5348476),
                referenceIssue='Thiếu bản lưu Duty Stations có provenance — TV2 bổ sung.',tasks=tasks)
    (OUT/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    with (ROOT/'reports/TV5_upstream_week1_review.csv').open('w',newline='',encoding='utf-8-sig') as stream:
        fields=['id','owner','title','result','finding','nextAction','limits','formalStatus']
        writer=csv.DictWriter(stream,fieldnames=fields,extrasaction='ignore',lineterminator='\n');writer.writeheader();writer.writerows(tasks)
    lines=['# TV5 kiểm các đầu việc tuần 1 của TV2 và TV3','',
           '**Chốt 29/11/2026:** Codex xác minh và nghiệm thu 8 task PASS trong phạm vi tuần 1 theo yêu cầu trực tiếp TV1. L2-02 giữ DOING/FAIL. [Quyết định](../evidence/TV5_week1/final_review_20261129/decision.json), [bảng chốt issue](TV5_status_review_20261129.md). Các mô tả quy trình trước chốt bên dưới là lịch sử kiểm kỹ thuật; trạng thái cuối theo CSV/quyết định và tracker đã đồng bộ.','',
           '**Ngày kiểm: 29/11/2026. Kết quả: 8/9 task ĐẠT QA, 1/9 CHƯA ĐẠT (L2-02).**',
           f'Người thực hiện: {REVIEWER}. Không ghi thay xác nhận cá nhân của TV1, TV2, TV3 hay TV4.','',
           '## Cách đọc kết quả','',
           '- ĐẠT là đủ điều kiện kiểm của TV5 trong phạm vi đầu việc tuần 1. Không phải toàn bộ tiêu chí C03/C04/C06/C07 đã đạt.',
           '- Tracker: cập nhật Q=PASS/FAIL, R ghi rõ kiểm bằng Codex; việc đạt giữ REVIEW chờ TV1 chốt DONE. Việc thiếu đầu ra giữ DOING/FAIL. Cột N tự báo và cột J phân công được giữ nguyên.',
           '- L2-04/L3-04 được kiểm phối hợp theo kế hoạch thực thi; không thay quyết định của reviewer chính đã phân công trong tracker.',
           '- Công bố công khai tiếp tục hoãn theo người dùng, không phải nguyên nhân chưa đạt trong đợt kiểm này.','',
           '## Kết quả theo đầu việc','',
           '| Task | Owner | Kết quả TV5 | Kết luận / việc tiếp |',
           '|---|---|---|---|']
    for task in tasks:lines.append(f'| {task["id"]} | {task["owner"]} | {"ĐẠT" if task["result"]=="PASS" else "CHƯA ĐẠT"} | {task["finding"]} {task["nextAction"]} |')
    lines+=['','## Bằng chứng đã chạy','',
            '- Nguồn: quét lại độc lập đủ 12 Parquet, 9.181.290 dòng; 6.848/6.848 phép đối chiếu PASS, không sửa raw. [Kết quả](../evidence/TV5_week1/upstream_review_20261129/source_replay/summary.json).',
            '- Dictionary: 64 mục đối chiếu dữ liệu, 61 định nghĩa tại đúng locator trong FWD và 3 metadata report_month. [Locator](../evidence/TV5_week1/upstream_review_20261129/definition_locator_checks.csv).',
            '- PostgreSQL: môi trường QA riêng PostgreSQL 17.12 Homebrew/Python 3.12.14, cài đúng requirements; 32/32 kiểm tra đạt. Nạp ba nguồn tháng 04 với Employment giới hạn 50.000 dòng. 5.348.476 ô nguồn–DB khớp, giữ NULL/rỗng/REDACTED/mã số 0 đầu. Chạy lại không tăng dòng; checksum sai bị từ chối; lỗi cố ý sau COPY dữ liệu thật rollback về đúng trạng thái đã commit. [Kết quả](../evidence/TV5_week1/upstream_review_20261129/database_replay.json).',
            '- Kết nối Windows: đã xem ba ảnh TV4 trong evidence/TV4_week2, kiểm SHA-256 dump đúng 837729db8c478d0cd8a08fa7aebb0b1154f67fbfeeeff7e31483ab0a48b3bcfa. 5 bảng có 3/123/14/114/88 dòng; K01/K06/K07 là 2.271.969/7.153/24.088. [Hồ sơ TV4](../docs/11_mvp_k01_result.md).',
            '- Luồng nguồn đối chiếu trang chính thức [OPM Data Sources](https://data.opm.gov/resources/data-sources), truy cập 29/11/2026. [Duty Stations](https://data.opm.gov/data-standards/duty-stations) có chức năng Export; chưa thấy bản lưu đã tải trong gói reference TV2. Đây là yêu cầu lưu bản gốc của task, không phải lỗi dữ liệu nguồn.','',
            '## Phần chưa đạt và người xử lý','',
            '**L2-02 — TV2:** lưu bản export/bản chụp Duty Stations; ghi URL, ngày lấy, đường dẫn, SHA-256 và kỳ áp dụng/giới hạn trong reference_manifest.csv. TV5 kiểm lại tính toàn vẹn và phạm vi. Không coi danh sách hiện tại là bộ mã lịch sử đã VERIFIED.',
            '**Giới hạn đã biết QA-W1-002 vẫn mở:** các miền mã lịch sử chưa đầy đủ. Việc này tiếp tục ảnh hưởng nghiệm thu quan hệ/coverage/hierarchy ở tuần 2, không làm mất kết quả inventory hoặc định nghĩa đã kiểm.','',
            '## Chi tiết phạm vi và tiêu chuẩn','']
    for task in tasks:
        lines += [f'### {task["id"]} — {task["title"]}', '',
                  f'- Tiêu chuẩn: {task["expected"]}',f'- Kết quả: **{"ĐẠT" if task["result"]=="PASS" else "CHƯA ĐẠT"}**. {task["finding"]}',
                  f'- Phạm vi: {task["limits"]}',f'- Tiếp theo: {task["nextAction"]}',
                  '- Sản phẩm: '+', '.join(f'`{p}`' for p in task['products']),
                  '- Bằng chứng: '+', '.join(f'`{p}`' for p in task['evidence']), '']
    lines+=['## Tái lập','',
            '`tests/tv5_upstream_week1_review.py source` chạy source scan trong shadow workspace. `database --config <QA config>` cần cụm PostgreSQL riêng có database workforce_dw. Không dùng configs/.env hay database vận hành của nhóm cho replay.',
            'Sau chạy, `tests/build_tv5_upstream_week1_report.py` tổng hợp kết quả và chặn nếu có lỗi khác chưa xử lý. `--reuse-source-replay` chỉ kiểm lại tài liệu bằng source replay mới của chính đợt này, không tự tạo kết quả source PASS.','']
    (ROOT/REPORT).write_text('\n'.join(lines))
    issue_path=ROOT/'reports/qa_issue_log.csv'
    with issue_path.open(newline='',encoding='utf-8') as stream:
        reader=csv.DictReader(stream);issues=list(reader);fields=reader.fieldnames
    issues=[r for r in issues if r['issue_id']!='QA-W1-003']
    issues.append(dict(issue_id='QA-W1-003',type='MISSING_REFERENCE_SNAPSHOT',task_id='L2-02',criterion_Cxx='C03',owner='TV2',severity='P2',status='OPEN',expected='Duty Stations có bản export/bản chụp đã lưu cùng URL/ngày lấy/SHA-256/phạm vi.',actual='reference_manifest.csv ghi DUTY NEED_VERIFY và URL live, chưa có bản lưu Duty Stations trong data/reference.',steps_to_reproduce='Đọc manifest dòng DUTY, liệt kê data/reference/source và đối chiếu đầu ra L2-02 trong tracker.',deadline='Trước khi chốt DONE L2-02; TV2 bổ sung, TV5 kiểm lại.',evidence_link=REPORT+'; evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv',opened_at='2026-11-29',resolution='TV2 lưu nguồn/provenance; giữ giới hạn miền mã lịch sử riêng.',retest='TV5 kiểm file/hash/URL/ngày/phạm vi rồi cập nhật Q PASS nếu đủ.',reviewer=REVIEWER))
    with issue_path.open('w',newline='',encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(issues)
    board=ROOT/'docs/00_task_board.md'
    task_by_id={t['id']:t for t in tasks}
    updated=[]
    for line in board.read_text().splitlines():
        parts=line.split('|')
        if len(parts)>=8 and parts[1].strip() in task_by_id:
            task=task_by_id[parts[1].strip()]
            parts[4]=' '+('DONE · PASS · theo yêu cầu TV1' if final and task['id'] in final['accepted_upstream_tasks'] else 'REVIEW · PASS QA TV5 29/11 · chờ TV1' if task['result']=='PASS' else 'DOING · FAIL QA TV5 · thiếu bản lưu Duty Stations')+' '
            if 'TV5_upstream_week1_review.md' not in parts[6]:parts[6]+=' [QA 29/11](../reports/TV5_upstream_week1_review.md) '
            if task['id']=='L3-03':parts[6]=parts[6].replace('chờ TV4 tự kết nối','[TV4 đã có bằng chứng Windows](11_mvp_k01_result.md)')
            line='|'.join(parts)
        updated.append(line)
    board.write_text('\n'.join(updated)+'\n')
    protected=json.loads((OUT/'protected_inputs.json').read_text())
    assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==sha for p,sha in protected.items())
    print(json.dumps(dict(tasks=9,passed=8,failed=1,failed_tasks=['L2-02'],raw_and_profile_inputs_unchanged=True),ensure_ascii=False))


if __name__=='__main__':main()
