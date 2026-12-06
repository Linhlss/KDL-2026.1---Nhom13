# TV3 — kết quả thực hiện tuần 4

**Ngày giao: 06/12/2026.** Theo kế hoạch L3-14/#54, L3-15/#55, L3-16/#56 và chuẩn bị #58. Căn cứ mã `main@27d94e7` và các hash mã/bằng chứng trong [release manifest](../evidence/TV3_week4/review_20261206/release_manifest.json). [Bắt đầu nhận bàn giao](../handoff/TV3_FINAL/README.md).

## L3-14 — SQL và hỗ trợ Power BI

- Mở rộng từ 74 lên **283 ca SQL**: bốn tháng, tổng/cơ quan, category, bộ lọc kết hợp và 104 phép kiểm K10; ba dòng Unknown là SQL_ONLY. Xuất trong một snapshot read-only.
- Mỗi ca có ID ổn định, filter JSON, đơn vị, SQL NULL, data version và provenance. Nhập DAX phân biệt số 0/BLANK, count/ratio/percent; giữ evidence khi nhập một phần và từ chối actual/version không hợp lệ.
- Sửa lỗi giữ phiên bản actual: actual đã STALE không bị nhận lại là PASS sau hai lượt xuất, dù số SQL giống nhau. Regression thực chạy trong DB tạm PASS.
- **30 giá trị từ ảnh MVP cũ của TV4 khớp SQL**, lưu riêng với URL/hash ảnh và phạm vi lịch sử. Chưa có actual D1–D3 mới: 280 ca KPI trong bảng mới tiếp tục PENDING_TV4.
- [Review PR71 và patch ba measure](TV3_week4_TV4_model_review.md): kiểm tám quan hệ, chuẩn bị sửa tháng lịch trước, thiếu một nguồn K08 và grain K10. Patch áp dụng được vào nguồn đã pin; chưa ghi nhận chạy DAX.

## L3-15 — Benchmark thực đo TV3

Lượt giao cuối trên Apple M3 Pro, RAM 18 GiB, PostgreSQL 18.7, DB sandbox riêng. Mỗi biến thể một warm-up + ba phép đo. [Manifest, JSON plan và CSV](week4/benchmark_runs/TV3_20261206_delivery/benchmark_manifest.json) ghi máy, cấu hình, thời điểm, mã và operator thật.

| Phép đo | Trước/Fact, median ms | Sau/Mart, median ms |
| --- | ---: | ---: |
| K01 theo cơ quan | 227,015 | 0,038 |
| Index Separations | 4,586 | 0,909 |
| Index Employment | 176,704 | 156,704 |

B1 EXCEPT hai chiều = 0, B2 giữ nguyên kết quả trước/sau. Index thử nghiệm đã được dọn khỏi DB benchmark; schema bàn giao không đổi. Lượt Employment trên máy TV3 nhanh hơn nhẹ, trong khi lượt TV1 cũ chậm hơn: không khái quát rằng thêm index luôn cải thiện hoặc luôn làm chậm. [Báo cáo và giới hạn](TV3_week4_benchmark.md). TV5 vẫn cần tự đo; refresh Power BI chưa được đo trong lượt SQL này.

## L3-16 — Runbook, sơ đồ và backup

- [Runbook](../docs/07_runbook.md) có môi trường, config, nhận hash, J00–J06, đọc lỗi, rerun, backup/restore, SQL–DAX và lệnh Windows. Có runner cho một lượt từ DB sạch và runner kiểm lại gói hiện có.
- Ba sơ đồ chỉnh sửa được kèm SVG và PNG 200 dpi. Kiểm hiện tại phủ **22 bảng, 21 PK, 33 FK và 88 cột DW/Mart** trong sơ đồ vật lý; có coverage VIEW và các bảng category/K10/label_review.
- Restore lại schema đang phát hành vào DB tạm: khớp relation/cột/default/identity/constraint/index/view. Restore lại đúng dump aggregate: khớp dữ liệu và quan hệ theo khóa nghiệp vụ của đủ **7 bảng**.
- Đã xác minh lại bằng chứng lượt TV3 từ DB sạch ngày 05/12: **12 file, 9.181.290 dòng, J06 84 PASS + 12 DAX PENDING, quality 152/152, rerun May 17/17 không đổi**, Agency Unknown 0. Mọi module ETL thực chạy vẫn khớp hash; bản sao tên ` 2.py` có trong manifest gốc không được coi là module thực thi hoặc đưa vào gói mới.
- TV4/TV5 chưa có lượt tự dựng từ Parquet theo runbook. Restore aggregate và lượt TV3 không thay phạm vi này.

## Đối chiếu hỗ trợ TV2

Đối chiếu [PR68](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/68) với quality của lượt G3 đã được kiểm hash: 9.181.290 dòng; lương NULL 14.836, EMPTY 0, REDACTED 4.221.631; 593 sự kiện khác kỳ; Agency Unknown 0. Khớp các tổng TV2 công bố. Đây là đối chiếu kết quả J02, không nâng danh mục PARTIAL thành VERIFIED và không thay QA TV5.

## Slide và trạng thái bàn giao

Chuẩn bị **8 slide kỹ thuật chỉnh sửa được**, có notes và nguồn số liệu, trong [TV3_FINAL](../handoff/TV3_FINAL/README.md), để TV1 ghép bài chính. SQL/ETL/DDL/dump hiện hành giữ grain/key đã chốt. Các task được giao ở **REVIEW**, chờ reviewer tương ứng xác nhận. Không tự chốt G2/G3/G4 hoặc #54–#58 khi các bằng chứng DAX/QA/người nhận/máy demo còn thiếu.
