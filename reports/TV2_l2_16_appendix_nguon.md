# L2-16 · Phụ lục nguồn C03–C05

ID chuẩn tracker: **L2-17**; tên file giữ số của kế hoạch cũ. Phụ lục được khóa theo inventory/checksum và [manifest review PR66](../evidence/TV1_week4/pr66_review_20261202/artifact_manifest.json). Tổng duyệt/kiểm Power BI L2-18 vẫn riêng.

Gói bàn giao của TV2 cho báo cáo và slide Nhóm 13. Phạm vi là **12 Parquet OPM/EHRI, tháng 03–06/2025**. Slide dùng trực tiếp các số liệu trong phụ lục và chương [nguồn dữ liệu, ERD và EDA](TV2_l2_15_nguon_erd_eda.md). [Slide C03–C05](TV2_l2_16_C03_C05.pptx)

## C03 · Nguồn, từ điển và luồng dữ liệu

| Họ | Số file | Phiên bản | Số cột mỗi file | Số bản ghi | Dung lượng byte |
| --- | ---: | --- | ---: | ---: | ---: |
| Employment | 4 | v4 | 64 | 9.057.997 | 296.443.798 |
| Accessions | 4 | v5 | 68 | 30.782 | 1.224.087 |
| Separations | 4 | v5 | 69 | 92.511 | 3.836.910 |
| **Tổng** | **12** | | | **9.181.290** | **301.504.795** |

Dung lượng là **301,5 MB** theo 1 MB = 1.000.000 byte. Tổng dòng là quy mô lưu trữ của ba họ. K01 dùng số bản ghi trong từng snapshot. [Inventory và nguồn mirror](../docs/03_source_inventory.csv) · [Checksum baseline](../data/manifest/sha256.txt) · [Nguồn công bố OPM](https://data.opm.gov/get-data/data-downloads)

| Sản phẩm | Bằng chứng và phạm vi |
| --- | --- |
| Data Dictionary | 64 mục theo họ và trường. Có kiểu nguồn, định nghĩa, ví dụ thật, mẫu số, NULL/rỗng, REDACTED và đích dự kiến. TV5 kiểm 61 định nghĩa OPM và 3 mục `report_month` dẫn xuất. Ví dụ `occupational_series_code = 0301` được lưu dạng chuỗi. [Dictionary](../docs/03_data_dictionary.csv) · [Kiểm định nghĩa](../reports/qa_dictionary_semantics_review.csv) · [Kết luận TV5](TV5_status_review_20261129.md) |
| Taxonomy | Ba họ dữ liệu và hai nhánh Reference, Metadata kỹ thuật. Ví dụ tháng 04 gồm series `0301`, Accessions `AC`, Separations `SC` và pay plan `GS`. [Taxonomy và ví dụ](../docs/03_taxonomy.md) |
| Sơ đồ luồng | Cơ quan liên bang gửi hồ sơ EHRI. OPM xử lý, công bố FWD. Nhóm giữ tệp Parquet phiên bản cố định và kiểm checksum trước khi nạp. Mũi tên trên sơ đồ ghi loại dữ liệu được chuyển. [Sơ đồ draw.io](../diagrams/03_opm_source_flow.drawio) · [Mô tả EHRI của OPM](https://data.opm.gov/resources/data-sources) |
| Danh mục tham chiếu | Manifest ghi URL, ngày lấy và phạm vi. Bản xuất Duty Stations 29/11/2026 gồm 43.161 dòng US và 4.642 dòng Other. Bản này là danh mục tại ngày lấy. [Manifest nguồn](../data/reference/reference_manifest.csv) · [Bản xuất gốc](../data/reference/source/DutyStations_20261129.xlsx) |

## C04 · ERD nguồn, khóa và dữ liệu tham chiếu

ERD là mô hình quan hệ tái cấu trúc từ ba họ dữ liệu công bố. TV1 ghi nhận giảng viên đồng ý phương án R01. Nguồn công khai thiếu định danh nhân viên để nối lịch sử cá nhân giữa các họ. [ERD nguồn v1](../diagrams/04_relational_source_erd.drawio) · [Xác nhận R01](../evidence/TV1_week1/R01_confirmation.md)

| Phạm vi | Bằng chứng và quyết định |
| --- | --- |
| Khóa kỹ thuật | PK `file_id` ở `raw_meta.source_file`. Mỗi bảng ODS dùng PK `(file_id, source_row_ordinal)` và FK `file_id`. Fact kế thừa cặp truy vết. J06 cho 0 sai biệt ODS–Fact trên 12 file. [DDL ODS](../sql/00_raw_ref_ods_ddl.sql) · [J06](week3/07_reconciliation.csv) |
| Mapping sang DW | `report_month` lấy từ tên file, `snapshot_yyyymm` dành cho Employment, `effective_month` dành cho event. Mã Agency và category dùng đúng phạm vi tháng và họ. [Mapping](../docs/04_source_to_target_mapping.csv) · [Đối chiếu DDL](../docs/04_g2_ddl_review.md) |
| Agency và Action Category | Tra được mã theo dữ liệu quan sát. Miền mã đầy đủ theo lịch sử giữ `PARTIAL`. 28 khóa Agency–tháng dùng nhãn `REVIEWED_TV2`. [Nguồn và quy tắc tra](../data/reference/README.md) |
| Subelement | Đã kiểm danh mục Current/Past theo ngày cuối kỳ. Có 1.339 dòng `HU**` thiếu khóa EHRI hoạt động. Giữ ngoại lệ và `PARTIAL` ở cấp quan hệ. `AF4F` và `ARE1` giữ `HOLD_ORG_SCOPE` trong cả bốn tháng. [Audit khóa](../docs/04_relationship_audit.csv) · [Bảng duyệt 131 khóa–tháng](../evidence/TV2_week2/ehri_label_review_131.csv) |
| Các miền còn thiếu căn cứ | Department, Occupation, Duty Station và Pay Plan giữ `PARTIAL`. Grade cần ngữ cảnh Pay Plan và chưa có FK riêng. [Manifest kiểm chứng](../data/reference/verified_codebook_manifest.csv) |
| Phạm vi K10 chính thức | Tử số đếm dòng khớp đúng một khóa tham chiếu chính thức. Mẫu số loại NULL, rỗng sau TRIM và REDACTED. Tỷ lệ để trống khi thiếu xác minh theo kỳ hoặc mẫu số bằng 0. [KPI Dictionary](../docs/02_kpi_dictionary.csv) · [Xác nhận tại issue #53](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/53#issuecomment-7257576403) |

## C05 · Khám phá dữ liệu và bằng chứng tính toán

- **Chất lượng.** Kiểm bảy chiều gồm đầy đủ, hợp lệ, nhất quán, duy nhất, toàn vẹn tham chiếu, bất thường và kịp thời. Kiểm trước/sau giữ đủ **9.181.290 dòng**. Có **423** giá trị `agency_subelement_code` chỉ chứa dấu cách trong Employment 03/2025. Có **593 event lệch tháng**, gồm 269 Accessions và 324 Separations. [Các chiều chất lượng](05_eda_findings.md) · [Kết quả đo](05_data_quality.csv) · [Bảng trước/sau](07_source_quality_to_etl_rules.csv)
- **Phân bố tháng 04.** Nhóm 24/120 Agency lớn nhất có 2.224.030 trên 2.271.969 bản ghi, tương đương **97,89%**. Histogram lương dùng 1.217.956 giá trị quan sát được, bin 25.000 USD và bin cuối từ 300.000 USD. [Phân bố mã](05_code_distribution.csv) · [Pareto](05_charts/agency_pareto.svg) · [Histogram lương](05_charts/pay_histogram.svg)
- **Bảng chéo.** Ba phép đo đều dùng riêng Employment 04/2025. Mỗi trục giữ 10 nhóm phổ biến rồi gom phần còn lại vào Other. Location dùng trường `duty_station_state` đã công bố. **46,79%** số dòng bị loại khỏi bảng chéo Location vì thiếu giá trị hợp lệ ở một trong hai trục. Kết quả chỉ mô tả các bản ghi có dữ liệu hợp lệ. [Phương pháp EDA](05_eda_findings.md) · [Ví dụ tính từng ô](05_categorical_method_example.md)

| Bảng chéo | Dòng dùng | Dòng loại | χ² | Cramér’s V | E nhỏ nhất |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Agency × Occupational Series](05_crosstab_agency_occupation.csv) | 2.271.969 | 0 | 1.395.108,20 | 0,2478 | 1.682,74 |
| [Series × Pay Plan/Grade](05_crosstab_occupation_grade.csv) | 2.267.274 | 4.695 | 1.641.894,90 | 0,2691 | 911,79 |
| [Agency × Duty Station State](05_crosstab_agency_location.csv) | 1.208.824 | 1.063.145 | 578.343,32 | 0,2187 | 1.061,25 |

Cả ba bảng là 11 × 11, bậc tự do 100 và có 0 ô với tần số kỳ vọng dưới 5. V mô tả mức liên hệ trong cách gom nhóm đã chọn. Với bốn tháng, phân tích thời gian giới hạn ở biến động ngắn hạn. [Biểu đồ theo tháng](05_charts/monthly_records.svg) · [Đối soát 36 phép kiểm nguồn–Mart](TV2_l2_14_source_mart.md)

## Tái lập và phạm vi review

Chạy tại gốc repo. Thư mục nguồn cần có `employment/`, `accessions/` và `separations/`. Dùng môi trường của repo có DuckDB, PyArrow, SciPy và Matplotlib.

```powershell
$tv2Raw = 'E:\TV2_Data_Profiling\data\raw'
python -X utf8 -B evidence/TV2_week2/review_checks.py
python -X utf8 -B evidence/TV2_week2/eda.py $tv2Raw
python -X utf8 -B evidence/TV2_week4/reconcile_source_mart.py $tv2Raw
```

Trạng thái lúc TV2 bàn giao theo ID kế hoạch cũ L2-16: **REVIEW**. Sau review 02/12, phụ lục **L2-17 DONE/PASS** theo tracker; QA độc lập TV5 giữ nguyên. TV1 có thể đưa các slide vào bài chung. TV3 kiểm tên bảng, grain và mốc tháng. TV5 kiểm độc lập phạm vi codebook và đối soát. R01 chỉ chấp thuận cách dựng ERD nguồn. Lookup Duty Stations cho 03–06/2025 vẫn ở `PARTIAL`. [Kết luận QA](TV5_status_review_20261129.md) · [PR #62](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/62)
