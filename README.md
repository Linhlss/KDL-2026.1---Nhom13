# Federal Workforce Intelligence — Nhóm 13

## Bản chính Power BI G5

Mở [G5 ngoại tuyến](bi/powerbi/g5/offline/Nhom13_G5_Ban_Chinh_N17.pbip) trong Power BI Desktop trên Windows. Clone hoặc giải nén cả repo vào thư mục có đường dẫn ngắn để giữ các thư mục Report và SemanticModel đi cùng tệp PBIP. Bản này dùng dữ liệu tổng hợp từ 03–07/2025. D1 hiển thị quy mô nhân sự cuối tháng và mức tăng giảm so với tháng trước.

Xem [cách mở bản kết nối PostgreSQL và gói bàn giao](handoff/G5_REPORT/README.md).

## Bản kỹ thuật dùng chung G5

[Bắt đầu với PBIP, database, chạy lại ETL và bộ kiểm kỹ thuật](handoff/G5_TECHNICAL/README.md).

## Bàn giao TV3 tuần 4 — 06/12/2026

[Gói tiếp nhận TV3](handoff/TV3_FINAL/README.md) gồm runbook, SQL–DAX 283 ca, benchmark thực đo, sơ đồ 200 dpi, kiểm schema/dump restore và checksum. [Báo cáo thực hiện](reports/TV3_week4_summary.md) phân biệt bằng chứng TV3, 30 giá trị từ ảnh MVP cũ của TV4 và các xác nhận bản D1–D3/QA/người nhận còn chờ. #54–#56 giữ REVIEW; không đổi tổng task DONE hoặc nghiệm thu TV5 trong lần bàn giao này.

## Tiến độ hiện tại — 03/12/2026

**43/92 task DONE/PASS (46,7%)**, tuần 2 **18/22 (81,8%)**. Đã review và chốt **L1-09** về Agency, Occupation và Duty Station: audit/lookup được kiểm lại, giữ PARTIAL và hoãn FK/hierarchy thiếu căn cứ. [Kết luận L1-09](reports/L1_09_review_20261203.md) · [Tracker](Progress_Tracker_DW_BI_Nhom13_5_5_tuan.xlsx) · [Board](docs/00_task_board.md).

Tuần 2 còn **L1-10, L5-04, L5-05, L5-06**. L1-10 vẫn chờ xác nhận G2 đầy đủ. Đợt [PR66 ngày 02/12](reports/PR66_review_20261202.md) đã nhận năm task TV2, TV2 giữ **16/18 DONE**; L2-14 phần nghề và L2-18 còn điều kiện riêng.

**Phần TV5 giữ nguyên.** Review Codex không phải chữ ký hoặc QA độc lập của TV5. L4-06 đã nhận theo ảnh, không chờ PBIX. Public tiếp tục hoãn; Google Sheets/website không đồng bộ trong đợt này.

![Task đã nghiệm thu theo thành viên](diagrams/00_progress_20261203.svg)

## Lịch sử nghiệm thu — 30/11/2026

**30/92 task DONE/PASS (32,6%)**; tuần 1 **20/21**, tuần 2 **10/22**. Đã đưa các bản hoàn thiện KPI v1, mapping v1, audit/ERD/EDA, DDL/ETL/MVP backend và PNG L3-09 khớp draw.io/SQL lên repo. [Biên bản từng task](reports/Week2_acceptance_20261130.md) · [Tracker](Progress_Tracker_DW_BI_Nhom13_5_5_tuan.xlsx) · [Board](docs/00_task_board.md).

Các issue đủ điều kiện được chốt: **#16, #20, #25, #26, #28, #30**. #18 và #29 còn điều kiện nhận bàn giao riêng; #33 giữ REVIEW do sơ đồ logic/PBIX chưa đạt điều kiện nghiệm thu. [Đối chiếu ID](docs/00_issue_tracker_crosswalk.csv). Không tính review này thành chữ ký cá nhân TV5 hoặc nghiệm thu full G2/G3.

![Task đã nghiệm thu theo thành viên](diagrams/00_progress_20261130.svg)

**Public Power BI tiếp tục hoãn đến khi dự án hoàn thiện.** Google Sheets và website đang xuất bản chưa đồng bộ trong lần đưa kết quả lên repo; snapshot dashboard trong repo đã cập nhật theo tracker.

## Lịch sử chốt L1-01 — 30/11/2026

[Review phạm vi và board](reports/L1_01_review_20261130.md): đã cập nhật đúng 12 file/3 Fact/**4 Mart**, thiết kế D1–D3, vai trò, ưu tiên và lịch 39 ngày tương đối; có khung tập trình bày 40 phút. #1 chốt phạm vi/board; thông báo học kỳ, hạn/kênh nộp và mốc lịch thực tế **vẫn chưa xác minh**, tiếp tục tại [#64](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/64).

Tracker repo: **20/92 DONE**, riêng tuần 1 **20/21 DONE**, còn L5-03 hoãn public. Không tự ghi 21/21 hoặc nghiệm thu toàn bộ G3/C01–C11. **Public vẫn hoãn đến khi dự án hoàn thiện**; Google Sheets/website đang xuất bản chưa được ghi là đã đồng bộ trong phiên này.

## Lịch sử TV4 tuần 1 — trước review L1-01 ngày 30/11/2026

[Review chi tiết và các điểm đã chỉnh](reports/TV4_week1_review_20261130.md): L4-01, L4-02, L4-03 DONE/PASS trong phạm vi thử khả năng công bố, thiết kế D1–D3 và bus matrix nháp. #12/#31/#32 được chốt; phần L4-04 tuần 2 chuyển [#63](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/63), vẫn DOING. Ba SVG hiện hành nằm trong đặc tả dashboard; PNG gốc giữ làm lịch sử.

Tracker repo: **19/92 DONE**, riêng tuần 1 **19/21 DONE**; còn L1-01 REVIEW và L5-03 hoãn. **Public tiếp tục hoãn đến khi dự án hoàn thiện; chưa PASS công bố.** Google Sheets và website đang xuất bản chưa được ghi là đã đồng bộ trong phiên này.

## Lịch sử chốt PR #60, #61, #62 — 29/11/2026

[Review chi tiết và bằng chứng](reports/PR_60_61_62_review_20261129.md): cả ba PR đã merge; #8, #50, #51, #53 được chốt theo đúng phạm vi. L2-02 đã bổ sung Duty Stations và được kiểm đạt, tổng tracker **16/92 task DONE (17,4%)**. #52/#54–#56 giữ REVIEW cho các điều kiện TV4/TV5 còn thiếu. Tracker trong repo đã cập nhật; Google Sheets chưa đồng bộ vì phiên này chưa có kết nối.

## Lịch sử review TV5 trước PR #62 — 29/11/2026

[Kết luận từng việc và issue](reports/TV5_status_review_20261129.md): L5-01/L5-02 đã nghiệm thu; L5-04/L5-05 đang làm tiếp sau kiểm prototype/ERD. Hồ sơ kiểm tuần 1 TV2/TV3 có 8/9 task đạt; L2-02 thiếu bản lưu Duty Stations. Tracker đã đồng bộ toàn nhóm, không tính kết quả này thành nghiệm thu full pipeline/SQL–DAX/public.


## TV5 tuần 1 — TV1 đã nghiệm thu

L5-01 và L5-02 đã **DONE/PASS**, người xác nhận **TV1**, ghi nhận ngày 29/11/2026. [Nguồn xác nhận](evidence/TV5_week1/TV1_acceptance_20261129.md), [bàn giao tuần 1](reports/TV5_week1_summary.md), [biểu đồ tiến độ TV5](dashboard_tv5/README.md). L5-03 hoãn công bố; QA DB/ETL/SQL–DAX của các tuần sau giữ trạng thái riêng.


Kho dữ liệu và Business Intelligence cho phân tích quy mô, cơ cấu và biến động nhân sự liên bang Hoa Kỳ. Môn MI4214; năm vai trò; kế hoạch 39 ngày từ ngày khởi động chưa chốt.

**Nền tảng kỹ thuật (cập nhật phạm vi 30/11/2026):** pipeline G2/G3 của TV3 đã có trên `main`, đi qua nhánh tích hợp của TV1 `tv1/g3-integration`. Nhánh này thay thế PR #43 và giữ nguyên commit của TV3.
- **Dữ liệu:** đủ 12 Parquet tháng 03–06/2025 đi qua Staging/ODS → 3 Fact → 4 Mart; tổng 9.181.290 dòng khớp TV2.
- **Kiểm tra:** J06 đối soát theo file, kiểm chất lượng trực tiếp từ Parquet, chạy lại tháng May cho dữ liệu không đổi.
- **Lỗi Unknown đã sửa:** 7 cơ quan (Bộ Tài chính, Bộ Nội vụ, NASA, HUD…) trước đây bị đưa vào Unknown. Nay pipeline dùng kết quả duyệt nhãn của TV2, nên Agency Unknown của bốn kỳ bằng 0.
- **Bàn giao cho TV4:** [dump G3 mới (aggregate, bốn kỳ, SHA-256 `3b467c00…`)](handoff/TV3_G3/README.md) để dựng dashboard. Dump có thêm Mart category cho D2 và Mart K10 (DQ coverage).
- **Nhánh của TV2 đã gộp:** `codex/g2-alignment` (quy tắc trạng thái tra mã, audit K10).
- **Benchmark L3-15:** [báo cáo](reports/TV3_week4_benchmark.md). Mart nhanh hơn Fact khoảng 6.400 lần, kết quả trùng khớp.
- **Chi tiết:** [báo cáo tuần 3](reports/TV3_week3_summary.md), [runbook G3](docs/TV3_week3_runbook.md) và [giải trình các sửa đổi của TV1](docs/TV1_giai_trinh_tich_hop_G3.md).
- **Trạng thái nghiệm thu:** nhóm Dimension/bus matrix nháp đã được nhận ở L4-03; catalog/SCD đã nhận tài liệu tại #63, ba chiều mở rộng tiếp tục hoãn. SQL–DAX và QA độc lập vẫn chờ TV4/TV5; chưa có nghiệm thu G3 DONE/PASS.

Lịch sử G2: pipeline ba nguồn tháng 04/2025 với K01/K06/K07 = 2.271.969 / 7.153 / 24.088, xem [báo cáo tuần 2](reports/TV3_week2_summary.md). Tiêu chuẩn cổng theo [Kế hoạch thực thi](Ke_hoach_thuc_thi_TV2_TV3_phoi_hop_TV4_TV5_Nhom13.md).

## Bắt đầu ở đâu?

- **G3 tuần 3:** đọc [runbook đầy đủ](docs/TV3_week3_runbook.md), [catalog/mô hình và phạm vi](docs/TV3_g3_model_review.md) và [sơ đồ G3](diagrams/10_g3_full_pipeline.svg). Reviewer ghi vào `.qa/TV5_G3/<run>`; CSV G2 được giữ nguyên, CSV G3 ở `reports/week3/`.
- **TV4 tuần 3:** nhận [dump G3 đủ bốn kỳ, SHA-256 và lệnh restore](handoff/TV3_G3/README.md), restore trên Windows, đối soát SQL–DAX và phản hồi PBIX/bus matrix/catalog.
- **TV5:** dùng [hướng dẫn replay PowerShell](handoff/TV3_G2/TV5_REPLAY.md), database QA riêng và `--report-dir .qa/TV5_G2/<run>/reports`. Thư mục `.qa/` được Git bỏ qua; lưu actual/kết luận độc lập tại đây.
- **Mọi thành viên:** xem [board hiện hành](docs/00_task_board.md); [thứ tự giao việc từ 18/11](docs/00_next_steps_by_member.md) là lịch sử. Tạo nhánh mới từ `main` khi nhận việc tiếp.
- **TV2:** đọc [TV2 bắt đầu từ đây](docs/00_handoff_tv1_tv2.md), sau đó nhận năm task L2-01–L2-05.
- **TV4 và TV5:** đọc [yêu cầu dashboard D1–D3 và số cần đối soát](docs/02_requirements.md).
- **Cả nhóm:** đọc [bài toán và dòng công việc](docs/01_business_scope.md), [phạm vi đã chọn](docs/00_scope_decisions.md) và [bảng công việc tuần 1](docs/00_task_board.md).
- **Reviewer:** [đối chiếu yêu cầu thầy](docs/00_course_requirements.md), [mapping A01–A10](docs/01_touchpoint_mapping.csv), [KPI v1](docs/02_kpi_dictionary.csv) và [lưu ý kỳ đo](docs/02_kpi_draft_notes.md).

![Đóng góp của từng thành viên](diagrams/00_team_river.svg)

## Nhóm sẽ trả lời ba câu hỏi

| Dashboard mục tiêu | Câu hỏi | Nguồn |
|---|---|---|
| D1 — Workforce Overview | Kỳ đang chọn có bao nhiêu người, cơ cấu thế nào? | Employment snapshot |
| D2 — Personnel Flows | Có bao nhiêu lượt tiếp nhận/rời cơ quan theo kỳ báo cáo và loại hành động? | Accessions/Separations |
| D3 — Workforce Changes | Nhóm nào đóng góp vào mức tăng/giảm quy mô giữa hai kỳ? | So sánh hai snapshot |

Ví dụ tháng 04/2025: headcount 2.271.969, giảm 17.223 so với tháng 03; 7.153 lượt Accessions và 24.088 lượt Separations, chênh −16.935 lượt. Nhánh G3 có đủ bốn kỳ để tính SQL MoM theo [SQL KPI](sql/07_g3_kpi.sql); kết quả DAX tiếp tục chờ TV4/TV5 kiểm cùng bộ lọc. Thay đổi headcount và chênh lệch lượt hành động là hai phép đo khác nhau.

## Nguồn và mô hình đã chọn

Giữ 12 Parquet tháng 03–06/2025, khoảng 301,5 MB, 9.181.290 bản ghi qua các kỳ; không phải số người duy nhất. Employment v4 gồm 9.057.997 bản ghi, Accessions v5 gồm 30.782, Separations v5 gồm 92.511. [Cách nhận dữ liệu và giữ baseline](data/README.md).

**ERD mô hình nguồn quan hệ tái cấu trúc — phương án được giảng viên chấp thuận cho mục ERD OLTP**, theo xác nhận của trưởng nhóm được ghi nhận ngày 11/11/2026. [Ghi nhận R01](evidence/TV1_week1/R01_confirmation.md) chưa có ảnh gốc. Không gọi đây là database OLTP gốc của OPM; TV2–TV3 vẫn phải kiểm khóa và quan hệ. Chưa có C04 nghiệm thu.

Luồng mục tiêu: **Raw → Staging/ODS → DW (3 Fact + Dimension) → ít nhất 2 Mart → 3 dashboard Power BI**, với Python/PostgreSQL và kiểm thử suốt quá trình. Không tạo employee_id, không nối lịch sử cá nhân, không cộng snapshot thành người duy nhất, không biến REDACTED thành 0.

**Mở rộng đã chốt:** tự phát hiện/nạp kỳ mới và kiểm chất lượng sau MVP. **Chỉ dự kiến:** phân tích chênh tháng báo cáo–hiệu lực. Không cần tải thêm nhiều năm cho demo cập nhật: có thể nạp 03–05 trước rồi nhận 06 đã có. [OPM API](https://data.opm.gov/get-data/api-access) cung cấp cơ sở cho phần cập nhật; chức năng này chưa được triển khai.

## Phân công và lộ trình

| Vai trò | Đóng góp chính |
|---|---|
| TV1 | Câu hỏi, phạm vi, KPI, điều phối và biên tập |
| TV2 | Hiểu nguồn, dictionary, mã/khóa, ERD, EDA |
| TV3 | Database, ETL, Fact/Mart, log và tái chạy |
| TV4 | Mô hình phân tích, DAX, dashboard và thử công bố |
| TV5 | Kiểm độc lập từ tuần đầu, đối soát, benchmark và tích hợp |

Ngày 1–7: phạm vi/nguồn/môi trường; 8–14: thiết kế và bản chạy 3 nguồn → 1 KPI; 15–21: đủ 12 file/3 Fact/2 Mart; 22–28: ba dashboard; 29–35: sửa lỗi, benchmark, công bố và báo cáo; 36–39: tổng duyệt/đóng gói.

## Tài liệu điều phối

- [Đề cương V3](De_cuong_DW_BI_Nhom13_5_5_tuan_V3.md)
- [Phân công V3](Phan_cong_DW_BI_Nhom13_5_5_tuan_V3.md)
- [Kế hoạch thực thi và nghiệm thu G2 (TV2/TV3 phối hợp TV4/TV5)](Ke_hoach_thuc_thi_TV2_TV3_phoi_hop_TV4_TV5_Nhom13.md)
- [Việc tiếp theo theo thứ tự](docs/00_next_steps_by_member.md)
- [Tracker triển khai](Progress_Tracker_DW_BI_Nhom13_5_5_tuan.xlsx)
- [Đối chiếu ID tracker và phân công](docs/00_task_id_crosswalk.csv)
- [Sơ đồ chỉnh sửa được và bản xem GitHub](diagrams/README.md)

Đầu vào TV2 đã có tại `docs/03_*`, `docs/04_*`, `data/reference/*` và `evidence/TV2_week2/`; hồ sơ profiling tuần 1 nằm ở `evidence/TV2_week1/`. Raw Parquet, file tạm Office, secrets và DB dump cục bộ không commit. Hai ngoại lệ đúng đường dẫn cho dump tổng hợp đã kiểm: [G2 tháng 04](handoff/TV3_G2/workforce_g2.dump) và [G3 đủ bốn kỳ](handoff/TV3_G3/workforce_g3.dump), kèm checksum để TV4 nhận qua Git. Tên thành viên và ngày bắt đầu vẫn để nhóm điền; repo chưa gán tài khoản GitHub cho TV2–TV5.
