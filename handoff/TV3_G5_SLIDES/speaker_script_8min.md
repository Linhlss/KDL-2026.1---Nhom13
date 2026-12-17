# TV3 — kịch bản mục tiêu 8 phút

Bản sửa theo review TV1 ngày 17/12/2026. Đây là thời lượng phân bổ, chưa phải thời gian diễn tập thực đo. Trình chiếu bảy trang đánh dấu ★ theo thứ tự dưới đây; 18 trang còn lại dùng tra cứu và trả lời câu hỏi. Trong PowerPoint có thể tạo Custom Slide Show gồm các trang nội bộ 1, 4, 6, 11, 15, 19, 22. Giữ nguyên toàn bộ 25 trang khi ghép vào bài chung, vị trí 45–69.

| Mốc | Slide | Thời lượng mục tiêu |
|---|---|---|
| 00:00–01:00 | 45 — Từ Parquet đến Power BI | 60 giây |
| 01:00–02:00 | 48 — Một dòng Employment từ nguồn đến Fact | 60 giây |
| 02:00–03:00 | 50 — Ba Fact có grain riêng | 60 giây |
| 03:00–04:00 | 55 — Năm Mart phục vụ các câu hỏi BI | 60 giây |
| 04:00–05:15 | 59 — Trình tự ETL và điểm kiểm | 75 giây |
| 05:15–06:15 | 63 — Đối soát trước và sau ETL | 60 giây |
| 06:15–08:00 | 66 — Tháng 07 thêm 2.254.844 bản ghi | 105 giây |

## 00:00–01:00 · Slide 45

Em dùng K01 của AF tháng 04 để theo một đường dữ liệu. Employment đi qua Staging giữ raw text và ODS chuyển kiểu. Fact Employment giữ snapshot và khóa dòng. Mart Workforce tổng hợp theo tháng và cơ quan, rồi D1 đọc headcount 170.447. Cặp file_id và source_row_ordinal chỉ giữ từ Staging qua ODS đến Fact. Khi tới Mart, khóa là grain tổng hợp. Bộ G5 có 12 file ban đầu và ba file bổ sung tháng 07/2025.

Bằng chứng: [g3_pipeline.py](../../etl/g3_pipeline.py) · [03_dw_ddl.sql](../../sql/03_dw_ddl.sql) · [04_create_marts.sql](../../sql/04_create_marts.sql) · [technical_evidence.json](../../reports/TV3_G5_20261216/technical_evidence.json)

## 01:00–02:00 · Slide 48

Ở đây em dùng một bản ghi thật của Employment tháng 04. File được đăng ký với file_id 4, và dòng được chọn có ordinal 26. Cặp khóa này giữ nguyên khi đi từ Staging qua ODS đến Fact. Trường count nguồn là chuỗi một, ODS chuyển thành số nguyên một. Fact gắn tháng snapshot và khóa Agency theo phạm vi tháng. Khi một phép tổng hợp có sai khác, em có thể quay lại đúng file và dòng để kiểm. Ordinal là khóa truy vết kỹ thuật trong file, không phải mã nhân viên dùng xuyên nhiều kỳ.

Bằng chứng: [technical_evidence.json](../../reports/TV3_G5_20261216/technical_evidence.json) · [g2_pipeline.py](../../etl/g2_pipeline.py) · [00_raw_ref_ods_ddl.sql](../../sql/00_raw_ref_ods_ddl.sql) · [03_dw_ddl.sql](../../sql/03_dw_ddl.sql)

## 02:00–03:00 · Slide 50

Ba Fact có cùng đường truy về file nhưng mô tả các đơn vị khác nhau. Employment phục vụ quy mô nhân sự tại một kỳ snapshot. Accessions và Separations lưu các hành động theo kỳ báo cáo và giữ tháng hiệu lực riêng. Vì dữ liệu không có khóa người xuyên file, nhóm không nối các Fact để suy ra lịch sử cá nhân. Cách này cũng giúp tránh nhân bản kết quả khi một cơ quan có nhiều dòng ở các họ. Em aggregate từng Fact theo grain của KPI trước, rồi mới kết hợp kết quả trong Mart.

Bằng chứng: [03_dw_ddl.sql](../../sql/03_dw_ddl.sql) · [04_source_to_target_mapping.csv](../../docs/04_source_to_target_mapping.csv)

## 03:00–04:00 · Slide 55

Mart nối thiết kế kho với câu hỏi trên dashboard. Workforce trả lời quy mô nhân sự theo tháng và cơ quan. Hai bảng flows phục vụ tổng tiếp nhận, rời đi và loại hành động. Coverage công bố đúng phạm vi reference đủ điều kiện. Action timing giữ hai tháng để D4 cho phép đổi góc đọc sự kiện. Nhóm aggregate các Fact riêng rồi kết hợp, tránh phép nối raw làm nhân dòng. Power BI đọc các bảng đã có grain ổn định, còn SQL tham chiếu giúp kiểm lại cùng kỳ và bộ lọc. Hàng Workforce được tô màu để nối K01 tới D1. K10 chỉ công bố với reference VERIFIED/COMPLETE và mẫu số hợp lệ lớn hơn không. Số benchmark SQL của máy TV3 nằm riêng ở slide 57.

Bằng chứng: [04_create_marts.sql](../../sql/04_create_marts.sql) · [09_bus_matrix.md](../../docs/09_bus_matrix.md) · [workforce_monthly.tmdl](../../bi/powerbi/g5/postgresql/workforce_mvp_g3_d1.SemanticModel/definition/tables/workforce_monthly.tmdl)

## 04:00–05:15 · Slide 59

Baseline đi từ J00 kiểm nguồn, qua J01 Staging và J02 ODS, rồi dựng Dimension, Fact và Mart. J03–J05 được audit thành một lượt dựng mô hình. Khi lượt dựng baseline hoàn tất, J06 đối soát số dòng và KPI. P1 có ranh giới giao dịch riêng: nạp đủ ba họ, dựng Fact/Mart và so tổng Fact–Mart trước commit. Lỗi ở bất kỳ bước nào của kỳ sẽ rollback cả giao dịch. Hai mạch này dùng chung mô hình nhưng khác thời điểm kiểm và commit, như đường đi trên hình.

Bằng chứng: [g3_pipeline.py](../../etl/g3_pipeline.py) · [g2_pipeline.py](../../etl/g2_pipeline.py) · [g2_model.py](../../etl/g2_model.py) · [technical_manifest.json](../../evidence/TV3_week5/run_20261213/technical_manifest.json) · [opm_update.py](../../etl/opm_update.py)

## 05:15–06:15 · Slide 63

Trước hết, em theo dòng Employment AF tháng 04, file 4 dòng 26. Staging giữ count là chuỗi một, ODS chuyển sang số nguyên một, Fact gắn snapshot_month_key 202504. Bảng bên dưới đếm dòng: Employment 2.271.969, Accessions 7.153 và Separations 24.088, mỗi tầng khớp nguồn. Mart đổi grain nên số 120, 94 và 410 là số nhóm tổng hợp. Tổng headcount tháng 04 vẫn là 2.271.969. Như vậy em kiểm cả phép biến đổi trường và số lượng theo đúng phạm vi.

Bằng chứng: [technical_evidence.json](../../reports/TV3_G5_20261216/technical_evidence.json) · [07_file_counts.csv](../../evidence/TV3_week5/run_20261213/baseline/reports/07_file_counts.csv) · [07_reconciliation.csv](../../evidence/TV3_week5/run_20261213/g5/reports/07_reconciliation.csv)

## 06:15–08:00 · Slide 66

Em mở hai liên kết biên nhận ngay dưới bảng. APPLIED xác nhận nạp kỳ 07/2025 với đủ ba họ, tổng 2.254.844 bản ghi. NO_NEW_MONTH xác nhận lượt lặp cùng giới hạn kỳ và thêm không dòng. Hai thời điểm đều hiển thị theo giờ Việt Nam UTC+7. Riêng D1 có headcount 2.224.444 người ở kỳ 07, D2 có 7.760 lượt tiếp nhận và 22.640 lượt rời đi. Đây là kết quả TV3 đã lưu, chưa phải lượt nạp hoặc Refresh trên máy trình chiếu. Nếu máy demo đã có tháng 07, dùng biên nhận nạp đầu này và chỉ chạy lượt lặp sau khi xác nhận đúng môi trường. Sau đó chuyển TV4 Refresh và kiểm T07, D4 theo cùng dump/model.

Bằng chứng: [g5_manifest.json](../../evidence/TV3_week5/run_20261213/g5/g5_manifest.json) · [opm-20261212T174259-c96e1aea.json](../../evidence/TV3_week5/run_20261213/g5/opm_receipts/opm-20261212T174259-c96e1aea.json) · [opm-20261212T175040-ca81a5a0.json](../../evidence/TV3_week5/run_20261213/g5/opm_receipts/opm-20261212T175040-ca81a5a0.json)

## Tập và bàn giao phần demo

Tập hai lượt thật, ghi thời gian từng đoạn vào rehearsal_actuals.csv. Lượt đầu kiểm luồng giải thích; lượt hai dùng đúng máy, file slide và model dự kiến báo cáo. Nếu vượt 8 phút, rút lời dẫn ở các đoạn, giữ số liệu, grain và giới hạn bằng chứng. Phần thao tác Power BI phối hợp TV4, nằm ngoài 480 giây của lời trình bày TV3 này. Nếu TV1 gộp thao tác vào cùng 8 phút, dùng phương án 7 phút 15 giây nói và 45 giây mở biên nhận/chuyển phần, rồi đo lại khi tập. Chưa có máy được chọn nên chưa ghi nhận tổng duyệt.

Sau slide 66: chuyển TV4 theo route trang 69; chỉ gọi là demo đã kiểm khi có Refresh và actual T07 cùng phiên bản dump/model. Ghi nhận vào recipient_acceptance.csv, không tự điền PASS thay người nhận.
