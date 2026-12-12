# Bàn giao kỹ thuật TV3 — tuần 4

**Bản mới cho G5/tuần 5:** xem [TV3_WEEK5](../TV3_WEEK5/README.md) với 15 file, P1 July, 5 Mart, report C06–C07 và 8 slide cập nhật. Nội dung dưới đây giữ phạm vi lịch sử tuần 4.

**Cập nhật 06/12/2026.** Phạm vi L3-14/#54, L3-15/#55, L3-16/#56 và chuẩn bị slide #58. Sản phẩm TV3 đã được kiểm kỹ thuật; nghiệm thu SQL–DAX bản D1–D3 mới, benchmark TV5 và lượt người nhận tự dựng vẫn cần kết quả của đúng người chạy.

## Bắt đầu ở đâu

1. Đọc [runbook G3](../../docs/07_runbook.md), tạo config cục bộ từ `.env.example`, nhận đủ 12 Parquet theo inventory.
2. Dựng từ DB sạch bằng `run_acceptance.py` theo runbook. Dùng operator/máy thực tế; lưu log của từng lượt vào thư mục mới.
3. Nếu nhận đầu vào Power BI, restore [aggregate G3](../TV3_G3/README.md), rồi đối soát cùng kỳ/cơ quan/category với bảng SQL.
4. TV4/TV5 điền actual và metadata vào bản sao template, chạy công cụ đối soát; giữ PENDING cho ca chưa chạy.

## Danh mục sản phẩm

| Sản phẩm | Đường dẫn | Phạm vi |
| --- | --- | --- |
| SQL cho dashboard | [SQL08](../../sql/08_dashboard_reference.sql) | 9 khối; tổng/cơ quan/category/kết hợp/K10/Unknown |
| Bảng đối soát mới | [SQL–DAX](../../reports/week4/sql_dax_reference.csv), [template](../../reports/week4/sql_dax_actuals_template.csv) | 283 dòng, gồm 280 ca KPI chờ actual bản mới và 3 SQL_ONLY |
| Đối chiếu ảnh MVP đã có | [30 ca](../../reports/week4/historical_tv4_mvp/comparison.csv), [nguồn ảnh](../../reports/week4/historical_tv4_mvp/manifest.json) | Chỉ ảnh TV4 tại commit `a9f1b787`; không thay kiểm D1–D3 mới |
| Review hỗ trợ TV4 | [Nhận xét model](../../reports/TV3_week4_TV4_model_review.md), [patch 3 measure](tv4_dax_boundary_fixes.patch) | 8 quan hệ khớp; patch áp dụng được vào PR71, DAX runtime còn chờ TV4 |
| Benchmark thực đo TV3 | [Lượt giao cuối](../../reports/week4/benchmark_runs/TV3_20261206_delivery/benchmark_manifest.json), [báo cáo](../../reports/TV3_week4_benchmark.md) | 1 warm-up + 3 đo/biến thể, DB sandbox riêng; giữ các lượt cũ |
| Schema và aggregate | [Schema SQL](../TV3_schema/README.md), [dump G3](../TV3_G3/README.md) | Schema-only: 22 bảng + 1 VIEW; dump aggregate: 3 Dim + 4 Mart |
| Sơ đồ | [Architecture](../../diagrams/06_architecture_components.drawio), [ETL](../../diagrams/06_etl_data_flow.drawio), [DW vật lý](../../diagrams/09_dw_physical_overall.drawio) | Draw.io chỉnh sửa được, SVG chữ native, PNG 200 dpi |
| Replay G3 | [Log full từ DB sạch](../../evidence/TV3_week4/run_20261205/acceptance_manifest.json) | 12 file, quality, May rerun, SQL08, dump/schema restore |
| Kiểm giao cuối | [Release manifest](../../evidence/TV3_week4/review_20261206/release_manifest.json) | Kiểm code/hash/log, số liệu DB hiện tại, sơ đồ, restore, SQL và benchmark |
| Hash gói giao | [Artifact manifest](artifact_manifest.json) | SHA-256 của thành phẩm được liệt kê; giữ riêng config/raw/full dump |

## Lệnh kiểm lại gói TV3

Sau khi có một DB G3 đầy đủ và DB benchmark riêng đã chuẩn bị theo runbook:

```sh
.venv/bin/python -u evidence/TV3_week4/run_release_checks.py \
  --config configs/.env.g3.local --database <DB-G3-full> \
  --benchmark-database <DB-benchmark-rieng> \
  --benchmark-output .qa/TV3/benchmark-new \
  --output .qa/TV3/release-new
```

Lệnh kiểm dùng DB G3 hiện có; để chứng minh từ DB sạch phải dùng `run_acceptance.py`. Trên Windows dùng `.\.venv\Scripts\python.exe` và kiểm `$LASTEXITCODE`. Runner chỉ thử index trên DB sandbox có marker, không thay đổi schema DB bàn giao.

## Các xác nhận còn mở

| Issue | TV3 đã giao | Kết quả còn cần |
| --- | --- | --- |
| #54, #39, #70 | SQL, template, kiểm version/BLANK/đơn vị, 30 ca ảnh MVP cũ và patch hỗ trợ | TV4 actual bản D1–D3 mới; TV5 tự đối soát mọi KPI/ca tương tác thuộc phạm vi |
| #55 | SQL, DB/cách dựng, lượt TV3 và giải thích plan | TV5 tự đo trên máy mình, có log/cấu hình/median riêng |
| #56 | Runbook/sơ đồ/backup, full replay TV3 và kiểm restore | TV4 hoặc TV5 tự làm theo runbook từ Parquet tới dump |
| #57 | Mã, bằng chứng và quy trình chạy demo | TV1 chốt máy/version, TV4 đo refresh và TV5 nghiệm thu |

Ngày 06/12 người dùng xác nhận chưa có thêm các bằng chứng TV4/TV5 trên. Giữ task ở REVIEW; không ký nhận hoặc đổi thành DONE/PASS thay thành viên khác. Public và các chiều đã hoãn tiếp tục theo quyết định nhóm.
