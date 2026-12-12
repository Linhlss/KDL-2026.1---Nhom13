# Bàn giao tuần 5 — Thành viên 3

**Trạng thái: TV3_TECHNICAL_REVIEW.** Phần mã, dữ liệu và tài liệu TV3 được kiểm tại máy Mac của TV3. Máy demo chưa chốt; chưa có link slide chung hoặc kết quả TV5 tự chạy theo xác nhận của người dùng. Các mục cần nhóm xác nhận vẫn giữ PENDING, không tự đánh dấu DONE/freeze.

## Thành phẩm để nhận và ghép báo cáo

| Thành phẩm | Vị trí |
|---|---|
| C06–C07 chỉnh sửa được | [TV3_C06_C07_week5.docx](TV3_C06_C07_week5.docx) |
| Tám slide kỹ thuật, bảng chỉnh sửa được, có notes/nguồn | [TV3_ETL_DW_week5.pptx](TV3_ETL_DW_week5.pptx) |
| Kịch bản và phân bổ thời gian để tập 3–5 phút | [Kịch bản mục tiêu 4 phút](TV3_week5_speaker_script.md) |
| Runbook Mac/Windows, dựng sạch/restore/recovery/DAX | [TV3_week5_runbook.md](../../docs/TV3_week5_runbook.md) |
| Kiến trúc, ETL và mô hình vật lý G5 | [Danh mục sơ đồ](../../diagrams/TV3_week5_README.md) |
| Aggregate dump mới, 3 Dim + 5 Mart | [workforce_g5_aggregate.dump](workforce_g5_aggregate.dump), [SHA-256](workforce_g5_aggregate.dump.sha256) |
| Toàn bộ schema, không dữ liệu | [workforce_g5_schema.sql](workforce_g5_schema.sql), [SHA-256](workforce_g5_schema.sql.sha256) |
| Checksum thành phẩm | [SHA256SUMS.txt](SHA256SUMS.txt) |
| Dữ kiện dùng chung cho report/slide | [final_data.json](../../reports/week5/final_data.json) |
| Checklist tiếp nhận chưa điền | [recipient_acceptance_template.csv](recipient_acceptance_template.csv) |

Không chứa raw Parquet, Fact/ODS dòng chi tiết hoặc cấu hình đăng nhập. Dump chỉ phục vụ model aggregate; schema-only không phục hồi dữ liệu kho. PostgreSQL 18.7 là phiên bản đã kiểm tạo/restore; đọc runbook trước khi dùng bản khác. Gói G3/tuần 4 được giữ nguyên làm lịch sử.

## Kết quả kỹ thuật và bằng chứng

| Công việc theo kế hoạch tuần 5 | Kết quả TV3 | Bằng chứng |
|---|---|---|
| Chốt mapping/phiên bản | 228 dòng, 50/50 cột DW; ba file giống byte bản TV2 a511774 | [Mapping receipt](../../reports/week5/mapping_receipt.json) |
| Dựng sạch baseline rồi P1 July thật | 15 file, 11.436.134 dòng; July thêm 2.254.844 | [Clean replay](../../evidence/TV3_week5/run_20261213/replay_manifest.json) |
| Rerun và ca lỗi | May/P1 mỗi lượt 18 phạm vi không đổi; P1 lần lặp thêm 0; 10/10 ca fixture PASS | [G5 verification](../../evidence/TV3_week5/run_20261213/g5_verification/g5_verification.json), [P1 tests](../../evidence/TV3_week5/run_20261213/p1_regression.json) |
| Đối soát kho | 190 quality, 55 kiểm nối, 105 kiểm J06 PASS; 15 J06 DAX PENDING | [CSV quality](../../evidence/TV3_week5/run_20261213/g5/reports/09_quality_checks.csv) |
| SQL–DAX | 332 ca SQL mới: 329 PENDING_TV4 + 3 SQL_ONLY; 34 giá trị khớp hồ sơ v18 ghi sẵn | [SQL manifest](../../reports/week5/sql_dax_manifest.json), [v18 comparison](../../reports/week5/v18_comparison.json), [34 ca chi tiết](../../reports/week5/sql_dax_final.csv) |
| Benchmark | TV3 đo warm-up + 3 lượt mỗi biến thể trên DB clone, đối chiếu kết quả và gỡ index thử | [Báo cáo benchmark](../../reports/TV3_week5_benchmark.md) |
| Backup và tiếp nhận | Restore 8 bảng aggregate và schema đầy đủ khớp | [Handoff check](../../evidence/TV3_week5/run_20261213/handoff_check.json) |
| Báo cáo và 8 slide | Đã tạo riêng phần TV3; chờ link để ghép vào bài chung | Hai file Office ở đầu trang |

Mọi số liệu DAX v18 là **tái sử dụng hồ sơ đã ghi sẵn**, không phải DAX live trên Mac. JSON v18 không ghi người thao tác, vì vậy không gán cho TV5. Hai trong 34 ca là nhãn tháng; phép so dữ liệu tám bảng bỏ surrogate agency/category và giữ mọi cột nghiệp vụ/khóa tự nhiên. [Comparison receipt](../../reports/week5/v18_comparison.json) ghi rõ checksum source và giới hạn.

## Câu hỏi giải trình → bằng chứng

| Câu hỏi | Bằng chứng có thể mở khi review |
|---|---|
| Đã nạp đủ và giữ nguyên baseline chưa? | [Số dòng 12 file baseline](../../evidence/TV3_week5/run_20261213/baseline/reports/07_file_counts.csv), [15 file G5 và SHA](../../evidence/TV3_week5/run_20261213/g5_verification/g5_verification.json) |
| JOIN có mất hoặc nhân dòng không? | [55 kiểm cardinality](../../evidence/TV3_week5/run_20261213/g5_verification/fact_join_cardinality.csv); kiểm theo file, vai trò tháng, agency/category |
| Unknown có bị loại khỏi tổng không? | [Kiểm quality](../../evidence/TV3_week5/run_20261213/g5/reports/09_quality_checks.csv), [DDL Fact/Dimension](../../sql/03_dw_ddl.sql), [chính sách key 0](../../docs/08_dimension_policy.md) |
| Vì sao giữ sự kiện khác kỳ? | [SQL report/effective](../../sql/tests/12_g5_action_timing.sql), [34 ca gồm D4](../../reports/week5/sql_dax_final.csv) |
| Rerun May và P1 có giữ dữ liệu không? | [Trước May](../../evidence/TV3_week5/run_20261213/g5/g5_before_may.json), [sau May](../../evidence/TV3_week5/run_20261213/g5/g5_after_may.json), [sau lặp P1](../../evidence/TV3_week5/run_20261213/g5/g5_after_repeat.json); phạm vi fingerprint ghi trong runbook |
| File thứ hai lỗi thì kỳ có bị nạp dở không? | [Ca P1_SECOND_FAMILY_FAILURE_ROLLS_BACK_WHOLE_RELEASE](../../evidence/TV3_week5/run_20261213/p1_regression.json), [mã fixture](../../tests/tv3_week5_checks.py) |
| Tại sao dùng Mart, index có luôn nhanh hơn không? | [Benchmark đo mới](../../reports/TV3_week5_benchmark.md), plan và kiểm kết quả bằng nhau; không suy rộng số đo sang máy khác |
| Người nhận có thể phục hồi đúng phạm vi nào? | [Restore check](../../evidence/TV3_week5/run_20261213/handoff_check.json), [runbook](../../docs/TV3_week5_runbook.md); aggregate 8 bảng khác với kho đầy đủ |
| SQL khớp DAX có phải TV5 đã nghiệm thu không? | [Provenance v18](../../reports/week5/v18_comparison.json), [332 ca còn chờ actual](../../reports/week5/sql_dax_manifest.json); chưa có kết luận TV5 |

## Người nhận tự chạy

Sau khi cài dependency, cấu hình PG local và nhận đủ baseline 12 file theo [runbook](../../docs/TV3_week5_runbook.md):

```sh
.venv/bin/python -u evidence/TV3_week5/reproduce_week5.py --config configs/.env --raw-dir data/raw --database tv3_w5_recipient_01 --output .qa/TV3_week5_recipient_01 --operator "TEN_NGUOI_THUC_SU_CHAY"
```

Tên DB/output phải mới. Script không ghi đè DB đã có; catalog/hash/schema thay đổi phải dừng review. Chứng cứ phát hành TV3 đã chuẩn hóa đường dẫn local, giữ checksum trước/sau biến đổi trong [publication_receipt.json](../../evidence/TV3_week5/run_20261213/publication_receipt.json).

## Các xác nhận còn chờ

| Xác nhận | Người phụ trách | Trạng thái |
|---|---|---|
| Chọn máy demo và diễn tập toàn luồng | TV1/nhóm | PENDING_GROUP_SELECTION |
| Refresh PostgreSQL → Power BI và DAX/live UI đúng bản | TV4 | PENDING_TV4_DEMO |
| Người nhận tự restore/replay theo runbook | Người nhận | PENDING_RECIPIENT |
| Ít nhất 10 ca QA và benchmark tự chạy, có máy/operator | TV5 | PENDING_TV5 |
| Ghép C06–C07 và tám slide vào tài liệu/slide chung | TV1/TV3 khi có link | PENDING_TV1_LINK |
| Chốt bản freeze sau các bước trên | TV1 | PENDING_TV1 |

Liên quan [#18](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/18), [#54](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/54), [#55](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/55), [#56](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/56), [#57](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/57), [#58](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/58) và [checklist G5 #73](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/73). File này ghi kết quả của TV3, không thay thao tác nghiệm thu hoặc đóng issue của nhóm.
