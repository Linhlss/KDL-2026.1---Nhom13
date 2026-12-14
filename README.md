# Federal Workforce Intelligence · Nhóm 13

**[Mở dashboard G5 tương tác](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/)** · Link chính, mở được không cần đăng nhập.

Dự án môn MI4214 xây dựng kho dữ liệu và báo cáo phân tích nhân sự liên bang Hoa Kỳ từ OPM EHRI. Bản G5 dùng dữ liệu tổng hợp từ tháng 03 đến 07/2025.

**[Template A và kế hoạch 110 slide bảo vệ](handoff/G5_SLIDES/README.md)** · File PowerPoint chỉnh sửa được và phạm vi slide của từng thành viên.

## Dashboard G5

| Trang | Câu hỏi phân tích |
| --- | --- |
| D1 · Tổng quan | Quy mô nhân sự biến động thế nào theo tháng và tập trung ở bang, cơ quan nào? |
| D2 · Luồng nhân sự | Cơ quan nào có nhiều lượt tiếp nhận, rời đi và loại hành động nào tạo ra chênh lệch? |
| D3 · Biến động | Cơ quan nào biến động mạnh về số người hoặc tỷ lệ? Chọn một cơ quan để mở trang Chi tiết cơ quan. |
| D4 · Lệch kỳ | Có bao nhiêu lượt có tháng báo cáo khác tháng hiệu lực? |

D1 trình bày quy mô cuối tháng bằng đường và mức tăng giảm so với tháng trước bằng cột. Khi chọn T07, D1 hiện **2.224.444 người**, giảm **17.336 người (−0,77%)** so với tháng 06. Bản đồ theo bang có dữ liệu đến tháng 06/2025.

Bản web có lọc chéo, tooltip cơ quan, tooltip luồng nhân sự và đường mở Chi tiết cơ quan từ D3. [Xem bản ảnh và PDF](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/ban-anh.html) · [Mã nguồn web trong repo](bi/web/g5/).

## Mở trong Power BI Desktop

- [PBIP ngoại tuyến](bi/powerbi/g5/offline/Nhom13_G5_Ban_Chinh_N17.pbip) dùng dữ liệu tổng hợp đi cùng mô hình.
- [PBIP kết nối PostgreSQL](bi/powerbi/g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip) dùng database `workforce_g5_extensions`. [Hướng dẫn khôi phục dump, Refresh và kiểm tra báo cáo](handoff/G5_REPORT/README.md).

Clone hoặc giải nén toàn bộ repo vào đường dẫn ngắn trên Windows để các thư mục Report và SemanticModel đi cùng tệp PBIP. Sau lần mở đầu, chọn **Refresh** nếu Power BI báo còn bảng chưa nạp dữ liệu.

## Kho dữ liệu và hai phần mở rộng

Luồng triển khai đi từ Parquet qua Staging/ODS, kho PostgreSQL, Mart rồi tới Power BI. Bộ dữ liệu gốc gồm 12 Parquet từ tháng 03 đến 06/2025, khoảng 301,5 MB và 9.181.290 bản ghi qua các kỳ. Dữ liệu thô được tải riêng theo [hướng dẫn nhận dữ liệu](data/README.md).

- **P1 · Nạp kỳ mới.** Pipeline phát hiện kỳ từ OPM, kiểm ba họ dữ liệu và nạp tháng 07/2025. Lần chạy lại đã đối soát thêm 0 dòng.
- **P2 · Đối chiếu kỳ.** D4 phân tích chênh lệch tháng báo cáo và tháng hiệu lực. Với kỳ báo cáo tháng 07/2025, có 132 lượt mang kỳ hiệu lực tháng 07/2023.

[Runbook kho dữ liệu](docs/07_runbook.md) · [Runbook của P1 và P2](docs/12_g5_mo_rong.md) · [Minh chứng G5](handoff/G5_REPORT/README.md) · [Hồ sơ kỹ thuật và bộ kiểm](handoff/G5_TECHNICAL/README.md).

## Tài liệu dự án

- [Đối chiếu yêu cầu của giảng viên](docs/00_course_requirements.md) · [Phạm vi nghiệp vụ](docs/01_business_scope.md) · [Yêu cầu phân tích](docs/02_requirements.md) · [Từ điển KPI](docs/02_kpi_dictionary.csv).
- [Kiểm kê nguồn](docs/03_source_inventory.csv) · [Từ điển dữ liệu](docs/03_data_dictionary.csv) · [Ánh xạ nguồn vào kho](docs/04_source_to_target_mapping.csv) · [Danh mục dimension](docs/08_dimension_catalog.csv) · [Sơ đồ](diagrams/README.md).
- [Báo cáo và minh chứng](reports/) · [Bộ kiểm](tests/) · [Bảng công việc](docs/00_task_board.md) · [Tracker nhóm](Progress_Tracker_DW_BI_Nhom13_5_5_tuan.xlsx).
- [Đề cương](De_cuong_DW_BI_Nhom13_5_5_tuan_V3.md) · [Phân công](Phan_cong_DW_BI_Nhom13_5_5_tuan_V3.md) · [Lịch sử các đợt bàn giao](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/f51de317b79beba69e69f9b382eb6c5b340c3848/README.md).
