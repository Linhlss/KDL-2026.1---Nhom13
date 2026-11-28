# Bus matrix v0.1 (L4-03, cập nhật theo G3)

**Task:** L4-03 — Owner: TV4 — Review: TV3, TV1
**Trạng thái:** REVIEW (v0.1 cập nhật theo G3; chờ TV5 đối soát độc lập và TV3 xác nhận)
**Nguồn thiết kế:** `sql/03_dw_ddl.sql` và `docs/TV3_g2_model_decisions.md` (nhánh `tv3/g2-pipeline`, PR #43); audit TV2 (PR #42); `reports/week3/08_dimension_observed.csv` và `docs/TV3_g3_model_review.md` (nhánh `tv3/g3-full-pipeline`, PR #47).
**Phạm vi dữ liệu hiện có:** G3 đủ 4 kỳ 03–06/2025 (3 Dimension, 2 Mart, dump `workforce_g3.dump`). Bản v0 chỉ có tháng 04/2025 (G2).

## 1. Grain của từng Fact

| Fact | Grain (một dòng Fact là gì) | Measure | Loại cộng dồn |
|---|---|---|---|
| `dw.fact_employment_snapshot` | 1 dòng nguồn trong file Employment. Khóa `(file_id, source_row_ordinal)` | `count_value` | **Bán cộng dồn.** Cộng theo agency trong một snapshot; không cộng qua các tháng |
| `dw.fact_accessions` | 1 dòng nguồn trong file Accessions | `count_value` | Cộng dồn được |
| `dw.fact_separations` | 1 dòng nguồn trong file Separations | `count_value` | Cộng dồn được |

Ghi chú:
- Mỗi dòng Fact trỏ về đúng một dòng ODS qua `(file_id, source_row_ordinal)`, nên truy vết được từng dòng.
- Nguồn **không có mã nhân viên**: không đếm người duy nhất, không nối Fact với Fact.
- K02 (thay đổi headcount, từ hai snapshot) khác K08 (Accessions − Separations, đơn vị "lượt"). Không gộp hai khái niệm.

## 2. Bus matrix

| Dimension / vai trò | `fact_employment_snapshot` | `fact_accessions` | `fact_separations` |
|---|---|---|---|
| `dim_month` — **snapshot** | ✔ `snapshot_month_key` (mặc định, dùng cho K01) | – | – |
| `dim_month` — **report** | ✔ `report_month_key` (truy vết kỳ file) | ✔ `report_month_key` (**mặc định**, K06/K07) | ✔ `report_month_key` (**mặc định**) |
| `dim_month` — **effective** | – | ✔ `effective_month_key` (quan hệ không hoạt động; dùng `USERELATIONSHIP`) | ✔ `effective_month_key` (quan hệ không hoạt động) |
| `dim_agency` | ✔ `agency_key` | ✔ `agency_key` | ✔ `agency_key` |
| `dim_action_category` (family = accessions) | – | ✔ `category_key` | – |
| `dim_action_category` (family = separations) | – | – | ✔ `category_key` |

Quy tắc dùng chung:
1. Các Fact chỉ so sánh với nhau qua Dimension chung (tháng, agency). Không có quan hệ Fact–Fact.
2. `dim_month` và `dim_agency` là Dimension chung (conformed) giữa cả ba Fact.
3. Báo cáo mặc định theo `report_month`. Xem theo `effective_month` chỉ khi người dùng chọn, kèm ghi chú: có dòng sự kiện với tháng hiệu lực khác tháng của file (tháng 04: 43 Accessions và 61 Separations; toàn bộ 4 tháng: 593 dòng theo audit TV2).
4. Trong Power BI, một quan hệ `dim_month` → Fact đặt hoạt động (snapshot cho Employment, report cho hai Fact sự kiện); các vai trò còn lại là quan hệ không hoạt động hoặc bản sao `dim_month` theo vai trò.
5. Dimension `dim_action_category` nối Fact sự kiện, luôn lọc theo `family` tương ứng để không lẫn Accessions với Separations.

## 2b. Bus matrix ở tầng Mart (G3, mô hình Power BI của TV4)

Power BI nối Mart tổng hợp (grain tháng + cơ quan), không nối trực tiếp ba Fact chi tiết.

| Dimension | `mart.workforce_monthly` | `mart.personnel_flows_monthly` | Khóa nối |
|---|---|---|---|
| `dim_month` | ✔ `month_key` (tháng snapshot, K01) | ✔ `month_key` (tháng báo cáo, K06/K07) | `dim_month[month_key]` |
| `dim_agency` | ✔ `agency_key` | ✔ `agency_key` | `dim_agency[agency_key]` |
| `dim_action_category` | – | – | Chưa nối: Mart không có `category_key` |

Cấu hình đã áp dụng: bốn quan hệ hoạt động, Many to one (\*:1), Cross-filter Single, từ Dimension tới Mart. Hai Mart không nối với nhau. Tháng effective không có trong Mart.

Quy mô G3: `dim_month` 9 dòng (gồm tháng hiệu lực 2023 như 202303, 202304, nên slicer tháng được lọc còn 202503–202506), `dim_agency` 521, `dim_action_category` 53, `workforce_monthly` 510, `personnel_flows_monthly` 361, `personnel_flows_category_monthly` 1.697, `dq_coverage_monthly` 104.

## 3. Ánh xạ KPI và Fact

| KPI | Fact | Dimension dùng |
|---|---|---|
| K01 Headcount | employment | month (snapshot), agency |
| K02, K03 Thay đổi, MoM % | employment | month (snapshot, tháng liền trước) |
| K04, K05 Tỷ trọng agency, nhóm | employment | month, agency |
| K06 Accessions | accessions | month (report), agency, category |
| K07 Separations | separations | month (report), agency, category |
| K08 Chênh lệch sự kiện | accessions + separations | month (report), agency (qua Dimension chung) |
| K09 Xếp hạng đóng góp | employment (hoặc hai Fact sự kiện) | agency |
| K10 Độ phủ chất lượng dữ liệu | cả ba | `agency_lookup_state`, `category_lookup_state`, `dq_flags` |

Trạng thái dựng trong Power BI (G3): K01–K04, K06–K08 đã dựng và đối soát; K05 và K10 chưa tính (Mart chưa có chiều nhóm và độ phủ khóa); K09 tạm ẩn. K06, K07 theo category chưa làm được vì Mart không có `category_key`.

## 4. Ranh giới của bản v0

- Chưa có chiều nghề, địa điểm, grade, pay plan trong DW G2 và G3 (dòng `NOT_IN_G2` trong catalog). TV3 sẽ thêm khi audit đủ căn cứ. Xem `08_dimension_catalog.csv` (dòng `NOT_IN_G2`).
- `grade` không dùng một mình (UNSUPPORTED); khi có sẽ dùng cặp `pay_plan` + `grade`.
- `duty_station` khoảng 46% REDACTED nên không đưa vào slicer chính.
- Trạng thái của agency và category là `PARTIAL` do lookup tham chiếu chưa READY.
- Mart G3 chưa có category và tháng hiệu lực: D2 theo loại hành động và K05 chưa làm được cho đến khi có Mart tháng + cơ quan + category.

## 5. Kết quả duyệt thiết kế TV4 (gửi TV3, cập nhật theo G3)

| Hạng mục TV3 đề xuất | Kết luận TV4 | Điều kiện / ghi chú (G3) |
|---|---|---|
| Grain: 1 dòng nguồn = 1 dòng Fact | Đồng ý | Giữ khóa truy vết; không nối Fact–Fact. Mart G3 nối tháng + cơ quan |
| Key 0 = Unknown (agency, category, month) | Đồng ý có điều kiện | Dump `3b467c00…` không còn Fact Unknown (agency_key = 0 và category_key = 0 đều 0 dòng); dòng Unknown vẫn còn trong dimension và dashboard giữ chỗ hiển thị nếu dữ liệu sau này phát sinh. K01, K06, K07 đã đối soát với SQL |
| 3 vai trò thời gian (snapshot, report, effective) | Đồng ý | Mặc định report; effective qua `USERELATIONSHIP`. Mart G3 chưa có tháng effective, nên chưa dùng trong Power BI |
| Một `dim_action_category` có cột `family` | Đồng ý có điều kiện | Luôn lọc theo `family`. G3 có 53 dòng nhưng chưa nối được vì Mart không có `category_key`; đề nghị TV3 thêm Mart tháng + cơ quan + category (G3-D03), giữ `category_key = 0` trong tổng |
| `dim_agency` theo từng tháng (UNIQUE `month_key`, `agency_code`) | Đồng ý có điều kiện | Cùng một agency có `agency_key` khác nhau mỗi tháng (ví dụ AF: 15 / 139 / 261 / 384). Mọi bộ lọc và so sánh nhiều tháng phải dùng `agency_code` hoặc `agency_label`. Đã kiểm với AF: K01 171.750 / 170.447 / 170.024 / 169.002, K02 tháng 04 = −1.303. Đề nghị vẫn cân nhắc Dimension agency ổn định qua các tháng (không chặn tiến độ) |
| `dim_month` 9 dòng (gồm tháng hiệu lực 2023) | Đồng ý | Slicer tháng lọc còn 202503–202506; không xóa dòng khỏi Dimension. Tháng trước của K02/K03 lấy từ Mart, nên 202503 không có tháng trước |
| Mart: `workforce_monthly`, `personnel_flows_monthly`, `personnel_flows_category_monthly`, `dq_coverage_monthly` | Đồng ý | Đã đối soát trên Windows: số dòng 9 / 521 / 53 / 510 / 361 / 1.697 / 104; K01, K06, K07 bốn tháng khớp; D2 theo category và K10 đã đối soát. Chi tiết trong `docs/12_week3_result.md` |
| Dữ liệu 4 tháng 03–06/2025 | Đã đáp ứng | K01 = 2.289.192 / 2.271.969 / 2.255.056 / 2.241.780; K06 = 4.862 / 7.153 / 8.813 / 9.954; K07 = 22.061 / 24.088 / 26.415 / 19.947 |
| Nhãn agency, category (PARTIAL) | Chấp nhận có ghi chú | G3-D07: chờ TV2 rà nhãn; không dùng nhãn làm khóa |

TV4 đã đối soát SQL–DAX 24 ca trên G3 (xem `docs/12_week3_result.md`). Trạng thái vẫn REVIEW: chờ TV5 đối soát độc lập và TV3 xác nhận trên Windows.

## 6. Sản phẩm liên quan (L4-03/L4-04)

| Sản phẩm | Nội dung |
|---|---|
| `docs/08_dimension_catalog.csv` | Danh mục theo cặp Fact–Dimension: `Fact, grain, Dim, natural_key, hierarchy, role_month, verified_status, unknown_rule, source_field`, thêm `actual_rows_g3`, `examples_g3`, `tv4_review` |
| `docs/08_dimension_columns.csv` | Chi tiết cột của từng Dimension (kiểu dữ liệu, nguồn, cách xử lý Unknown) |
| `diagrams/08_dimension_groups.drawio` | Nhóm Dimension: thời gian, tổ chức, hành động nhân sự; phần chưa có trong G2 |
| `diagrams/09_dw_logical.drawio` | Mô hình logic: 3 Fact, 3 Dimension, vai trò tháng và khóa nối |
| `docs/12_week3_result.md` | Kết quả tuần 3: restore G3, mô hình Power BI, DAX K01–K10, đối soát SQL–DAX |

## 7. Việc còn lại

- [ ] TV3 phản hồi các mục `dim_agency` ổn định qua các tháng (G3-D02), Mart category (G3-D03) và nhãn PARTIAL (G3-D07)
- [ ] TV5 đối soát SQL–DAX độc lập
- [ ] TV1 review
- [x] Cập nhật `10_dashboard_specs.md` mục 4 theo tên bảng và cột (v0.2)
- [x] Restore DB G3 và nối Power BI (L4-07), DAX K01–K08 (L4-08)
- [ ] Cập nhật lại khi TV3 có Mart category hoặc tháng effective
