# Bản kỹ thuật dùng chung G5

Một bản dùng chung gồm PBIP D1–D3, dump aggregate PostgreSQL, bảng SQL tham chiếu và bộ kiểm. Bản ZIP được xây từ một commit, ghi SHA của từng tệp, và có thể kiểm lại nguyên trạng ở máy khác.

- **Mở demo hoặc kiểm Power BI trên Windows** theo [hướng dẫn dùng chung](DUNG_CHUNG.md) và [bảng kiểm giao diện](dashboard_checklist.csv).
- **Dựng lại từ 12 Parquet** theo [runbook G3](../../docs/07_runbook.md), với `evidence/TV3_week4/run_acceptance.py`. Script từ chối tên DB đã tồn tại, chạy fixture lỗi, ghi log từng bước, kiểm chạy lại kỳ 05 và restore schema/dump.
- **Kiểm kho đã dựng** dùng `audit_warehouse.py` với config, tên database, đường dẫn 12 Parquet, người chạy và thư mục kết quả. Script dùng snapshot chỉ đọc, kiểm nguồn và lineage, NULL/REDACTED, khóa theo các vai trò tháng và số dòng trước/sau nối Fact–Dimension. Trạng thái codebook dẫn xuất vẫn theo [mapping đã chốt](../../docs/04_source_to_target_mapping.csv).
- **Benchmark** dùng [SQL và hướng dẫn TV3](../../reports/TV3_week4_benchmark.md) trên database benchmark riêng. Giữ timestamp, máy, kết quả đối chiếu, số đo và EXPLAIN của từng lượt.
- **K10** để trong mô hình và kiểm bằng lượt riêng. KPI, chiều và phương án công bố giữ đúng phạm vi đã thống nhất của nhóm.

Checkout commit cần kiểm trong một bản Git có đủ lịch sử, rồi chạy `python handoff/G5_TECHNICAL/build_demo.py --output Nhom13_G5_Technical.zip`. Bộ ZIP gồm PBIP mở trực tiếp và Git bundle cùng commit để dựng lại ETL/kho. Gói dùng chung được kiểm theo dump `3b467c00…`. Nếu đổi dump hoặc PBIP, phải tạo phiên bản khác và đối soát lại, vì actual của phiên bản cũ không dùng để kết luận bản mới.
