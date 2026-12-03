# Kết quả tuần 3 của TV4: Mart G3 đủ 4 kỳ, DAX K01–K10, Dimension catalog (L4-07/L4-08/L4-09)

**Task:** L4-07, L4-08, L4-09 · Owner: TV4 · Review: TV3, TV5, TV2
**Ngày thực hiện:** 28/11/2026
**Trạng thái:** REVIEW. Chưa PASS: chờ TV5 đối soát SQL–DAX độc lập và TV3 xác nhận kết quả trên Windows.
**Phạm vi:** dữ liệu G3 tổng hợp (3 Dimension, 3 Mart, 1 bảng độ phủ DQ) cho 4 kỳ 03–06/2025. Mart có grain tháng + cơ quan; Mart category có grain tháng + cơ quan + family + category.

## 1. Môi trường và dữ liệu nhận

| Mục | Giá trị |
|---|---|
| Nhánh / commit nhận | `tv1/g3-d2-k10` (PR #60) · [160f479] |
| Dump | `handoff/TV3_G3/workforce_g3.dump` (bản có `personnel_flows_category_monthly` và `dq_coverage_monthly`) |
| SHA-256 kỳ vọng (TV3) | `3b467c00…` (đầu chuỗi theo handoff; bản cũ `6d85ea29…` và `ec3ddf32…` không còn dùng) |
| SHA-256 trên máy TV4 | `3b467c0049ac56ba973ebea4952486d4052631cb71baf99d421c456c9b66dbd7` → khớp |
| Hệ điều hành | Windows, PowerShell |
| PostgreSQL / pg_restore | 17.12 (cùng phiên bản pg_dump tạo file; PostgreSQL 18 cài lỗi thiếu DLL nên bỏ) |
| Database | `workforce_g3b_tv4`, user `postgres`, `localhost:5432` |
| Power BI Desktop | `2.160.1151.0 64-bit`  |
| File báo cáo | `workforce_mvp_g3.pbix` (lưu ngoài repo, đã trỏ sang `workforce_g3b_tv4`) |
| Chế độ nạp | Import; kết nối không mã hóa (PostgreSQL cục bộ không bật SSL) |

## 2. Restore và SELECT (Windows)

| Kiểm tra | Thực tế | Kỳ vọng (TV3) | Kết quả |
|---|---:|---:|---|
| `dw.dim_month` | 9 | 9 | PASS |
| `dw.dim_agency` | 521 | 521 | PASS |
| `dw.dim_action_category` | 53 | 53 | PASS |
| `mart.workforce_monthly` | 510 | 510 | PASS |
| `mart.personnel_flows_monthly` | 361 | 361 | PASS |
| `mart.personnel_flows_category_monthly` | 1.697 | 1.697 | PASS |
| `mart.dq_coverage_monthly` | 104 | 104 | PASS |
| Unknown (`agency_key = 0` headcount / events; `category_key = 0` events) | 0 / 0 / 0 | 0 | PASS |

SQL KPI (`sql/07_g3_kpi.sql`):

| Tháng | K01 thực tế | K01 kỳ vọng | K06 thực tế | K06 kỳ vọng | K07 thực tế | K07 kỳ vọng | Kết quả |
|---|---:|---:|---:|---:|---:|---:|---|
| 202503 | 2.289.192 | 2.289.192 | 4.862 | 4.862 | 22.061 | 22.061 | PASS |
| 202504 | 2.271.969 | 2.271.969 | 7.153 | 7.153 | 24.088 | 24.088 | PASS |
| 202505 | 2.255.056 | 2.255.056 | 8.813 | 8.813 | 26.415 | 26.415 | PASS |
| 202506 | 2.241.780 | 2.241.780 | 9.954 | 9.954 | 19.947 | 19.947 | PASS |

Ghi chú: chạy lại `createdb` và `pg_restore` trên database đã restore báo `already exists`/`schema "dw" already exists`; đây là hành vi mong đợi, dữ liệu đã đầy đủ (đếm dòng đúng). Không dùng ảnh lỗi này làm bằng chứng restore.

Bằng chứng: `evidence/TV4_week3/01_g3_checksum_restore.png`, `02_g3_row_counts.png`, `03_g3_sql_kpi.png`.

## 3. Mô hình Power BI (L4-07)

Nạp 7 bảng: `dim_month`, `dim_agency`, `dim_action_category`, `workforce_monthly`, `personnel_flows_monthly`, `personnel_flows_category_monthly`, `dq_coverage_monthly`. Tắt tự phát hiện quan hệ. Tám quan hệ đang hoạt động, Many to one (\*:1), Cross-filter Single, từ Dimension tới Mart:

| Dimension (phía 1) | Mart (phía \*) |
|---|---|
| `dim_month[month_key]` | `workforce_monthly[month_key]` |
| `dim_month[month_key]` | `personnel_flows_monthly[month_key]` |
| `dim_month[month_key]` | `personnel_flows_category_monthly[month_key]` |
| `dim_month[month_key]` | `dq_coverage_monthly[month_key]` |
| `dim_agency[agency_key]` | `workforce_monthly[agency_key]` |
| `dim_agency[agency_key]` | `personnel_flows_monthly[agency_key]` |
| `dim_agency[agency_key]` | `personnel_flows_category_monthly[agency_key]` |
| `dim_action_category[category_key]` | `personnel_flows_category_monthly[category_key]` |

Ghi chú về cấu hình:
- `dq_coverage_monthly` chỉ nối với `dim_month`, không có `agency_key` nên K10 không lọc theo cơ quan. Các Mart không nối với nhau.
- Role dates: Mart workforce theo tháng snapshot, Mart flows theo tháng báo cáo (report month). Không có tháng hiệu lực (effective) trong Mart.
- `dim_month` có 9 dòng, gồm tháng ngoài 4 kỳ (ví dụ 202303, 202304). Slicer tháng được lọc chỉ còn 202503–202506.
- Dump mới không còn Unknown trong Fact (Unknown = 0). Dòng Unknown (`agency_key = 0`) vẫn còn trong `dim_agency` nhưng không có số liệu; lọc Unknown cho kết quả trống.
- Cùng một mã agency có `agency_key` khác nhau theo từng tháng (ví dụ AF: 15 / 139 / 261 / 384), và `category_key` cũng đổi theo tháng, nên slicer và bảng dùng `agency_code`/`agency_label` và `category_label`.

Bằng chứng: `04_g3_model_view.png`.

## 4. DAX K01–K10 (L4-08)

```dax
K01 Headcount =
IF ( HASONEVALUE ( dim_month[month_key] ), SUM ( workforce_monthly[headcount] ), BLANK () )

Prev Month Key =
VAR m = MAX ( dim_month[month_key] )
RETURN CALCULATE ( MAX ( workforce_monthly[month_key] ), REMOVEFILTERS ( dim_month ), workforce_monthly[month_key] < m )

K01 Prev =
VAR pm = [Prev Month Key]
RETURN
IF ( NOT HASONEVALUE ( dim_month[month_key] ) || ISBLANK ( pm ), BLANK (),
     CALCULATE ( SUM ( workforce_monthly[headcount] ), REMOVEFILTERS ( dim_month ), workforce_monthly[month_key] = pm ) )

K02 Change = IF ( ISBLANK ( [K01 Headcount] ) || ISBLANK ( [K01 Prev] ), BLANK (), [K01 Headcount] - [K01 Prev] )
K03 MoM % = DIVIDE ( [K02 Change], [K01 Prev] )
K04 Agency Share = DIVIDE ( [K01 Headcount], CALCULATE ( [K01 Headcount], REMOVEFILTERS ( dim_agency ) ) )
K06 Accessions = SUM ( personnel_flows_monthly[accessions] )
K07 Separations = SUM ( personnel_flows_monthly[separations] )
K08 Event Difference = IF ( ISBLANK ( [K06 Accessions] ) && ISBLANK ( [K07 Separations] ), BLANK (), [K06 Accessions] - [K07 Separations] )

K06 Cat = CALCULATE ( SUM ( personnel_flows_category_monthly[events] ), personnel_flows_category_monthly[family] = "accessions" )
K07 Cat = CALCULATE ( SUM ( personnel_flows_category_monthly[events] ), personnel_flows_category_monthly[family] = "separations" )

K10 Official Coverage =
VAR e = CALCULATE ( SUM ( dq_coverage_monthly[eligible_rows] ),
        dq_coverage_monthly[lookup_status] = "VERIFIED", dq_coverage_monthly[reference_coverage] = "COMPLETE" )
VAR m = CALCULATE ( SUM ( dq_coverage_monthly[official_matched_rows] ),
        dq_coverage_monthly[lookup_status] = "VERIFIED", dq_coverage_monthly[reference_coverage] = "COMPLETE" )
RETURN IF ( HASONEVALUE ( dim_month[month_key] ) && e > 0, DIVIDE ( m, e ), BLANK () )
```

Tháng trước lấy từ Mart (không từ `dim_month`) để tháng 202503 không bị coi là có tháng trước (`dim_month` có các tháng 2023). K01, K02, K03 chỉ có giá trị khi chọn đúng một tháng; không chọn tháng thì hiện `--` (tránh cộng các snapshot hoặc so sánh sai kỳ). Thiếu kỳ trước hoặc mẫu số bằng 0 thì K02 và K03 để trống. K10 chỉ hiện khi chọn đúng một tháng và tháng đó có dữ liệu VERIFIED/COMPLETE; hiện chỉ 202503 đạt (100%), ba tháng sau để trống. Định dạng: K01, K02, K06, K07, K08 là số nguyên có dấu nghìn (người/lượt); K03, K04, K10 là phần trăm 2 số lẻ.

| KPI | Trạng thái | Ghi chú |
|---|---|---|
| K01 | Đã dựng | Bán cộng dồn |
| K02, K03 | Đã dựng | Trống khi không chọn tháng, thiếu kỳ trước hoặc mẫu số 0 |
| K04 | Đã dựng | Tỷ trọng cơ quan trên toàn bộ cơ quan cùng kỳ |
| K05 | Chưa tính | Mart chưa có chiều nhóm (nghề, cấp bậc, địa điểm) |
| K06, K07 | Đã dựng | Đơn vị: lượt; có bản theo category (`K06 Cat`, `K07 Cat`) cho D2 |
| K08 | Đã dựng | Đơn vị: lượt; không phải thay đổi headcount |
| K09 | Tạm ẩn | Chờ xử lý nhóm vắng kỳ, đối soát tổng đóng góp |
| K10 | Đã dựng | Chỉ hiện khi bảng độ phủ VERIFIED/COMPLETE và chọn đúng một tháng |

## 5. Đối soát SQL–DAX

| # | Bộ lọc | Chỉ số | SQL | DAX | Kết quả |
|---|---|---|---:|---:|---|
| 1 | 202503, toàn kỳ | K01 / K06 / K07 / K08 | 2.289.192 / 4.862 / 22.061 / −17.199 | 2.289.192 / 4.862 / 22.061 / −17.199 | PASS |
| 2 | 202503, toàn kỳ | K02, K03 | trống | trống (`--`) | PASS |
| 3 | 202504, toàn kỳ | K01 / K02 / K03 | 2.271.969 / −17.223 / −0,75% | 2.271.969 / −17.223 / −0,75% | PASS |
| 4 | 202504, toàn kỳ | K06 / K07 / K08 | 7.153 / 24.088 / −16.935 | 7.153 / 24.088 / −16.935 | PASS |
| 5 | 202505, toàn kỳ | K01 / K02 / K03 | 2.255.056 / −16.913 / −0,74% | 2.255.056 / −16.913 / −0,74% | PASS |
| 6 | 202505, toàn kỳ | K06 / K07 / K08 | 8.813 / 26.415 / −17.602 | 8.813 / 26.415 / −17.602 | PASS |
| 7 | 202506, toàn kỳ | K01 / K02 / K03 | 2.241.780 / −13.276 / −0,59% | 2.241.780 / −13.276 / −0,59% | PASS |
| 8 | 202506, toàn kỳ | K06 / K07 / K08 | 9.954 / 19.947 / −9.993 | 9.954 / 19.947 / −9.993 | PASS |
| 9 | Không chọn tháng | K01–K04 | không tính | trống (`--`) | PASS |
| 10 | Không chọn tháng | K06 / K07 / K08 | 30.782 / 92.511 / −61.729 | 30.782 / 92.511 / −61.729 | PASS |
| 11 | 202504, AF | K01 / K06 / K07 / K08 | 170.447 / 270 / 1.269 / −999 | 170.447 / 270 / 1.269 / −999 | PASS |
| 12 | 202504, AF | K02 / K03 | −1.303 / −0,76% | −1.303 / −0,76% | PASS |
| 13 | 202504, AF | K04 | ≈ 7,50% (= 170.447 / 2.271.969) | 7,50% | PASS |
| 14 | 202505, AF | K01 / K06 / K07 / K08 | 170.024 / 255 / 1.390 / −1.135 | 170.024 / 255 / 1.390 / −1.135 | PASS |
| 15 | 202505, AF | K02 / K03 / K04 | −423 / −0,25% / ≈ 7,54% | −423 / −0,25% / 7,54% | PASS |
| 16 | 202503–06, AF | K01 | 171.750 / 170.447 / 170.024 / 169.002 | giống SQL | PASS |
| 17 | 202503–06, AF | K06 | 72 / 270 / 255 / 350 | giống SQL | PASS |
| 18 | 202503–06, AF | K07 | 1.867 / 1.269 / 1.390 / 1.179 | giống SQL | PASS |
| 19 | 202503–06, AF | K02 | trống / −1.303 / −423 / −1.022 | giống SQL | PASS |
| 20 | 202503 và 202504, Unknown | K01 / K06 / K07 | 0 / 0 / 0 | trống hoặc 0 | PASS |
| 21 | 202504 (DAX query view) | Unknown K01 / K06 / K07 | 0 / 0 / 0 | 0 / 0 / 0 | PASS |
| 22 | 202503, D2 theo category | K06 Cat / K07 Cat | 4.862 / 22.061 | 4.862 / 22.061 | PASS |
| 23 | 202504, D2 theo category | K06 Cat / K07 Cat | 7.153 / 24.088 | 7.153 / 24.088 | PASS |
| 24 | 202505, D2 theo category | K06 Cat / K07 Cat | 8.813 / 26.415 | 8.813 / 26.415 | PASS |
| 25 | 202506, D2 theo category | K06 Cat / K07 Cat | 9.954 / 19.947 | 9.954 / 19.947 | PASS |
| 26 | Không chọn tháng, D2 | K06 Cat / K07 Cat | 30.782 / 92.511 | 30.782 / 92.511 | PASS |
| 27 | 202504, D2 | `NEW HIRE - COMPETITIVE SERVICE APPOINTMENT` / `QUIT` | 3.899 / 8.806 | 3.899 / 8.806 | PASS |
| 28 | 202504, AF, D2 | K06 Cat / K07 Cat | 270 / 1.269 | 270 / 1.269 | PASS |
| 29 | 202503 | K10 | 100% (`reports/week4/sql_dax_reference.csv`) | 100,00% | PASS |
| 30 | 202504, 202505, 202506 | K10 | trống (chưa VERIFIED/COMPLETE) | trống (`--`) | PASS |
| 31 | Không chọn tháng | K10 | trống theo thiết kế | trống (`--`) | PASS |

Số SQL ca 1–8 lấy từ `sql/07_g3_kpi.sql`. Ca 11–19 và 20 chạy truy vấn theo `agency_code` trên `workforce_g3b_tv4`; ca 22–28 và 29–30 theo `reports/week4/sql_dax_reference.csv` và tổng category cộng tay từng nhóm. Các ca báo cáo chụp trực tiếp từ trang báo cáo với từng tháng được chọn riêng.

```sql
-- AF, 4 tháng
SELECT m.month_key, m.k01, f.k06, f.k07
FROM (SELECT month_key, SUM(headcount) k01 FROM mart.workforce_monthly WHERE agency_code='AF' GROUP BY month_key) m
LEFT JOIN (SELECT month_key, SUM(accessions) k06, SUM(separations) k07 FROM mart.personnel_flows_monthly WHERE agency_code='AF' GROUP BY month_key) f USING (month_key)
ORDER BY 1;

-- Kiểm tra Unknown
SELECT 'agency key 0 headcount' item, COUNT(*) v FROM mart.workforce_monthly WHERE agency_key=0
UNION ALL SELECT 'agency key 0 events', COUNT(*) FROM mart.personnel_flows_monthly WHERE agency_key=0
UNION ALL SELECT 'category key 0 events', COUNT(*) FROM mart.personnel_flows_category_monthly WHERE category_key=0;
```

Kết quả SQL AF: 171750/72/1867 (03), 170447/270/1269 (04), 170024/255/1390 (05), 169002/350/1179 (06). Unknown: 0 / 0 / 0.

Lưu ý: ở DAX query view, kết quả hiện giá trị thô (K03 = −0,01, K04 chưa định dạng %). Định dạng % xem ảnh chụp từ trang báo cáo.
Bằng chứng: `05_g3_months.png`, `06_g3_dax_AF_202504.png`, `07_g3_dax_unknown.png`, `08_g3_dax_total_202504.png`, `10_g3_report_total_202504.png`, `11_g3_report_unknown_202504.png`, `12_g3_report_unknown_202503.png`, `13_g3_sql_AF.png`, `14_g3_sql_unknown.png`, `15_g3_report_total_202503.png`, `16_g3_report_total_202505.png`, `17_g3_report_total_202506.png`, `18_g3_report_AF_202504.png`, `18b_g3_report_AF_202505.png`, `20_g3_report_d2_category_202504.png`, `21_g3_report_k10_202503.png`, `21b_g3_report_k10_202504.png`.

## 6. Dimension catalog chính thức (L4-09)

`docs/08_dimension_catalog.csv` được cập nhật theo `reports/week3/08_dimension_observed.csv` của TV3:

| Dimension | Số dòng (G3) | Natural key | Hierarchy | Trạng thái |
|---|---:|---|---|---|
| `dw.dim_month` | 9 | `yyyymm` | năm > tháng | PROPOSED, TV4 đồng ý |
| `dw.dim_agency` | 521 | `(month_key, agency_code)` | chưa có | PARTIAL, đồng ý có điều kiện |
| `dw.dim_action_category` | 53 | `(month_key, family, category_code)` | family > category | PARTIAL, đồng ý có điều kiện |

Điểm duyệt: grain một dòng nguồn = một dòng Fact; Unknown key 0 giữ và hiện riêng; ba vai trò tháng (snapshot, report, effective). Dump hiện tại không còn dòng Fact Unknown (Unknown = 0). Nhãn agency và category dẫn xuất còn PARTIAL (G3-D07). Dòng `NOT_IN_G2` (pay_plan + grade, duty_station, occupation) chưa được thêm.
Phối hợp TV3 kiểm sơ đồ vật lý: [điền kết quả / chưa làm].

## 7. Giới hạn đã biết

- Mart workforce và flows có grain tháng + cơ quan. Mart category (tháng + cơ quan + family + category) phục vụ D2. Chưa có tháng hiệu lực, nghề, địa điểm, cấp bậc nên K05 chưa làm được.
- K09 tạm ẩn. K10 chỉ có giá trị ở 202503 (100%); 202504–202506 chưa VERIFIED/COMPLETE nên để trống.
- Nhãn agency và category còn PARTIAL.
- `dim_agency` và `dim_action_category` có khóa khác nhau theo tháng; luôn lọc và nhóm theo mã hoặc nhãn.
- Chỉ có số tổng hợp; không có dữ liệu cấp bản ghi, cột REDACTED hay lương trong file PBIX.
- Publish to web vẫn bị chặn (R02, xem `docs/10_publish_feasibility.md`); đang chờ phương án thay thế được duyệt.

## 8. Việc còn lại

- [ ] TV5 đối soát SQL–DAX độc lập (điền `dax_value` trong `reports/week4/sql_dax_reference.csv`)
- [ ] TV3 trả lời mục G3-D02/D03/D07
- [ ] TV2 rà nhãn agency PARTIAL (issue #17)
- [ ] Dựng D1–D3 theo `docs/02_requirements.md` và `docs/10_dashboard_specs.md` (L4-10 đến L4-12)
- [ ] TV1 xử lý R02 và cập nhật tracker
- [ ] Điền: SHA commit trên máy TV4, phiên bản Power BI, phối hợp TV3 về sơ đồ vật lý
