# QA độc lập nguồn và Data Dictionary — TV5 tuần 1

**Kết luận trong phạm vi L5-02: PASS phép đo nguồn; miền mã lịch sử còn PARTIAL.** TV1 đã nghiệm thu L5-02 qua tin nhắn trực tiếp ngày 29/11/2026; xem [xác nhận](../evidence/TV5_week1/TV1_acceptance_20261129.md). Không có kết luận thay cho QA DB/ETL/Power BI tuần 2–3 hoặc nghiệm thu toàn bộ Q03.

## Lượt chạy thực tế

Owner: TV5. Thực thi: trợ lý theo yêu cầu TV5, không gán chữ ký cho cá nhân. Reviewer nghiệm thu: **TV1 đã xác nhận L5-02 ngày 29/11/2026** qua tin nhắn trực tiếp.

- Run: `run_20261129_week1_audit`.
- Thời gian: `2026-11-29T11:19:56.440442+07:00` → `2026-11-29T11:20:26.701338+07:00`; 30.261 giây.
- Môi trường: Python 3.12.14, PyArrow 26.0.1, `macOS-27.2.1-arm64-arm-64bit`. Đây là lượt chạy **macOS**, không ghi là đã chạy trên Windows.
- Lệnh và stdout thực: [evidence/TV5_week1/run_20261129_week1_audit/command_output.txt](../evidence/TV5_week1/run_20261129_week1_audit/command_output.txt).
- Manifest môi trường, input/script SHA-256: [summary.json](../evidence/TV5_week1/run_20261129_week1_audit/summary.json).

```sh
.qa/tv5_week1_venv/bin/python tests/tv5_source_audit.py \
  --raw Group13_HR_Management_Dataset --run-id run_20261129_week1_audit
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
| employment_202503_v4.parquet | 2.289.192 | 64 | 0 | Khớp |
| employment_202504_v4.parquet | 2.271.969 | 64 | 0 | Khớp |
| employment_202505_v4.parquet | 2.255.056 | 64 | 0 | Khớp |
| employment_202506_v4.parquet | 2.241.780 | 64 | 0 | Khớp |
| accessions_202503_v5.parquet | 4.862 | 68 | 53 | Khớp |
| accessions_202504_v5.parquet | 7.153 | 68 | 43 | Khớp |
| accessions_202505_v5.parquet | 8.813 | 68 | 53 | Khớp |
| accessions_202506_v5.parquet | 9.954 | 68 | 120 | Khớp |
| separations_202503_v5.parquet | 22.061 | 69 | 63 | Khớp |
| separations_202504_v5.parquet | 24.088 | 69 | 61 | Khớp |
| separations_202505_v5.parquet | 26.415 | 69 | 54 | Khớp |
| separations_202506_v5.parquet | 19.947 | 69 | 146 | Khớp |

Toàn bộ 12 file có `count = 1`, không có count sai/NULL/REDACTED và SUM(count) bằng số dòng quét. Mọi chuỗi tháng hợp lệ; 593 event lệch kỳ được giữ trong nguồn. Không sửa/xóa các dòng này.

**6.848/6.848 phép đối chiếu đo nguồn PASS, 0 FAIL.** Có 804 file-field, 201 family-field và 64 mục Dictionary được đo/đối chiếu. Xem [checks.csv](../evidence/TV5_week1/run_20261129_week1_audit/checks.csv); các test source của Q05/Q07/Q09 chỉ là phạm vi nguồn, không bao trùm toàn bộ mô hình/ETL/BI.

## NULL, rỗng và REDACTED — ví dụ trường pay

| Family | Mẫu số | NULL | Rỗng | REDACTED | REDACTED / mẫu số |
|---|---:|---:|---:|---:|---:|
| accessions | 30.782 | 507 | 0 | 11.125 | 36.141251% |
| employment | 9.057.997 | 13.221 | 0 | 4.180.091 | 46.148072% |
| separations | 92.511 | 1.108 | 0 | 30.415 | 32.877171% |

Các trường khác nằm trong [column_profile.csv](../evidence/TV5_week1/run_20261129_week1_audit/column_profile.csv) và [column_quality_aggregated.csv](../evidence/TV5_week1/run_20261129_week1_audit/column_quality_aggregated.csv). Tỷ lệ TV2 làm tròn 4 chữ số được so với tolerance 0,000051 điểm phần trăm; Dictionary 6 chữ số với 0,00000051. Các số đếm nguyên được so chính xác.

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
- [Raw immutability](../evidence/TV5_week1/run_20261129_week1_audit/raw_immutability.csv): SHA-256, size, mtime trước/sau quét đều giữ nguyên cho 12 file.
- Input và script hash ở summary. [Sổ phát hiện](qa_issue_log.csv) giữ giới hạn codebook và quyết định hoãn công bố.

**Trạng thái L5-02: DONE/PASS, TV1 xác nhận ngày 29/11/2026.** Ghi nhận dựa trên [xác nhận trực tiếp](../evidence/TV5_week1/TV1_acceptance_20261129.md); giới hạn miền mã và QA tuần sau giữ nguyên.
