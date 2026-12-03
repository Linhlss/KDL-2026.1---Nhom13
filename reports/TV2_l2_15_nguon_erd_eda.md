# L2-15 · Nguồn dữ liệu, ERD và phân tích khám phá

ID chuẩn tracker: **L2-16**; tên file giữ ID của kế hoạch cũ để truy vết. Được nhận cùng bộ slide trong [review PR66](PR66_review_20261202.md#l2-16).

## Nguồn và đơn vị phân tích

Dự án dùng dữ liệu công bố của U.S. Office of Personnel Management (OPM) từ Enterprise Human Resources Integration (EHRI). Employment là snapshot trạng thái cuối tháng. Accessions và Separations là các lượt hành động tiếp nhận và rời công vụ. Baseline gồm tháng 03–06/2025, với bốn file mỗi họ. Inventory lưu phiên bản, schema và SHA-256 của từng file để tái lập. [Dữ liệu OPM](https://data.opm.gov/get-data/data-downloads) · [Inventory](../docs/03_source_inventory.csv) · [Từ điển trường](../docs/03_data_dictionary.csv)

| Họ | Phiên bản | Bản ghi qua bốn kỳ | Đơn vị |
| --- | --- | ---: | --- |
| Employment | v4 | 9.057.997 | Một bản ghi trạng thái trong một snapshot |
| Accessions | v5 | 30.782 | Một lượt tiếp nhận |
| Separations | v5 | 92.511 | Một lượt rời công vụ |
| Tổng | 12 file | 9.181.290 | Tổng số bản ghi lưu trữ |

Không có mã nhân viên để nối các họ hoặc khử trùng người qua nhiều snapshot. Khi báo cáo K01, nhóm đếm trong từng snapshot. Các bản ghi có nội dung giống nhau giữ nguyên vì chưa có căn cứ nghiệp vụ để gộp chúng. [Phân loại dữ liệu](../docs/03_taxonomy.md) · [Quy tắc xử lý dữ liệu](../evidence/TV2_week2/README.md)

## ERD và truy vết

`raw_meta.source_file` ghi họ, tháng báo cáo, phiên bản và checksum. Mỗi dòng của ba họ đi từ Parquet qua Staging và ODS đến đúng một Fact theo khóa kỹ thuật `(file_id, source_row_ordinal)`. `snapshot_yyyymm` áp dụng cho Employment. Với event, `report_month` lấy từ file và `effective_month` lấy từ tháng nghiệp vụ của hành động. [ERD nguồn](../diagrams/04_relational_source_erd.drawio) · [Sơ đồ luồng](../diagrams/03_opm_source_flow.drawio) · [Mapping](../docs/04_source_to_target_mapping.csv)

Tra Agency theo mã gốc và tháng báo cáo. Trường hợp tra không ra một khóa dùng được đi vào Unknown và giữ dòng Fact. Nhãn đã duyệt chỉ cung cấp cách hiển thị trong dự án. Codebook ghi riêng các quan hệ `PARTIAL` và `UNSUPPORTED`. Nhóm lưu bản xuất Duty Stations ngày 29/11/2026 làm hồ sơ nguồn. Việc kiểm hiệu lực của Duty Station theo tháng 03–06/2025 vẫn cần bổ sung bằng chứng. [Bàn giao mô hình](../docs/04_source_model_handoff.md) · [Manifest codebook](../data/reference/verified_codebook_manifest.csv) · [Bản xuất Duty Stations](../data/reference/source/DutyStations_20261129.xlsx)

## Chất lượng dữ liệu và phân bố

EDA kiểm bảy chiều gồm đầy đủ, hợp lệ, nhất quán, duy nhất, toàn vẹn tham chiếu, bất thường và kịp thời. Thống kê tách `NULL`, chuỗi rỗng và `REDACTED`. Tỷ lệ cho mỗi trạng thái bằng số bản ghi thuộc trạng thái chia cho tổng số bản ghi được kiểm trong phạm vi tương ứng. Ở Employment tháng 04, histogram lương dùng **1.217.956 trên 2.271.969** giá trị quan sát được, với độ rộng nhóm 25.000 USD và một nhóm gom từ 300.000 USD. Kết quả chỉ mô tả phần lương quan sát được. [Số liệu chất lượng](05_data_quality.csv) · [Histogram lương](05_charts/pay_histogram.svg)

Trong tháng 04, **24 trong 120 Agency** có số bản ghi lớn nhất chiếm **97,89%** toàn snapshot. Tỷ lệ lấy số bản ghi của 24 Agency chia cho 2.271.969. Mức tập trung này giúp giải thích vì sao biểu đồ nên hiển thị số tuyệt đối cùng tỷ trọng theo cơ quan. [Phân bố mã](05_code_distribution.csv) · [Biểu đồ Pareto](05_charts/agency_pareto.svg)

## Biến động theo tháng và đối chiếu Mart

K01 cộng `count` trong snapshot. K02 lấy K01 tháng đang xét trừ K01 tháng trước. K03 chia K02 cho K01 tháng trước, để trống khi thiếu tháng trước hoặc mẫu số bằng 0. K06 và K07 cộng `count` theo tháng báo cáo của từng họ event. Trên baseline, mỗi `count` bằng 1. [KPI Dictionary](../docs/02_kpi_dictionary.csv) · [Biểu đồ bốn tháng](05_charts/monthly_records.svg)

| Tháng | K01 | K06 | K07 |
| --- | ---: | ---: | ---: |
| 03/2025 | 2.289.192 | 4.862 | 22.061 |
| 04/2025 | 2.271.969 | 7.153 | 24.088 |
| 05/2025 | 2.255.056 | 8.813 | 26.415 |
| 06/2025 | 2.241.780 | 9.954 | 19.947 |

K01 giảm qua bốn snapshot và K06 tăng theo kỳ báo cáo. K07 cao nhất tháng 05. Có 593 event có tháng hiệu lực khác tháng báo cáo. Ví dụ tháng 04, K06 thay đổi từ 7.153 theo kỳ file xuống 7.110 theo tháng hiệu lực. Bốn kỳ chỉ đủ mô tả biến động ngắn hạn. Các số theo kỳ file khớp Mart trong 36 phép đối chiếu. [Đối soát nguồn–Mart](TV2_l2_14_source_mart.md)

## Liên hệ giữa biến phân loại

Dùng Employment tháng 04. Mỗi trục giữ 10 mã có tần suất biên cao nhất, gom phần còn lại vào Other và ghi số dòng bị loại vì thiếu giá trị ở một trong hai trục. Grade dùng cặp Pay Plan + Grade. Cách tính cho bảng chéo gồm `Eij = tổng hàng i × tổng cột j / N`, `χ² = Σ (Oij − Eij)² / Eij` và `V = √[χ² / (N × min(r − 1, c − 1))]`. Cả ba bảng có 11 hàng và 11 cột, nên bậc tự do là 100. [Phương pháp EDA](05_eda_findings.md) · [Ví dụ tính tay](05_categorical_method_example.md)

| Bảng chéo | Dòng dùng | Dòng loại | χ² | Cramér’s V | E nhỏ nhất |
| --- | ---: | ---: | ---: | ---: | ---: |
| Agency × Occupational Series | 2.271.969 | 0 | 1.395.108,20 | 0,2478 | 1.682,74 |
| Occupational Series × Pay Plan/Grade | 2.267.274 | 4.695 | 1.641.894,90 | 0,2691 | 911,79 |
| Agency × Duty Station State | 1.208.824 | 1.063.145 | 578.343,32 | 0,2187 | 1.061,25 |

Bảng Agency × Location dùng trường công bố `duty_station_state`. Có 46,79% số dòng thiếu giá trị hợp lệ ở một trong hai trục, nên kết quả chỉ đại diện cho phần quan sát được. [Bảng chéo địa điểm](05_crosstab_agency_location.csv)

V mô tả mức liên hệ trong snapshot với cách gom nhóm đã chọn. Với cỡ dữ liệu lớn, đọc V cùng bảng chéo và phân bố từng nhóm. Kết quả mô tả quan sát trong baseline và chưa cho phép suy luận quan hệ nhân quả hoặc tính mùa vụ. [Agency × Occupational Series](05_crosstab_agency_occupation.csv) · [Occupational Series × Pay Plan/Grade](05_crosstab_occupation_grade.csv)

## Ba tình huống có số liệu bàn giao TV4

Codex tổng hợp trong review 02/12 từ cùng baseline; TV4 nhận để dựng và kiểm thao tác theo [đặc tả D1–D3](../docs/10_dashboard_specs.md).

| Dashboard | Câu hỏi và thao tác đề xuất | Kết quả SQL/nguồn để đối soát | Giới hạn |
|---|---|---|---|
| D1 quy mô | Chọn snapshot 04/2025, xem K01 và xếp hạng Agency | K01 2.271.969; top 5 VA 471.620, HS 231.406, NV 219.664, AR 219.074, AF 170.447; top 24/120 chiếm 97,89% | Một snapshot; Unknown vẫn giữ trong tổng; chưa có phân tích nghề trong DW |
| D2 luồng | Chọn report month 04/2025, so Accessions/Separations và đối chiếu effective month | Theo report: K06 7.153, K07 24.088, K08 −16.935; theo effective: 7.110/24.027 | Đơn vị lượt; không diễn giải thành thay đổi headcount; category chỉ lọc Mart có category_key |
| D3 thay đổi | Chọn 04 so với 03/2025, lọc agency_code xuyên kỳ | Toàn bộ K02 2.271.969−2.289.192=−17.223; AF 170.447−171.750=−1.303 | So hai snapshot, không nối người; K09 giữ ẩn, không suy luận nguyên nhân từ bốn tháng |

[Số nguồn–Mart](TV2_l2_14_source_mart.csv) và [chi tiết Agency](week3/05_kpi_agency.csv) là expected; thao tác Power BI/DAX cần bằng chứng riêng theo task của TV4/TV5.
