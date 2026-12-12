# Sơ đồ nghiệp vụ

**G5/tuần 5:** xem [ba sơ đồ TV3 cập nhật](TV3_week5_README.md), gồm kiến trúc, ETL và mô hình vật lý theo catalog đã dựng lại. Các hình cũ bên dưới giữ phạm vi phiên bản được ghi trong từng hình.

Các sơ đồ mô tả thiết kế nhóm sẽ triển khai, chưa khẳng định hệ thống đã chạy. SVG xem trực tiếp trên GitHub; mở draw.io bằng diagrams.net để chỉnh sửa.

| Nội dung | Bản xem | Bản chỉnh sửa |
|---|---|---|
| Dòng đóng góp của các thành viên | [SVG](00_team_river.svg) | [draw.io](00_team_river.drawio) |
| Quy trình snapshot | [SVG](01_business_process_snapshot.svg) | [draw.io — trang 1](01_business_process.drawio) |
| Quy trình hành động nhân sự | [SVG](01_business_process_events.svg) | [draw.io — trang 2](01_business_process.drawio) |
| Cây nghiệp vụ A01–A10 | [SVG](01_business_tree.svg) | [draw.io](01_business_tree.drawio) |

Các bảng nguồn, ERD nguồn, DW và kiến trúc vật lý do TV2–TV4 xây tiếp; những hình nghiệp vụ này không thay chúng.

## Sơ đồ thực thi TV3

| Phạm vi | Bản xem | Bản chỉnh sửa |
| --- | --- | --- |
| G3: kiến trúc/ETL đủ bốn kỳ, audit và rerun May | [SVG](10_g3_full_pipeline.svg) | [draw.io](10_g3_full_pipeline.drawio) |
| G2: architecture MVP tháng 04 | [PNG](06_architecture_components.png) | [draw.io](06_architecture_components.drawio) |
| G2: checkpoint từng file | [PNG](06_etl_data_flow.png) | [draw.io](06_etl_data_flow.drawio) |
| G3 physical: 3 Fact / 3 Dimension / 4 Mart, đối chiếu 30/11/2026 | [PNG](09_dw_physical_overall.png) | [draw.io](09_dw_physical_overall.drawio) |

Bản physical được kiểm riêng ngày 30/11/2026 đã đồng bộ draw.io/PNG theo SQL ad9595c, có nhúng XML và đối chiếu SHA-256. Hai bộ architecture/ETL G2 giữ nguyên phạm vi lịch sử; không dùng số Mart G2 để mô tả hệ thống G3. [Biên bản L3-09](../reports/L3_09_review_20261130.md) ghi phạm vi và cách kiểm. L3-09 không thay nghiệm thu catalog/SCD, SQL–DAX hoặc chữ ký cá nhân TV5. [Runbook G3](../docs/TV3_week3_runbook.md) tiếp tục dùng để chạy hệ thống; public vẫn hoãn.
