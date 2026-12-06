# Ghi chú trình bày TV3 (khoảng 3–5 phút)

## Slide 1

Notes

Phần này giải thích cách nhóm biến 12 file OPM/EHRI thành kho dữ liệu và Mart phục vụ báo cáo. Tôi tập trung vào grain, vai trò thời gian và bằng chứng chạy lại. Kết quả kỹ thuật TV3 được tách rõ khỏi nghiệm thu Power BI và các xác nhận độc lập còn chờ.

Sources

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/docs/07_runbook.md

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/handoff/TV3_FINAL/README.md


## Slide 2

Notes

Mỗi file giữ filename, version và SHA trong metadata. Cặp file_id và source_row_ordinal đi xuyên các tầng để truy lại bản ghi. J00 chặn nguồn sai trước khi nạp. Staging giữ raw, ODS bổ sung kiểu và cờ chất lượng, sau đó ETL mới xuất bản Fact và Mart.

Sources

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/docs/03_source_inventory.csv

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/etl/g2_pipeline.py

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/diagrams/06_etl_data_flow.drawio


## Slide 3

Notes

Report month lấy từ phạm vi file, còn effective month của sự kiện được giữ riêng. Employment tổng hợp theo snapshot month; K06 và K07 dùng report month. Vì không có khóa người xuyên bốn file snapshot, 9,18 triệu dòng qua các kỳ không phải số người duy nhất. Các sự kiện khác kỳ vẫn tham gia đúng tổng theo vai trò tháng.

Sources

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/sql/03_dw_ddl.sql

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/docs/04_source_to_target_mapping.csv

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/evidence/TV3_week4/run_20261205/reports/09_source_quality.csv


## Slide 4

Notes

Mô hình dùng Dimension theo tháng và cập nhật nhãn Type 1 trong cùng khóa tháng, chưa có SCD2. Agency và Category dùng surrogate key; bảng này ghi khóa nghiệp vụ để làm rõ phạm vi duy nhất. Employment chỉ dùng Month và Agency, còn hai Fact sự kiện dùng thêm Category. Lookup chưa map được giữ key 0 và tiếp tục nằm trong tổng.

Sources

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/docs/08_dimension_policy.md

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/sql/03_dw_ddl.sql

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/sql/04_create_marts.sql

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/diagrams/09_dw_physical_overall.drawio


## Slide 5

Notes

Rerun kiểm lại hash rồi bỏ qua J01/J02 cho ba file May đã nạp. ETL dựng lại mô hình May và so digest có thứ tự trên 17 phạm vi snapshot, gồm định danh nguồn và mọi cột nghiệp vụ Dim/Fact/Mart. Regression cũng cố tình gây lỗi file, COPY và count để kiểm rollback. Mười hai kiểm DAX vẫn chờ người kiểm trên Power BI.

Sources

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/evidence/TV3_week4/run_20261205/acceptance_manifest.json

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/evidence/TV3_week4/run_20261205/reports/TV3_week3_rerun_results.csv

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/evidence/TV3_week4/run_20261205/reports/09_quality_checks.csv


## Slide 6

Notes

Bảng SQL có case_id, phiên bản dữ liệu, filter và đơn vị. Ba mươi giá trị khớp ảnh MVP do TV4 cung cấp, được lưu riêng theo commit ảnh cũ. Bản D1–D3 mới còn 280 ca KPI chờ actual, ba dòng Unknown là SQL_ONLY. Import actual giữ riêng phiên bản DAX, nên actual cũ không trở thành PASS sau khi xuất lại. K04 bỏ lọc agency ở mẫu số. K02 và K03 thiếu tháng trước trả BLANK. K10 chỉ công bố đúng một family và trường VERIFIED/COMPLETE với mẫu số dương.

Sources

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/sql/08_dashboard_reference.sql

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/reports/week4/sql_dax_reference.csv

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/reports/week4/historical_tv4_mvp/manifest.json

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/reports/week4/sql_dax_manifest.json


## Slide 7

Notes

Fact và Mart cho cùng kết quả agency bằng EXCEPT hai chiều. Hai phép đo index cũng giữ nguyên kết quả trước và sau. Trên máy TV3, index Employment nhanh hơn nhẹ; lượt TV1 trước đó chậm hơn, cho thấy kết quả phụ thuộc máy và plan. Mọi index thử nghiệm được xóa khỏi DB benchmark sau đo, không thêm vào schema bàn giao.

Sources

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/reports/week4/benchmark_runs/TV3_20261206_delivery/benchmark_manifest.json

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/reports/week4/benchmark_runs/TV3_20261206_delivery/benchmark_results.csv

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/reports/TV3_week4_benchmark.md


## Slide 8

Notes

Danh mục chỉ rõ dump tổng hợp phục vụ Power BI, schema-only và cách tạo backup đầy đủ. Người nhận có lệnh chạy từ DB sạch và các kết quả kỳ vọng. Phần hiện có đã được TV3 kiểm kỹ thuật; actual DAX, lượt TV5 tự kiểm, máy demo và bản freeze cần các thành viên tương ứng xác nhận. TV1 nhận bộ slide chỉnh sửa được để ghép vào bài chính.

Sources

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/handoff/TV3_FINAL/README.md

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/handoff/TV3_G3/README.md

https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/tv3/week4-delivery/handoff/TV3_schema/README.md
