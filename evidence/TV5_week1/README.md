# Hồ sơ bằng chứng TV5 — tuần 1

**Nghiệm thu hiện hành:** [TV1 xác nhận L5-01/L5-02 DONE/PASS](TV1_acceptance_20261129.md). L5-03 hoãn, chưa PASS.

Ngày cập nhật 2026-11-29T11:26:49.152048+07:00. Lượt đo nguồn: **run_20261129_week1_audit**. Owner TV5, trợ lý thực thi; reviewer TV1 **đã xác nhận L5-01/L5-02 ngày 29/11/2026**. Public hoãn tới cuối dự án theo quyết định người dùng.

## Bằng chứng đã chạy

**Bổ sung kiểm TV2/TV3 ngày 29/11:** [báo cáo QA](../../reports/TV5_upstream_week1_review.md), [kết quả 9 task](upstream_review_20261129/results.json), [source replay độc lập](upstream_review_20261129/source_replay/summary.json), [32 kiểm PostgreSQL](upstream_review_20261129/database_replay.json), [kiểm bảo toàn tracker](upstream_review_20261129/tracker_preservation.json). 8 task đạt QA, L2-02 thiếu bản lưu Duty Stations. Không thay xác nhận DONE của TV1 hoặc tự hoàn thành các task TV5 tuần 2–3.

| File | Nội dung |
|---|---|
| [run_20261129_week1_audit/command_output.txt](run_20261129_week1_audit/command_output.txt) | Lệnh, Python/PyArrow/OS, thời gian và output mỗi file |
| [run_20261129_week1_audit/summary.json](run_20261129_week1_audit/summary.json) | 6.848 PASS/0 FAIL, tổng nguồn và input/script SHA-256 |
| [run_20261129_week1_audit/inventory_crosscheck.csv](run_20261129_week1_audit/inventory_crosscheck.csv) | 12 hash, version, rows, schema, count/time đo trực tiếp |
| [run_20261129_week1_audit/checks.csv](run_20261129_week1_audit/checks.csv) | Expected/actual/status từng phép kiểm |
| [run_20261129_week1_audit/column_profile.csv](run_20261129_week1_audit/column_profile.csv) | 804 file-field; NULL/rỗng/REDACTED và số 0 đầu |
| [run_20261129_week1_audit/column_quality_aggregated.csv](run_20261129_week1_audit/column_quality_aggregated.csv) | 201 family-field, mẫu số đúng family |
| [run_20261129_week1_audit/dictionary_data_review.csv](run_20261129_week1_audit/dictionary_data_review.csv) | 64 mục Dictionary: kiểu, ví dụ, số đếm và tỷ lệ |
| [run_20261129_week1_audit/raw_immutability.csv](run_20261129_week1_audit/raw_immutability.csv) | Hash/size/mtime trước–sau cho 12 raw |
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

## Review kỹ thuật sau bàn giao

[Kết quả review và lượt chạy lại tách biệt](../../reports/TV5_week1_technical_review.md): L5-01/L5-02 PASS trong phạm vi tuần 1; 12 điều kiện review và 6.848 phép đo tái lập đều đạt. TV1 đã xác nhận hai task; tracker ghi DONE/PASS. L5-03 hoãn và chưa PASS.

## Chốt và đồng bộ cuối 29/11/2026

[Kết luận toàn bộ việc TV5](../../reports/TV5_status_review_20261129.md), [nguồn ủy quyền và phạm vi](final_review_20261129/decision.json), [kiểm bảo toàn tracker](final_review_20261129/tracker_sync.json). Tám task upstream được nghiệm thu theo yêu cầu TV1; không cộng thành task chính TV5.
