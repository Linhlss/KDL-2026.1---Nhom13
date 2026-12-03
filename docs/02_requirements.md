# Yêu cầu dashboard D1–D3 · Nhóm 13

**TV1 bàn giao cho TV4 (dựng báo cáo) và TV5 (kiểm số).** Người dùng là chuyên viên phân tích nhân lực cấp cơ quan: xem quy mô, tìm nơi tăng/giảm để kiểm tra tiếp và đọc lượt hành động trong cùng kỳ. Đây là đặc tả yêu cầu. L4-06 đã được nghiệm thu MVP theo ảnh ngày 02/12/2026; đặc tả không chứng minh toàn bộ D1–D3 hoặc QA TV5 đã hoàn thành.

| Trang / điểm nghiệp vụ | Câu hỏi và thao tác | TV4 cần dựng |
|---|---|---|
| **D1 — Quy mô và cơ cấu** (A04–A05) | Chọn **một tháng snapshot**: Có bao nhiêu người, tập trung ở đâu? | Card **K01** và thanh theo cơ quan (**K04**: tỷ trọng trên toàn bộ cơ quan cùng kỳ, gồm `Unknown`). Dùng `mart.workforce_monthly`; luôn hiện tháng, đơn vị **người/%** và nhóm chưa gắn được mã/nhãn đủ điều kiện (`Unknown`). |
| **D2 — Tiếp nhận và rời cơ quan** (A06–A08) | Chọn **tháng báo cáo**: Có bao nhiêu lượt tiếp nhận và rời cơ quan, cơ quan nào cần xem thêm? | Hai cột Accessions/Separations và card **K06, K07, K08 = K06 − K07**; đơn vị **lượt**. Lấy số trực tiếp từ `mart.personnel_flows_monthly`; không dùng bảng xuất ghép bắt đầu từ Employment vì có thể thiếu nhóm chỉ có hành động. |
| **D3 — Thay đổi quy mô** (A08) | Chọn **tháng snapshot**, so với tháng liền trước: Tăng/giảm bao nhiêu, nhóm nào cần rà trước? | Card **K02 = K01 tháng này − K01 tháng trước**, **K03 = K02 / K01 tháng trước**. Thêm bảng hai kỳ và chênh theo cơ quan từ `mart.workforce_monthly`. So cùng mã cơ quan đã đối chiếu giữa kỳ; không dùng khóa thay thế riêng từng tháng để ghép. |

**Quy tắc dùng chung.** Thiếu một kỳ thì K02/K03 trống; tháng trước bằng 0 thì K03 trống. Không tự coi nhóm vắng một kỳ là 0. Với D3, tạm ẩn xếp hạng **K09** cho đến khi xử lý nhóm vắng kỳ và `Unknown`, rồi đối soát tổng đóng góp bằng K02. Giữ riêng tháng báo cáo và tháng hiệu lực. Mart hiện ở mức **tháng × cơ quan**: nghề, địa bàn, ngạch/bậc và tháng hiệu lực chỉ bật khi có bảng phục vụ và đã kiểm. D2 theo loại hành động hiện dùng Mart category riêng với đúng family. Không cộng nhiều snapshot thành số người, không gọi mọi Accessions là tuyển mới, không dùng K08 để giải thích nguyên nhân K02.

**Thứ tự TV4 làm.** [#31](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/31): nộp phác thảo ba trang để TV1 duyệt. [#33](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/33): dựng **card K01** trước với [gói tháng 04 của TV3](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/3b30235243e133d9640911b5801da70e349122de/handoff/TV3_G2/README.md); nhận [bản bốn kỳ #44](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/44) để thử D3. Giữ nhãn kỳ/đơn vị, màu tăng/giảm và tooltip giải thích bộ lọc. L4-06 nhận ảnh mô hình/bộ lọc cùng bảng SQL–DAX; không chờ PBIX để chốt MVP theo tiêu chí người dùng ngày 02/12/2026.

**TV5 kiểm tại [#39](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/39).** Cùng phiên bản và bộ lọc, chọn **04/2025, toàn bộ cơ quan gồm `Unknown`**: D1 **2.271.969 người**; D2 **7.153 / 24.088 / −16.935 lượt**; D3 **2.289.192 → 2.271.969; −17.223 người (−0,75%)**. Tháng 03 không có tháng trước nên K02/K03 trống. Với bộ lọc một cơ quan, so lại số bằng SQL đúng Mart và đúng kỳ. Ghi số kỳ vọng/thực tế, SQL, DAX, ảnh và PASS/FAIL; phần chưa chạy giữ `PENDING`. [Mốc SQL bốn kỳ](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/ae34fe69ca4285573b351b861fca432fbd1df2fb/reports/week3/05_kpi_monthly.csv) là bằng chứng TV3, chưa phải QA độc lập.


## Persona và ba câu hỏi quản trị

Các persona dưới đây là vai trò thiết kế dự kiến của nhóm, chưa phải kết quả phỏng vấn người dùng thực tế.

| Persona | Mục tiêu và thao tác chính | Câu hỏi / đầu ra |
|---|---|---|
| Chuyên viên phân tích nhân lực cơ quan | Chọn kỳ và mã cơ quan, đọc quy mô/cơ cấu | D1: có bao nhiêu người, tập trung tại cơ quan nào? K01/K04 |
| Người tổng hợp báo cáo nhân lực | Xem hai họ hành động, tách family/category | D2: có bao nhiêu lượt tiếp nhận/rời cơ quan? K06/K07/K08 |
| Người theo dõi biến động | So hai snapshot cùng phạm vi, tìm nhóm cần rà tiếp | D3: quy mô tăng/giảm bao nhiêu? K02/K03; không suy ra nguyên nhân |

## Yêu cầu chức năng và phi chức năng

[Ma trận FR/NFR và tiêu chí kiểm](02_requirements_traceability.csv) là danh sách chuẩn cho bản này. Đây là yêu cầu sản phẩm, không phải bảng tự báo đã thực thi mọi phép thử.

### FR

| ID | Yêu cầu | Tiêu chí kiểm |
|---|---|---|
| FR01 | Chỉ chọn một snapshot cho D1/D3, một tháng báo cáo cho D2. Hiện kỳ và đơn vị trên trang. | Đổi tháng và đối chiếu SQL cùng kỳ; thiếu tháng trước thì K02/K03 trống. |
| FR02 | Lọc/so sánh bằng agency_code ổn định, giữ agency_key theo từng tháng. | AF 202503–202504: 171.750 và 170.447 người, K02 = −1.303. |
| FR03 | D1 hiển thị K01 và K04, gồm Unknown trong tổng. Mẫu số K04 bỏ đúng filter Agency. | 202504 toàn kỳ: K01 = 2.271.969 người; tổng tỷ trọng cùng phạm vi bằng 100%. |
| FR04 | D2 tính K06/K07/K08 từ hai họ event tổng hợp riêng. Khi lọc category dùng Mart có category_key và đúng family. | 202504: K06 = 7.153, K07 = 24.088, K08 = −16.935 lượt; cộng category khớp tổng. |
| FR05 | D3 tính K02/K03 giữa hai tháng lịch liền trước, theo cùng agency_code và phạm vi. | 202504: −17.223 người, xấp xỉ −0,75%; 202503 thiếu kỳ trước nên trống. |
| FR06 | Giữ key 0 trong tổng. Phân biệt thiếu/không tra được/REDACTED, giữ mã gốc và trạng thái lookup. | Fixture Unknown vẫn có trong tổng; không biến REDACTED hoặc thiếu dữ liệu thành 0. |
| FR07 | K10 chính thức chỉ có khi reference VERIFIED/COMPLETE và mẫu số > 0. Tách tỷ lệ lookup DW. | Reference PARTIAL hoặc eligible = 0 cho kết quả BLANK, không dùng tỷ lệ DW thay thế. |
| FR08 | K05 theo nghề/địa điểm/pay plan–grade chưa bật; K09 tạm ẩn. Tháng hiệu lực chưa có slicer trên Mart hiện tại. | Không có slicer/heatmap hoặc nhận xét nguyên nhân từ các chiều chưa triển khai. K08 không thay K02. |

### NFR

| ID | Yêu cầu | Tiêu chí kiểm |
|---|---|---|
| NFR01 | Mỗi lần nạp ghi file/version/SHA-256, code revision, run_id; mỗi dòng Fact truy được ODS bằng file_id và source_row_ordinal. | Đối chiếu inventory, audit và FK lineage; cùng input có cùng số liệu. |
| NFR02 | Số dòng Source–Staging–ODS–Fact giữ nguyên cho file đã nạp; rerun cùng file/hash không tạo bản ghi thừa. | So count từng họ/từng kỳ, kiểm PK/FK và kết quả SKIPPED của rerun. |
| NFR03 | Phân biệt người của snapshot và lượt hành động; hiện kỳ, đơn vị và hạn chế nguồn. | Kiểm nhãn trên ảnh D1–D3 và đối chiếu KPI Dictionary, không diễn giải K08 là thay đổi headcount. |
| NFR04 | Power BI dùng Dimension và Mart tổng hợp theo gói được chọn. Public tiếp tục hoãn theo quyết định của người dùng. | Kiểm danh sách bảng model và dump; chưa nghiệm thu công bố hoặc dữ liệu cấp bản ghi trên public. |
| NFR05 | Có DDL, SQL tham chiếu, lệnh restore, phiên bản dữ liệu và ảnh có bộ lọc. | L4-06 nhận ảnh model/total/AF và bảng SQL–DAX theo tiêu chí đã chốt; QA TV5 theo task riêng. |
| NFR06 | Khi báo cáo hiệu năng, đo trước/sau trên cùng query, dữ liệu và cấu hình; ghi thời gian, kế hoạch và số lần chạy. | Đối chiếu benchmark/runbook; không tự đặt hoặc công bố SLA chưa đo. |

## Cây yêu cầu và bàn giao slide

[Cây yêu cầu tổng chỉnh sửa được](../diagrams/02_requirements_tree.drawio) nối ba câu hỏi D1–D3 với FR01–FR08 và các yêu cầu dùng chung NFR01–NFR06. [Bản xem nhanh](../diagrams/02_requirements_tree.svg).

Khối slide [TV1 C01–C02 và III.1–III.3](../reports/TV1_C01_C02_III1_III3.pptx) trình bày bài toán, persona, FR/NFR, cây yêu cầu và nguồn/ERD tái cấu trúc. Phần nguồn/EDA chi tiết tiếp nối bằng khối C03–C05 của TV2. Nội dung FR/NFR được bổ sung bởi Codex theo yêu cầu hoàn thiện/review của người dùng ngày 02/12/2026, dựa trên phạm vi và KPI nhóm đã có.
