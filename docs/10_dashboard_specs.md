# Đặc tả ba dashboard D1 / D2 / D3 (L4-02)

**Task:** L4-02 (issue #31) — Owner: TV4 — Reviewer: TV1 — Người nhận tiếp: TV1, TV3
**Phiên bản:** v0.3, review 30/11/2026, bám DDL main sau PR #60. Kế thừa thiết kế và ba wireframe TV4 v0.2; các PNG cũ giữ để truy vết, SVG ở mục 5–7 là bản đã chỉnh khi review.
**Trạng thái:** DONE/PASS thiết kế tuần 1 sau review và chỉnh rõ phạm vi ngày 30/11/2026; TV1 chốt qua Codex. Chưa nghiệm thu các dashboard chạy thật hoặc SQL–DAX.
**Đầu vào lịch sử của bản TV4 v0.2:** `docs/02_kpi_dictionary.csv` (K01–K10), `docs/01_business_scope.md`, số tổng hợp từ `evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/` (profiling v1 của TV2), và bàn giao G2 của TV2 trên nhánh `tv2/g2-source-model` (PR #42, chưa merge): `docs/04_relationship_audit.csv`, `docs/04_source_model_handoff.md`, `reports/05_eda_findings.md`. Các đầu vào của TV2 đang ở trạng thái REVIEW, chưa PASS.

> **Cách đọc tài liệu này.** Tên bảng, tên cột trong mô hình, DAX và SQL là **thiết kế dự kiến**. Chúng được chốt ở L4-03/L4-04 (bus matrix, Dimension catalog) và L4-05/L4-06 (kết nối Mart MVP). Mọi con số dùng làm ví dụ là **tổng kiểm từ profiling TV2 trên file Parquet**, chưa phải kết quả database, ETL hay Power BI của bản thiết kế gốc. Số kiểm DB hiện có được dẫn riêng qua SQL và biên bản G3; không coi wireframe là ảnh dashboard đã chạy. Chỗ nào chưa có số thật thì để `[điền sau khi chạy]`, không viết trước kết luận.

---

## 1. Mục tiêu và phạm vi

Ba dashboard trả lời ba câu hỏi chính của đề tài:

| Dashboard | Câu hỏi | Nguồn | Kỳ thời gian |
|---|---|---|---|
| **D1 — Workforce Overview** | Kỳ đang chọn có bao nhiêu bản ghi nhân sự, cơ cấu thế nào? | Employment snapshot | `snapshot_yyyymm` |
| **D2 — Personnel Flows** | Có bao nhiêu lượt tiếp nhận/rời cơ quan theo kỳ báo cáo và loại hành động? | Accessions, Separations | `report_month` (từ tên file) |
| **D3 — Workforce Changes (OLAP)** | Nhóm nào đóng góp vào mức tăng/giảm giữa hai kỳ? | So sánh hai snapshot Employment | `snapshot_yyyymm`, hai kỳ liền nhau |

Phạm vi dữ liệu: 12 file Parquet OPM/EHRI, 4 kỳ 03–06/2025 (Employment v4, Accessions và Separations v5).

## 2. Nguyên tắc bắt buộc (áp dụng cho cả ba trang)

1. **Headcount là snapshot.** Không cộng Employment của nhiều tháng thành "số nhân viên". Mỗi phép đo headcount luôn gắn với đúng một tháng (semi-additive theo thời gian).
2. **Không nối Fact với Fact.** Không có mã nhân viên. Ba Fact chỉ gặp nhau qua các Dimension dùng chung (tháng, cơ quan, ...). Mỗi measure tính trên đúng một Fact rồi đặt cạnh nhau.
3. **Event Difference không phải thay đổi headcount.** K08 = Accessions − Separations tính theo lượt; thay đổi headcount K02 là hiệu hai snapshot. Hai số này khác nhau và không cần bằng nhau (tháng 04/2025: −16.935 lượt so với −17.223 người).
4. **Hai trục thời gian của event tách riêng.** D2 mặc định lọc theo `report_month` (do nhóm tạo từ tên file, không phải cột raw). Tháng hiệu lực `personnel_action_effective_date_yyyymm` là vai trò thời gian thứ hai, chỉ dùng khi ghi rõ nhãn.
5. **`REDACTED` không bằng 0.** Giữ nhóm `REDACTED`/`Unknown` hiển thị riêng; không loại ngầm khỏi mẫu số.
6. **Thiếu kỳ trước thì BLANK, không phải 0.** Mẫu số bằng 0 cũng trả BLANK.
7. **Không suy diễn nguyên nhân.** Không viết "tuyển mới", "sa thải", "nghỉ việc tự nguyện" khi dữ liệu không có nhãn tương ứng.
8. **Không tuyên bố mùa vụ, YoY hay dự báo** từ 4 kỳ.

### 2.1. Giới hạn dữ liệu từ audit của TV2 (ảnh hưởng thiết kế)

| Phát hiện | Số liệu (audit TV2, Employment) | Hệ quả cho dashboard |
|---|---|---|
| Quan hệ danh mục (agency, nghề nghiệp, địa điểm, pay plan, category) mới ở trạng thái **PARTIAL** | Danh mục lịch sử chưa đối chiếu hết | Chưa vẽ hierarchy hay khẳng định FK; ghi `uncertain` trong bus matrix |
| **Grade không có FK riêng (UNSUPPORTED)** | Grade phụ thuộc pay plan | chiều cấp bậc (chưa có trong DW G2) dùng cặp **pay_plan + grade**, không dùng grade đơn lẻ |
| `duty_station` bị `REDACTED` nhiều | 1.050.981 / 2.289.192 bản ghi tháng 03 (≈ 45,9%); 1.046.119 tháng 04; 1.036.800 tháng 05; 1.032.821 tháng 06 (≈ 46%/tháng); khoảng 17.000 mã khác nhau | Chiều địa điểm không đủ tin cậy: **bản đồ D1 chưa khả thi**; nếu dùng chiều này phải hiển thị nhóm `REDACTED` riêng |
| `pay_plan` có giá trị NULL | 366 bản ghi tháng 03, 2.488 tháng 04, 2.444 tháng 05, 2.430 tháng 06 | Giữ nhóm `Unknown` trong cơ cấu K05, không loại ngầm |
| Event có tháng hiệu lực khác tháng file | 593 bản ghi (269 Accessions, 324 Separations) trong 4 kỳ | Giữ hai trục thời gian tách riêng; ghi vào tooltip D2 |
| Phân bố cơ quan rất lệch | Khoảng 120–130 mã cơ quan mỗi kỳ; nhóm top 20% cơ quan chiếm khoảng 98% snapshot | Top 10 cơ quan là hợp lý; thêm nhóm "Khác" để mẫu số đầy đủ |

## 3. Danh mục KPI dùng trong ba trang

Lấy từ `docs/02_kpi_dictionary.csv` (v0). Số ví dụ là tổng kiểm từ profiling TV2.

| KPI | Tên hiển thị | Đơn vị | Dùng ở | Công thức (ý nghĩa) | Ví dụ 04/2025 | Giới hạn |
|---|---|---|---|---|---:|---|
| K01 | Monthly Headcount | người | D1, D3 | Số bản ghi Employment trong **một** snapshot | 2.271.969 | Không cộng nhiều tháng |
| K02 | Headcount Change | người | D1, D3 | K01(t) − K01(t−1), cùng phạm vi lọc | −17.223 | Thiếu kỳ trước: BLANK |
| K03 | Headcount MoM | % | D1, D3 | K02 / K01(t−1) | −0,75% | Mẫu số 0 hoặc thiếu: BLANK |
| K04 | Agency Share | % | D1 | HC cơ quan / HC mọi cơ quan, cùng kỳ | VA ≈ 20,76% | Mẫu số bỏ lọc cơ quan, giữ các lọc khác |
| K05 | Group Share | % | D1, phần dự kiến | HC nhóm / HC mọi nhóm cùng chiều và kỳ | Chưa bật | Chưa có chiều nghề/địa điểm/cấp bậc trong Mart hiện tại |
| K06 | Accessions Count | lượt | D2 | Số bản ghi Accessions của kỳ báo cáo đã chọn | 7.153 | Không suy ra "tuyển mới" |
| K07 | Separations Count | lượt | D2 | Số bản ghi Separations của kỳ báo cáo đã chọn | 24.088 | Không suy ra "tự nguyện" |
| K08 | Event Difference | lượt | D2 | K06 − K07, cùng kỳ báo cáo | −16.935 | Không gọi là net headcount |
| K09 | Growth/Decline Contribution | người | D3, phần dự kiến | Xếp hạng HC nhóm(t) − HC nhóm(t−1), chỉ Employment | Tạm ẩn | Chỉ bật khi xử lý nhóm vắng kỳ/Unknown và đối soát tổng bằng K02 |
| K10 | DQ Coverage | % | D1–D3 (chú thích) | Khớp đúng một khóa tham chiếu chính thức / eligible theo file và trường | 04/2025: BLANK | Chỉ VERIFIED/COMPLETE; eligible 0: BLANK. Cột dw_* không phải tỷ lệ chính thức |

Số tổng kiểm dùng cho đối soát (đối chiếu `monthly_trends.csv`, TV2):

| Kỳ | Employment (K01) | Δ so tháng trước (K02) | MoM % (K03) | Accessions (K06) | Separations (K07) | K08 |
|---|---:|---:|---:|---:|---:|---:|
| 202503 | 2.289.192 | BLANK | BLANK | 4.862 | 22.061 | −17.199 |
| 202504 | 2.271.969 | −17.223 | −0,7524% | 7.153 | 24.088 | −16.935 |
| 202505 | 2.255.056 | −16.913 | −0,7444% | 8.813 | 26.415 | −17.602 |
| 202506 | 2.241.780 | −13.276 | −0,5887% | 9.954 | 19.947 | −9.993 |

## 4. Quy ước chung cho mô hình, định dạng và trình bày

### 4.1. Phạm vi được duyệt theo DDL main sau PR #60

Power BI nhận **ba Dimension và bốn Mart** trong [dump G3](../handoff/TV3_G3/README.md), SHA-256 `3b467c00…`. Ba Fact chi tiết ở DW phục vụ đối soát; không nằm trong dump Power BI.

| Bảng | Grain / vai trò | Dùng ở |
|---|---|---|
| `mart.workforce_monthly` | Tháng snapshot × agency; `headcount` | D1, D3; K01–K04 |
| `mart.personnel_flows_monthly` | Tháng báo cáo × agency; Accessions/Separations/hiệu lượt | D2; K06–K08 toàn category |
| `mart.personnel_flows_category_monthly` | Tháng báo cáo × agency × family × category; `events` | D2 theo loại hành động |
| `mart.dq_coverage_monthly` | Tháng × family × lookup_field | K10 chính thức và chú thích chất lượng; dw_* hiển thị riêng |
| `dw.dim_month` | `month_key`; năm → tháng | Chung; slicer chỉ 202503–202506, không xóa các tháng hiệu lực khác khỏi Dimension |
| `dw.dim_agency` | UNIQUE `(month_key, agency_code)`; key 0 Unknown | Chung; so giữa kỳ phải dùng **agency_code**, không dùng key riêng tháng hoặc nhãn có thể đổi |
| `dw.dim_action_category` | UNIQUE `(month_key, family, category_code)` | Chỉ category Mart; luôn tách family |

Tám quan hệ Single từ Dimension đến Mart: Month nối bốn Mart; Agency nối workforce/flows/category; Category nối category Mart. Không nối Mart–Mart. K10 không có agency_key, không bị lọc cơ quan/category và phải ghi rõ phạm vi này.

Employment mặc định **tháng snapshot**; event mặc định **tháng báo cáo**. Tháng hiệu lực có trong Fact nhưng **chưa có trong Mart bàn giao**, không bật slicer/góc nhìn hiệu lực trong bản hiện tại. Nghề, địa điểm, pay plan + grade và các hierarchy chưa xác minh đều chưa bật. Không dùng grade đơn lẻ làm FK.

Key 0 vẫn được giữ trong tổng. Baseline của dump mới không còn dòng Agency/Category Unknown; đây không phải quy tắc loại Unknown cho kỳ mới. Không đổi nhãn dẫn xuất PARTIAL/REVIEWED_TV2 thành VERIFIED.

### 4.2. Định dạng hiển thị

| Mục | Quy ước |
|---|---|
| Đơn vị | Hiển thị rõ `người`, `lượt` hoặc `%` ở tiêu đề card/trục |
| Số nguyên | Có dấu phân cách hàng nghìn, ví dụ `2,271,969` hoặc `2.271.969` theo locale của báo cáo (chọn một kiểu và dùng nhất quán) |
| Phần trăm | 2 chữ số thập phân cho MoM (ví dụ `−0,75%`) |
| Nhãn kỳ | Luôn ghi kỳ đang chọn trong tiêu đề, ví dụ "Headcount tháng 04/2025" |
| BLANK | Hiển thị `—` kèm tooltip "Chưa có kỳ trước để so sánh" |
| Last refresh | Ghi ngày làm mới dữ liệu ở chân trang |
| Chú giải | Mỗi trang có hộp "Cách đọc" giải thích snapshot, lượt và giới hạn 4 kỳ |
| Màu | Một bảng màu chung cho ba trang; màu xanh cho chỉ số tăng/tốt, đỏ cho giảm/cảnh báo, xám cho Unknown/REDACTED |

### 4.3. Điều hướng chung

- Thanh điều hướng giữa D1, D2, D3 ở đầu trang.
- Slicer **Tháng** đồng bộ giữa D1 và D3 (snapshot). D2 có slicer **Tháng báo cáo** riêng, dùng cùng `dim_month` nhưng gắn nhãn rõ.
- Mỗi trang có nút "Xóa bộ lọc".

---

## 5. D1 — Workforce Overview

### 5.1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Persona | Lãnh đạo hoạch định nhân lực cấp cơ quan, cần nhìn quy mô và cơ cấu trong một màn hình |
| Câu hỏi quản trị | (1) Tháng đang chọn có bao nhiêu bản ghi nhân sự và thay đổi bao nhiêu so với tháng trước? (2) Cơ quan nào chiếm tỷ trọng lớn? (3) Cơ cấu theo nghề nghiệp/cấp bậc ra sao (nếu mã được xác minh)? Địa lý chưa đưa vào vì dữ liệu địa điểm bị `REDACTED` nhiều. |
| KPI | K01, K02, K03, K04, K05 |
| Kỳ thời gian | `snapshot_yyyymm` (một tháng được chọn; đường xu hướng hiển thị từng tháng riêng) |
| Slicer | Tháng; Cơ quan; Nghề nghiệp (chỉ khi `verified`); Cấp bậc (theo pay plan + grade). Địa điểm **không** đưa vào slicer chính vì `REDACTED` khoảng 46% |
| Nguồn | `fact_employment_snapshot` |

### 5.2. Bố cục đã duyệt

![Wireframe D1 đã chỉnh khi review](../diagrams/10_wireframe_D1.svg)

Đây là bản phác thiết kế. Các giá trị minh họa đã đối chiếu số nguồn; ảnh không phải dashboard Power BI đã chạy. PNG v0 của TV4 được giữ trong `diagrams/` làm lịch sử; ưu tiên SVG này khi triển khai.

### 5.3. Biểu đồ và tương tác

| Thành phần | Loại biểu đồ | Đo | Ghi chú |
|---|---|---|---|
| Card KPI | Card | K01, K02, K03 | K03 có định dạng điều kiện (mục 8) |
| Xu hướng 4 kỳ | Đường (line) | K01 theo `dim_month` | Chỉ nhận xét ngắn hạn; không dự báo |
| Top cơ quan | Cột ngang (bar), top 10 | K01 theo `dim_agency`; nhãn K04 | Có nhóm "Khác" nếu cần mẫu số đủ |
| Cơ cấu nâng cao | Cột xếp chồng 100% (chưa bật) | K05 | Chờ chiều phục vụ/audit; bản hiện tại chỉ có cơ cấu agency K04 |
| Bản đồ | (bỏ) | | **Chưa khả thi:** `duty_station` bị `REDACTED` khoảng 46% mỗi kỳ và có khoảng 17.000 mã; chỉ làm lại khi có ánh xạ địa điểm được TV2 xác minh |
| Drill-down | Hierarchy cơ quan → ... | | **Chỉ khi** có quan hệ cha–con chính thức |

**Tooltip:** "Headcount = số bản ghi Employment của một snapshot (cuối tháng). Không cộng các tháng. Một bản ghi không đồng nghĩa một người duy nhất qua các tháng."

### 5.4. DAX dự kiến và bộ lọc

```dax
Headcount = IF ( HASONEVALUE ( dim_month[month_key] ), SUM ( workforce_monthly[headcount] ), BLANK () )
Headcount Change = IF ( ISBLANK ( [Headcount] ) || ISBLANK ( [Headcount Prev] ), BLANK (), [Headcount] - [Headcount Prev] )
Headcount MoM % = DIVIDE ( [Headcount Change], [Headcount Prev] )
Agency Share = DIVIDE ( [Headcount], CALCULATE ( [Headcount], REMOVEFILTERS ( dim_agency ) ) )
```

`Headcount Prev` tìm **tháng lịch liền trước**, bỏ lọc Month hiện tại, giữ tập `agency_code` đã chọn rồi đo SUM headcount. Thiếu kỳ đó phải BLANK, không nhảy qua khoảng trống đến kỳ cũ hơn. Chỉ lọc agency bằng mã ổn định. DAX trên là đặc tả; triển khai và nghiệm thu chạy thật thuộc các task tuần sau, chưa PASS trong L4-02.

### 5.5. SQL đối chiếu

Dùng [SQL KPI G3](../sql/07_g3_kpi.sql) và [SQL tham chiếu dashboard](../sql/08_dashboard_reference.sql), cùng tháng và agency_code với DAX. K01/K02/K03 lấy workforce; K04 bỏ đúng bộ lọc agency ở mẫu số và giữ kỳ. Kiểm 202504 toàn bộ: 2.271.969, −17.223 và khoảng −0,75%; 202503 K02/K03 phải BLANK. Ca một agency AF: 171.750 → 170.447, chênh −1.303. SQL tham chiếu đã có; TV5 vẫn phải đối soát DAX thật.

### 5.6. Câu chuyện dự kiến (storytelling)

| Bước | Nội dung |
|---|---|
| Bối cảnh/quyết định | Người hoạch định nhân lực cần biết quy mô hiện tại và mức thay đổi ngắn hạn trước khi xem xét nơi cần chú ý |
| Câu hỏi | Quy mô tháng 04/2025 là bao nhiêu và thay đổi thế nào so với tháng 03? |
| Bộ lọc | Tháng = 202504; không lọc cơ quan (toàn bộ) |
| Chỉ số/biểu đồ | K01, K02, K03; đường 4 kỳ; top cơ quan |
| So sánh | Tháng 04 so tháng 03; sau đó lọc một cơ quan lớn so với toàn bộ |
| Insight (dự kiến, chờ pipeline) | Headcount giảm ở cả ba kỳ liên tiếp theo số tổng kiểm (−0,75%, −0,74%, −0,59%); cơ quan lớn nhất (`VA`) chiếm khoảng 20,8% mỗi kỳ |
| Đề xuất / câu hỏi tiếp | Chuyển sang D3 để xem nhóm nào đóng góp vào mức giảm; chưa kết luận nguyên nhân |
| Giới hạn | Chỉ 4 kỳ, không đủ để nói xu hướng dài hạn hay mùa vụ |

---

## 6. D2 — Personnel Flows

### 6.1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Persona | Cán bộ theo dõi biến động nhân sự, cần biết lượt tiếp nhận/rời cơ quan theo kỳ và theo loại |
| Câu hỏi quản trị | (1) Mỗi kỳ có bao nhiêu lượt Accessions và Separations? (2) Loại hành động nào chiếm nhiều nhất? (3) Cơ quan nào phát sinh nhiều lượt nhất? |
| KPI | K06, K07, K08 (và chú thích K10 nếu có) |
| Kỳ thời gian | `report_month` mặc định. Tháng hiệu lực là phần dự kiến, chưa bật vì Mart không có trường này |
| Slicer | Tháng báo cáo; Cơ quan; Loại Accessions; Loại Separations |
| Nguồn | `fact_accessions`, `fact_separations` (hai Fact riêng, không nối với nhau) |

### 6.2. Bố cục đã duyệt

![Wireframe D2 đã chỉnh khi review](../diagrams/10_wireframe_D2.svg)

Đây là bản phác thiết kế. Các giá trị minh họa đã đối chiếu số nguồn; ảnh không phải dashboard Power BI đã chạy. PNG v0 của TV4 được giữ trong `diagrams/` làm lịch sử; ưu tiên SVG này khi triển khai.

### 6.3. Biểu đồ và tương tác

| Thành phần | Loại biểu đồ | Đo | Ghi chú |
|---|---|---|---|
| Card KPI | Card | K06, K07, K08 | K08 hiển thị kèm nhãn "lượt" |
| So sánh theo tháng | Cột ghép (clustered column) | K06 và K07 theo `report_month` | Ghi rõ kỳ báo cáo |
| Theo loại hành động | Cột ngang | K06 hoặc K07 theo category | Diễn giải theo codebook; không gán nghĩa ngoài codebook |
| Theo cơ quan | Bảng hoặc cột | K06, K07 theo `dim_agency` | Mỗi measure tính trên Fact của nó |
| Tháng hiệu lực | Trang tooltip hoặc trang phụ | K06/K07 theo `dim_effective_month` | Nhãn bắt buộc "theo tháng hiệu lực" |

**Tooltip:** "Số liệu theo **tháng báo cáo** (tháng của file). Tháng hiệu lực của hành động có thể khác. Theo profiling của TV2, trong file 202504 có 7.110 trong 7.153 bản ghi Accessions (99,4%) và 24.027 trong 24.088 bản ghi Separations (99,75%) có tháng hiệu lực trùng tháng file. Trong cả 4 kỳ có 593 bản ghi (269 Accessions, 324 Separations) có tháng hiệu lực khác tháng file; chưa có dấu thời gian gửi nên không kết luận là nộp chậm."

### 6.4. DAX dự kiến

```dax
Accessions = CALCULATE ( SUM ( personnel_flows_category_monthly[events] ), personnel_flows_category_monthly[family] = "accessions" )
Separations = CALCULATE ( SUM ( personnel_flows_category_monthly[events] ), personnel_flows_category_monthly[family] = "separations" )
Event Difference = IF ( ISBLANK ( [Accessions] ) && ISBLANK ( [Separations] ), BLANK (), [Accessions] - [Separations] )
```

Trong biểu đồ theo category phải lọc family tương ứng, dùng mã/nhãn category ổn định giữa tháng, không chọn category_key riêng một kỳ rồi dùng cho nhiều kỳ. Hai selector loại Accessions/Separations phải được cấu hình tương tác đúng phía; ghi rõ card nào bị lọc. Khi không lọc category, tổng phải bằng flows Mart và K06/K07. Không bật measure tháng hiệu lực khi model chỉ có Mart tháng báo cáo. Chưa nghiệm thu DAX thực thi ở task thiết kế này.

### 6.5. SQL đối chiếu

[SQL tham chiếu](../sql/08_dashboard_reference.sql) và [bảng category](../reports/week4/sql_reference/K06_K07_CATEGORY.csv) tách family, nhóm theo tháng báo cáo và category. Tổng theo category phải quay về 7.153 Accessions / 24.088 Separations tháng 04; K08 −16.935 lượt. Giữ key 0 trong tổng. Thiếu dữ liệu không tự biến thành 0 bằng COALESCE; cần phân biệt tháng không có dữ liệu với zero đã được xác nhận.

### 6.6. Câu chuyện dự kiến

| Bước | Nội dung |
|---|---|
| Bối cảnh/quyết định | Cán bộ theo dõi biến động muốn biết nơi phát sinh nhiều lượt hành động để chọn điểm cần kiểm tra thêm |
| Câu hỏi | Tháng báo cáo 04/2025 có bao nhiêu lượt tiếp nhận và rời cơ quan, chủ yếu thuộc loại nào? |
| Bộ lọc | Tháng báo cáo = 202504 |
| Chỉ số/biểu đồ | K06, K07, K08; cột theo loại hành động; top cơ quan |
| So sánh | Chuyển qua các tháng 03–06 |
| Insight (dự kiến, chờ pipeline) | Số lượt Separations lớn hơn Accessions ở cả bốn kỳ theo số tổng kiểm (04/2025: 24.088 so với 7.153); loại hành động chiếm nhiều nhất: `[điền sau khi chạy]` |
| Đề xuất / câu hỏi tiếp | Xem loại hành động nào chiếm nhiều theo codebook; không kết luận "nghỉ việc" hay "tuyển mới" nếu codebook chưa nói |
| Giới hạn | K08 không bằng thay đổi headcount; mỗi lượt là một bản ghi hành động, không phải một người duy nhất |

---

## 7. D3 — Workforce Changes (OLAP)

### 7.1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Persona | Chuyên viên HR analytics, cần so sánh hai snapshot và đi sâu vào nhóm đóng góp nhiều nhất |
| Câu hỏi quản trị | (1) Nhóm (cơ quan, nghề nghiệp, cấp bậc) nào đóng góp nhiều nhất vào mức tăng/giảm giữa hai kỳ? (2) Cấu trúc nhóm thay đổi thế nào? (3) Nơi nào cần điều tra thêm? |
| KPI | K01 hai kỳ, K02, K03; K09 tạm ẩn |
| Kỳ thời gian | `snapshot_yyyymm`, kỳ hiện tại và kỳ liền trước (cùng định nghĩa) |
| Slicer | Tháng snapshot hiện tại và agency_code. Nghề/cấp bậc chưa bật |
| Nguồn | `fact_employment_snapshot` |

### 7.2. Bố cục đã duyệt

![Wireframe D3 đã chỉnh khi review](../diagrams/10_wireframe_D3.svg)

Đây là bản phác thiết kế. Các giá trị minh họa đã đối chiếu số nguồn; ảnh không phải dashboard Power BI đã chạy. PNG v0 của TV4 được giữ trong `diagrams/` làm lịch sử; ưu tiên SVG này khi triển khai.

### 7.3. Biểu đồ và tương tác

| Thành phần | Loại biểu đồ | Đo | Ghi chú |
|---|---|---|---|
| Card KPI | Card | K02, K03 | |
| Top tăng/giảm | Hai cột ngang, tạm ẩn | K09 chỉ Employment | Chờ xử lý nhóm vắng kỳ và đối soát đầy đủ tổng đóng góp |
| Heatmap | Matrix với định dạng điều kiện | K02 theo cơ quan x nghề nghiệp/cấp bậc | Chỉ dùng chiều `verified` |
| Bảng hai kỳ | Bảng | HC kỳ trước, HC kỳ này, K02/K03 theo agency_code | Nhóm thiếu một kỳ: BLANK và trạng thái thiếu, không xếp hạng |
| Drill-through | Trang chi tiết cơ quan | Một agency_code → chuỗi snapshot của cơ quan đó | Thiết kế dự kiến, không khẳng định hierarchy nghề/cấp bậc chưa có |
| Roll-up/Drill-down | Hierarchy | | Chỉ khi hierarchy có thật |

**Tooltip:** "Thay đổi là hiệu hai snapshot cùng phạm vi lọc. Không cho biết nguyên nhân (không có lịch sử từng nhân viên)."

### 7.4. DAX dự kiến

Tái dùng `Headcount`, `Headcount Prev`, `Headcount Change`, `Headcount MoM %` của D1 trong ngữ cảnh **agency_code**. Không lấy Accessions/Separations để tính K09. Nếu một agency thiếu dữ liệu ở một kỳ, để BLANK và hiện trạng thái, chưa suy thành 0. K09 và RANKX chưa bật cho đến khi quy tắc nhóm vắng kỳ/Unknown và kiểm tổng đóng góp đã được nghiệm thu.

### 7.5. SQL đối chiếu thiết kế D3

```sql
WITH c AS (SELECT agency_code, SUM(headcount) hc FROM mart.workforce_monthly WHERE month_key=202504 GROUP BY 1),
     p AS (SELECT agency_code, SUM(headcount) hc FROM mart.workforce_monthly WHERE month_key=202503 GROUP BY 1)
SELECT COALESCE(c.agency_code,p.agency_code) agency_code,
       p.hc hc_prev, c.hc hc_cur,
       CASE WHEN p.hc IS NOT NULL AND c.hc IS NOT NULL THEN c.hc-p.hc END change,
       CASE WHEN p.hc IS NULL OR c.hc IS NULL THEN 'MISSING_ONE_PERIOD' ELSE 'BOTH_PERIODS' END period_status
FROM c FULL JOIN p ON c.agency_code=p.agency_code;
```

COALESCE chỉ ghép **mã cơ quan**, không đổi headcount thiếu thành 0. Chỉ bật K09 khi nhóm đã được xác minh là rời nhau, bao phủ đủ và tổng đóng góp về K02; nếu còn nhóm thiếu kỳ thì ghi phần chưa đối soát, không tuyên bố đã khớp toàn bộ.

### 7.6. Câu chuyện dự kiến

| Bước | Nội dung |
|---|---|
| Bối cảnh/quyết định | Chuyên viên HR analytics cần xác định nơi tập trung mức giảm để quyết định phân tích tiếp |
| Câu hỏi | Nhóm nào đóng góp nhiều nhất vào mức giảm headcount từ 03 sang 04/2025? |
| Bộ lọc | Tháng = 202504; lần lượt lọc theo cơ quan lớn nhất, rồi nghề nghiệp và cấp bậc nếu `verified` |
| Chỉ số/biểu đồ | K01 hai kỳ, K02/K03 và bảng agency hai kỳ; K09/heatmap là phần chờ |
| So sánh | Snapshot hiện tại và kỳ trước |
| Insight | `[điền sau khi chạy: nhóm đóng góp nhiều nhất, số người, tỷ lệ so với tổng thay đổi]` |
| Đề xuất / câu hỏi tiếp | Nhóm nào cần xem thêm ở kỳ sau; không khẳng định nguyên nhân từ dữ liệu chưa đo |
| Giới hạn | Không có lịch sử từng nhân viên; không suy diễn chuyển cơ quan hay thôi việc |

---

## 8. Cảnh báo bằng DAX và định dạng có điều kiện

Hai ví dụ tối thiểu (ngưỡng do nhóm đặt, **chỉ để minh họa**, không phải quy chuẩn của OPM). Ngưỡng nên đặt trong tham số để dễ chỉnh khi demo.

**Ví dụ 1 — Trạng thái MoM của card K03 (D1, D3):**

```dax
MoM Status =
VAR x = [Headcount MoM %]
RETURN
    SWITCH ( TRUE (),
        ISBLANK ( x ), "Chưa có kỳ trước",
        x <= -0.01,    "Giảm mạnh (ngưỡng minh họa: ≤ −1%)",
        x < 0,         "Giảm nhẹ",
        "Không giảm" )
```

Màu card: đỏ khi "Giảm mạnh", vàng khi "Giảm nhẹ", xanh khi "Không giảm", xám khi BLANK. Với số tổng kiểm hiện có (−0,75% ở 04/2025) card sẽ ở mức "Giảm nhẹ".

**Ví dụ 2 — Biểu tượng cho bảng xếp hạng thay đổi theo nhóm (D3):**

```dax
Group Trend Icon =
VAR g = [Headcount MoM %]
VAR overall = CALCULATE ( [Headcount MoM %], REMOVEFILTERS ( dim_agency ) )
RETURN
    SWITCH ( TRUE (),
        ISBLANK ( g ), "—",
        g < overall - 0.005, "▼ giảm nhanh hơn mức chung (ngưỡng minh họa: 0,5 điểm %)",
        g > overall + 0.005, "▲ tốt hơn mức chung",
        "● gần mức chung" )
```

Báo cáo trong tài liệu thuyết minh: các trường hợp BLANK, mẫu số 0 và thiếu kỳ trước.

## 9. Bộ test đối soát SQL–DAX (đề xuất, ít nhất 10)

Chuẩn "ít nhất 10 test" là chuẩn nhóm tự đặt. Giá trị kỳ vọng lấy từ profiling TV2 (REVIEW), TV5 sẽ kiểm độc lập trước khi PASS. Nguồn đối soát ghi trong `reports/week4/sql_dax_reference.csv` sau khi có pipeline.

| Mã | KPI | Bộ lọc | Kỳ vọng (từ profiling TV2) | Ghi chú |
|---|---|---|---:|---|
| T01 | K01 | Tháng 202503 | 2.289.192 | |
| T02 | K01 | Tháng 202504 | 2.271.969 | |
| T03 | K01 | Tháng 202506 | 2.241.780 | |
| T04 | K02 | 202504 | −17.223 | |
| T05 | K03 | 202504 | −0,7524% | |
| T06 | K02 | 202503 | BLANK | Kỳ đầu, không có kỳ trước |
| T07 | K04 | Cơ quan `VA`, 202504 | ≈ 20,7582% | Mẫu số bỏ lọc cơ quan |
| T08 | K06 | Tháng báo cáo 202504 | 7.153 | |
| T09 | K07 | Tháng báo cáo 202504 | 24.088 | |
| T10 | K08 | 202504 | −16.935 | Không bằng K02 |
| T11 | K08 | 202506 | −9.993 | 9.954 − 19.947 |
| T12 | K06 | Cơ quan `IN`, 202504 | 1.553 | Top cơ quan Accessions tháng 04 theo profiling |
| T13 | Tổng nhóm, trước khi bật K09 | Tổng thay đổi theo cơ quan 03→04 | −17.223 nếu đủ phạm vi | Chưa PASS: phải xử lý nhóm vắng kỳ, không tự đặt 0 |
| T14 | K01 | Không chọn tháng hoặc chọn nhiều tháng | BLANK | Không cộng bốn snapshot |

## 10. Phần chưa bật và phụ thuộc còn lại

| Nội dung | Trạng thái và người xử lý |
|---|---|
| K05, nghề/địa điểm/cấp bậc, hierarchy | Chưa có chiều phục vụ trong Mart; TV2/TV3/TV4 chốt tại L4-04 và các task triển khai. Không cản nghiệm thu bản thiết kế tối thiểu tháng/agency |
| K09 | Tạm ẩn đến khi xử lý nhóm vắng kỳ/Unknown và TV5 kiểm tổng |
| K10 và SQL–DAX | Backend đã có; nghiệm thu hiển thị/đối soát độc lập tại #52/#54/#39, không chốt trong L4-02 |
| Thiết kế logic/catalog, SCD | Chốt riêng L4-04/L4-05; không gọi month-scoped Dimension là SCD2 khi chưa có quyết định |
| Public | **Hoãn đến khi dự án hoàn thiện**, TV1 tái xác nhận 30/11/2026. #36 vẫn chưa kiểm/PASS |

## 11. Kết luận nghiệm thu L4-02

- [x] Mỗi trang có persona, câu hỏi, KPI, kỳ đo, bộ lọc, cách đọc, biểu đồ, tương tác và hướng đối soát.
- [x] D1 đọc một snapshot; D2 đọc lượt theo tháng báo cáo; D3 so hai snapshot.
- [x] Ba SVG đã sửa rõ phạm vi hiện tại; không bật slicer chưa có Dim/Mart, không dùng chân trang snapshot cho D2.
- [x] Không nối Fact–Fact; K08 khác K02; K09 chỉ Employment và đang ẩn.
- [x] TV1 chốt qua Codex theo yêu cầu ngày 30/11/2026, sau các chỉnh sửa được liệt kê trong [biên bản review](../reports/TV4_week1_review_20261130.md).

Đạt **thiết kế tuần 1**; không phải nghiệm thu PBIX, DAX chạy thật, ba dashboard cuối hoặc công bố.

## 12. Bản vẽ và lịch sử

Bản dùng triển khai: [D1 SVG](../diagrams/10_wireframe_D1.svg), [D2 SVG](../diagrams/10_wireframe_D2.svg), [D3 SVG](../diagrams/10_wireframe_D3.svg). PNG gốc do TV4 nộp giữ nguyên trong `diagrams/`; các phần nghề/cấp bậc/bản đồ/K09 trong PNG thuộc dự kiến, không phải phần đã bật. Không dùng PNG D2 cũ với chân trang snapshot làm hướng dẫn hiện hành.

## 13. Lịch sử thay đổi

| Ngày | Thay đổi | Người |
|---|---|---|
| 19/11/2026 | Soạn v0: ba trang, KPI, DAX/SQL dự kiến, bộ test, ngưỡng minh họa | TV4 |
| 19/11/2026 | v0.1: theo bàn giao G2 của TV2 (PR #42): thêm mục 2.1 giới hạn dữ liệu, `dim_grade` theo pay plan + grade, bỏ bản đồ D1 và bỏ Địa điểm khỏi slicer chính, thêm 593 bản ghi lệch tháng vào tooltip D2, tên schema theo repo | TV4 |
| 22/11/2026 | v0.2: mục 4 theo DDL/Mart thật của TV3 (PR #43): `dim_action_category`, `mart.workforce_monthly`, `mart.personnel_flows_monthly`; DAX dùng bảng Mart; SQL dùng `SUM(count_value)`; ghi giới hạn Mart (không có category/tháng hiệu lực, agency theo tháng, Unknown) | TV4 |

| 30/11/2026 | v0.3: TV1/Codex review tuần 1, chỉnh kỳ D2, K09, phạm vi Mart/Unknown/K10 và ba SVG; public vẫn hoãn | TV1/Codex theo yêu cầu; kế thừa TV4 |
