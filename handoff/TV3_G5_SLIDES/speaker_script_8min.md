# TV3 — kịch bản mục tiêu 8 phút

Bản ngày 16/12/2026. Đây là thời lượng phân bổ, chưa phải thời gian diễn tập thực đo. Trình chiếu bảy trang đánh dấu ★ theo thứ tự dưới đây; 18 trang còn lại dùng tra cứu và trả lời câu hỏi. Trong PowerPoint có thể tạo Custom Slide Show gồm các trang nội bộ 1, 4, 6, 11, 15, 19, 22. Giữ nguyên toàn bộ 25 trang khi ghép vào bài chung, vị trí 45–69.

| Mốc | Slide | Thời lượng mục tiêu |
|---|---|---|
| 00:00–01:00 | 45 — Từ Parquet đến Power BI | 60 giây |
| 01:00–02:00 | 48 — Một dòng đi từ file vào ODS | 60 giây |
| 02:00–03:00 | 50 — Ba Fact có grain riêng | 60 giây |
| 03:00–04:00 | 55 — Năm Mart phục vụ các câu hỏi BI | 60 giây |
| 04:00–05:15 | 59 — Trình tự ETL và điểm kiểm | 75 giây |
| 05:15–06:15 | 63 — Đối soát trước và sau ETL | 60 giây |
| 06:15–08:00 | 66 — July thêm 2.254.844 bản ghi | 105 giây |

## 00:00–01:00 · Slide 45

Em phụ trách kiến trúc, kho dữ liệu và ETL. Khi người xem chọn tháng trên Power BI, kết quả đi từ tệp OPM qua các lớp có nhiệm vụ riêng. Staging giữ giá trị nguồn. ODS chuẩn hóa kiểu và giữ cờ chất lượng. Fact lưu bản ghi đúng grain, còn Mart tổng hợp trước khi Power BI đọc. Bộ ban đầu có 12 file của bốn kỳ. P1 bổ sung ba file July, đưa phạm vi G5 lên năm kỳ. Điểm cần theo dõi xuyên suốt là cùng dữ liệu, cùng vai trò tháng và có đường truy ngược về nguồn.

Bằng chứng: [g3_pipeline.py](../../etl/g3_pipeline.py) · [03_dw_ddl.sql](../../sql/03_dw_ddl.sql) · [04_create_marts.sql](../../sql/04_create_marts.sql) · [technical_evidence.json](../../reports/TV3_G5_20261216/technical_evidence.json)

## 01:00–02:00 · Slide 48

Ở đây em dùng một bản ghi thật của Employment tháng 04. File được đăng ký với file_id 4, và dòng được chọn có ordinal 26. Cặp khóa này giữ nguyên khi đi từ Staging qua ODS đến Fact. Trường count nguồn là chuỗi một, ODS chuyển thành số nguyên một. Fact gắn tháng snapshot và khóa Agency theo phạm vi tháng. Khi một phép tổng hợp có sai khác, em có thể quay lại đúng file và dòng để kiểm. Ordinal là khóa truy vết kỹ thuật trong file, không phải mã nhân viên dùng xuyên nhiều kỳ.

Bằng chứng: [technical_evidence.json](../../reports/TV3_G5_20261216/technical_evidence.json) · [g2_pipeline.py](../../etl/g2_pipeline.py) · [00_raw_ref_ods_ddl.sql](../../sql/00_raw_ref_ods_ddl.sql) · [03_dw_ddl.sql](../../sql/03_dw_ddl.sql)

## 02:00–03:00 · Slide 50

Ba Fact có cùng đường truy về file nhưng mô tả các đơn vị khác nhau. Employment phục vụ quy mô nhân sự tại một kỳ snapshot. Accessions và Separations lưu các hành động theo kỳ báo cáo và giữ tháng hiệu lực riêng. Vì dữ liệu không có khóa người xuyên file, nhóm không nối các Fact để suy ra lịch sử cá nhân. Cách này cũng giúp tránh nhân bản kết quả khi một cơ quan có nhiều dòng ở các họ. Em aggregate từng Fact theo grain của KPI trước, rồi mới kết hợp kết quả trong Mart.

Bằng chứng: [03_dw_ddl.sql](../../sql/03_dw_ddl.sql) · [04_source_to_target_mapping.csv](../../docs/04_source_to_target_mapping.csv)

## 03:00–04:00 · Slide 55

Mart nối thiết kế kho với câu hỏi trên dashboard. Workforce trả lời quy mô nhân sự theo tháng và cơ quan. Hai bảng flows phục vụ tổng tiếp nhận, rời đi và loại hành động. Coverage công bố đúng phạm vi reference đủ điều kiện. Action timing giữ hai tháng để D4 cho phép đổi góc đọc sự kiện. Nhóm aggregate các Fact riêng rồi kết hợp, tránh phép nối raw làm nhân dòng. Power BI đọc các bảng đã có grain ổn định, còn SQL tham chiếu giúp kiểm lại cùng kỳ và bộ lọc.

Bằng chứng: [04_create_marts.sql](../../sql/04_create_marts.sql) · [09_bus_matrix.md](../../docs/09_bus_matrix.md) · [workforce_monthly.tmdl](../../bi/powerbi/g5/postgresql/workforce_mvp_g3_d1.SemanticModel/definition/tables/workforce_monthly.tmdl)

## 04:00–05:15 · Slide 59

Luồng ETL có các điểm kiểm trước và sau nạp. J00 kiểm nguồn đúng version, hash và schema. J01 nạp Staging bằng COPY, J02 chuẩn hóa trong ODS nhưng vẫn giữ raw text. J03 dựng các khóa chiều, J04 đưa dữ liệu sang Fact đúng grain và giữ Unknown khi thiếu lookup. J05 tạo Mart riêng cho từng câu hỏi. J06 kiểm số dòng và tổng KPI rồi ghi audit. Khi nạp kỳ mới, P1 điều phối đầy đủ ba họ trong một giao dịch. Nhờ vậy lỗi giữa kỳ không để lại kết quả công bố dở. Log kỹ thuật ghi job, thời gian và phiên bản để người nhận chạy lại.

Bằng chứng: [g3_pipeline.py](../../etl/g3_pipeline.py) · [g2_pipeline.py](../../etl/g2_pipeline.py) · [g2_model.py](../../etl/g2_model.py) · [technical_manifest.json](../../evidence/TV3_week5/run_20261213/technical_manifest.json)

## 05:15–06:15 · Slide 63

Bảng này so cùng phạm vi tháng 04 từ nguồn qua Staging, ODS và Fact. Employment có 2.271.969 dòng, Accessions có 7.153 và Separations có 24.088, mỗi tầng giữ đúng số lượng. Khi sang Mart, grain đổi sang nhóm tháng và cơ quan, nên số dòng giảm là có chủ đích. Ví dụ Workforce tháng 04 có 120 nhóm nhưng tổng headcount vẫn bằng 2.271.969. Ngoài count, nhóm kiểm khóa, vai trò tháng và số dòng trước sau JOIN. Các phép kiểm này giúp phân biệt việc aggregate hợp lệ với mất hoặc nhân dữ liệu.

Bằng chứng: [technical_evidence.json](../../reports/TV3_G5_20261216/technical_evidence.json) · [07_file_counts.csv](../../evidence/TV3_week5/run_20261213/baseline/reports/07_file_counts.csv) · [07_reconciliation.csv](../../evidence/TV3_week5/run_20261213/g5/reports/07_reconciliation.csv)

## 06:15–08:00 · Slide 66

P1 là phần mở rộng cập nhật kỳ từ OPM. Em mở hai biên nhận để phân biệt lần nạp đầu và lần chạy lại. Lần đầu đủ ba họ July: 2.224.444 dòng Employment, 7.760 Accessions và 22.640 Separations, tổng 2.254.844. Sau khi commit, dữ liệu lịch sử vẫn giữ nguyên. Khi gọi lại cùng giới hạn July, hệ thống trả NO_NEW_MONTH và không nạp thêm dòng. Tổng 2.254.844 là số bản ghi của ba họ, còn headcount July trên D1 là 2.224.444. D2 đọc hai tổng sự kiện, D4 đọc report month và effective month. Trong buổi diễn tập cần dùng cùng dump và model rồi Refresh, chọn T07 để quan sát kết quả này trên Power BI. Lượt Refresh của máy demo cần TV4 lưu bằng chứng riêng.

Bằng chứng: [g5_manifest.json](../../evidence/TV3_week5/run_20261213/g5/g5_manifest.json) · [opm-20261212T174259-c96e1aea.json](../../evidence/TV3_week5/run_20261213/g5/opm_receipts/opm-20261212T174259-c96e1aea.json) · [opm-20261212T175040-ca81a5a0.json](../../evidence/TV3_week5/run_20261213/g5/opm_receipts/opm-20261212T175040-ca81a5a0.json)

## Tập và bàn giao phần demo

Tập hai lượt thật, ghi thời gian từng đoạn vào rehearsal_actuals.csv. Lượt đầu kiểm luồng giải thích; lượt hai dùng đúng máy, file slide và model dự kiến báo cáo. Nếu vượt 8 phút, rút lời dẫn ở các đoạn, giữ số liệu, grain và giới hạn bằng chứng. Phần thao tác Power BI phối hợp TV4, nằm ngoài 480 giây của lời trình bày TV3 này. Chưa có máy được chọn nên chưa ghi nhận tổng duyệt.

Sau slide 66: chuyển TV4 theo route trang 69; chỉ gọi là demo đã kiểm khi có Refresh và actual T07 cùng phiên bản dump/model. Ghi nhận vào recipient_acceptance.csv, không tự điền PASS thay người nhận.
