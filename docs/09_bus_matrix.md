# Bus matrix — thiết kế tuần 1 đã review (L4-03)

**Owner sản phẩm gốc:** TV4. **Trạng thái:** DONE/PASS bản nhóm Dimension và ma trận nháp tuần 1, TV1 chốt qua Codex ngày 30/11/2026. Kế thừa thiết kế TV4 trong main và phản hồi ở #32; đã chỉnh K09, phạm vi Mart và các mô tả cũ. Không tạo xác nhận cá nhân mới của TV2/TV3/TV5.

**Nguồn đối chiếu:** [DDL DW](../sql/03_dw_ddl.sql), [DDL Mart](../sql/04_create_marts.sql), [quy tắc lookup đã tích hợp](04_g2_ddl_review.md), [audit TV2](04_relationship_audit.csv) và [bằng chứng restore dump](../evidence/PR_review_606162/artifact_results.json). Phạm vi G3 hiện tại: bốn kỳ 03–06/2025, 3 Fact, 3 Dimension và 4 Mart.

## 1. Một dòng Fact là gì?

| Fact | Grain và khóa truy vết | Measure | Vai trò tháng mặc định |
|---|---|---|---|
| `dw.fact_employment_snapshot` | Một dòng nguồn Employment; PK `(file_id, source_row_ordinal)` trỏ đúng dòng ODS | `count_value`; cộng theo cơ quan trong một kỳ, không cộng qua các snapshot thành số người | `snapshot_month_key` |
| `dw.fact_accessions` | Một dòng nguồn Accessions; cùng dạng PK và FK về ODS | `count_value`, đơn vị lượt | `report_month_key` |
| `dw.fact_separations` | Một dòng nguồn Separations; cùng dạng PK và FK về ODS | `count_value`, đơn vị lượt | `report_month_key` |

Không có employee_id và không nối lịch sử cá nhân. Không nối Fact–Fact. Các measure được tổng hợp riêng rồi so qua đúng tháng và mã cơ quan.

## 2. Ma trận Fact × Dimension tại DW

| Dimension / vai trò | Employment | Accessions | Separations |
|---|---|---|---|
| `dim_month`, snapshot | `snapshot_month_key` mặc định | Không | Không |
| `dim_month`, report | `report_month_key`, truy vết file | `report_month_key` mặc định | `report_month_key` mặc định |
| `dim_month`, effective | Không | `effective_month_key` | `effective_month_key` |
| `dim_agency` | `agency_key` | `agency_key` | `agency_key` |
| `dim_action_category` | Không | `category_key`, family accessions | `category_key`, family separations |

Đây là FK vật lý ở DW. “Quan hệ active/inactive” là cấu hình Power BI, không phải trạng thái FK PostgreSQL. Bản Power BI hiện dùng Mart nên không có slicer tháng hiệu lực; chỉ dùng USERELATIONSHIP hoặc bảng tháng theo vai trò khi thực sự nạp các Fact/bảng phục vụ tương ứng và được kiểm riêng.

## 3. Nhóm Dimension, khóa và giới hạn

| Nhóm | Khóa tự nhiên / khóa kỹ thuật | Quy tắc được nhận cho bản nháp |
|---|---|---|
| Thời gian `dim_month` | `yyyymm` / `month_key` | Ba vai trò tách riêng. Calendar year → calendar month có căn cứ; giữ key 0 và các tháng hiệu lực ngoài bốn kỳ. Slicer báo cáo chỉ cho 202503–202506 |
| Tổ chức `dim_agency` | UNIQUE `(month_key, agency_code)` / `agency_key` | Key thay theo tháng; so/lọc qua nhiều kỳ bằng **agency_code**. Nhãn có thể thay, không dùng nhãn hoặc key riêng tháng để nối hai snapshot. Chưa vẽ hierarchy agency–subelement–department |
| Hành động `dim_action_category` | UNIQUE `(month_key, family, category_code)` / `category_key` | Tách family; key 0 Unknown. Nhóm theo family và category_code/nhãn đã đối chiếu, không dùng key riêng tháng để so nhiều kỳ |
| Nghề, địa điểm, pay plan + grade | Chưa có Dimension trong DW/Mart hiện tại | Hoãn theo audit TV2 và chính sách L4-04 ngày 02/12; chưa bật K05/heatmap/slicer tương ứng. Grade đơn lẻ không là FK; không biến REDACTED thành 0 |

Nguồn danh mục và độ chắc chắn vẫn ghi riêng: có nhãn dẫn xuất PARTIAL và một số nhãn REVIEWED_TV2 đã duyệt khác cách viết; chưa có căn cứ gọi mọi mã là VERIFIED. Chấp thuận phương án ERD của thầy không xác minh thay các khóa này.

[Nhóm Dimension chỉnh sửa được](../diagrams/08_dimension_groups.drawio) trình bày các nhóm trên. Catalog và mô hình logic đã được đối chiếu lại riêng cho L4-04/L4-05 ngày 02/12/2026. [Chính sách Dimension/SCD](08_dimension_policy.md) ghi phạm vi và căn cứ; không suy nghiệm thu này từ L4-03.

## 4. Ma trận Dimension × Mart trong Power BI

| Mart | Grain | Month | Agency | Category |
|---|---|---|---|---|
| `workforce_monthly` | Tháng snapshot × agency | `month_key` | `agency_key` | Không |
| `personnel_flows_monthly` | Tháng báo cáo × agency | `month_key` | `agency_key` | Không |
| `personnel_flows_category_monthly` | Tháng báo cáo × agency × family × category | `month_key` | `agency_key` | `category_key` |
| `dq_coverage_monthly` | Tháng × family × lookup_field | `month_key` | Không | Không |

Tám quan hệ 1:* Single từ Dimension đến Mart: bốn Month, ba Agency, một Category. Không nối các Mart với nhau. K10 không có khóa agency/category nên không nhận hai bộ lọc đó. Không giả định filter category sẽ tác động flows Mart không có category_key.

Dump `3b467c00…` đã được kiểm restore: Dim 9/521/53; Mart 510/361/1.697/104 dòng. Đây là số đo của dump cụ thể, không phải hằng số của thiết kế. Baseline hiện có Agency/Category Unknown = 0 dòng; key 0 vẫn giữ trong Dimension, và fixture chứng minh Unknown không bị loại khỏi tổng category.

## 5. KPI nối vào mô hình nào?

| KPI | Nguồn nghiệp vụ / bảng phục vụ | Điều kiện |
|---|---|---|
| K01, K02, K03 | Employment / workforce Mart | Một snapshot; K02/K03 so tháng lịch liền trước, thiếu kỳ thì BLANK |
| K04 | Employment / workforce Mart, agency | Mẫu số bỏ đúng filter agency, giữ các filter nền khác |
| K05 | Employment theo chiều nhóm | Chưa bật vì Mart chưa có nghề/địa điểm/pay plan + grade |
| K06, K07, K08 | Hai event Fact tổng hợp riêng / flows hoặc category Mart | Đơn vị lượt, mặc định tháng báo cáo; K08 không bằng K02 và không giải thích nguyên nhân K02 |
| K09 | **Chỉ hai snapshot Employment** / workforce Mart | Tạm ẩn; chờ quy tắc nhóm vắng kỳ/Unknown và đối soát tổng đóng góp. Không lấy từ Accessions/Separations |
| K10 | Audit theo file/trường / dq_coverage Mart | Tỷ lệ chính thức chỉ VERIFIED/COMPLETE, eligible 0 hoặc chưa xác minh thì BLANK. dw_* là kết quả lookup DW riêng |

Ví dụ tháng 04: K01 2.271.969; K02 −17.223 người; K06/K07 7.153/24.088; K08 −16.935 lượt. Khác nhau đúng nghĩa nghiệp vụ. Với AF, so cùng agency_code: 171.750 → 170.447, chênh −1.303.

## 6. Phạm vi chốt và bàn giao tiếp

L4-03 nhận bản **nhóm Dimension và bus matrix nháp** để TV3/TV4 dùng chung. Codex đối chiếu các tên bảng/cột/khóa với DDL main theo yêu cầu TV1, giữ giới hạn từ audit TV2 và phản hồi TV4 đã có. [Biên bản](../reports/TV4_week1_review_20261130.md) ghi phát hiện và cách sửa.

L4-04/L4-05 được nhận riêng sau khi đồng bộ catalog, chính sách Type 1 trong kỳ và sơ đồ FK theo DDL. [Biên bản 02/12](../reports/Week2_final_review_20261202.md) ghi reviewer và giới hạn. L4-06 đã nhận MVP qua ảnh theo tiêu chí người dùng. QA độc lập TV5, full G3 và public vẫn theo task riêng.

Public và kiểm ẩn danh **hoãn đến khi toàn bộ dự án hoàn thiện**, giữ L5-03/#36 chưa kiểm/PASS.

## 7. Đối soát của TV4 trên dump `3b467c00…`

TV4 đã restore dump trên Windows (PostgreSQL 17.12) và đối soát SQL–DAX 31 ca: K01–K04, K06–K08, D2 theo category (K06 Cat, K07 Cat), ca AF 202504 và 202505, Unknown = 0, K10 (202503 = 100%, các tháng sau trống). Chi tiết và bằng chứng: [`12_week3_result.md`](12_week3_result.md), thư mục `evidence/TV4_week3/`. Trạng thái REVIEW, chờ TV5 đối soát độc lập.
