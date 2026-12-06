# Phạm vi và các quyết định của Nhóm 13

**L1-01: DONE/PASS phần phạm vi và bảng công việc, review ngày 30/11/2026.** TV1 chốt qua Codex theo yêu cầu trong hội thoại; không ghi TV4 hoặc thành viên khác đã ký thay. Bản gốc TV1 soạn 11/11/2026; các ngày này là ngày ghi nhận tài liệu, không phải ngày khởi động hoặc ngày giảng viên trả lời.

Nguồn nghiệm thu và phần còn mở: [biên bản L1-01](../reports/L1_01_review_20261130.md). Thông báo học kỳ/hạn nộp/lịch thực tế **chưa xác minh**, tiếp tục tại [#64](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/64), không bị mất khi chốt #1.

## 1. Nhóm đang xây gì và vì sao?

Dữ liệu nhân lực liên bang Mỹ được công bố thành các file theo tháng. Người phân tích khó nhìn ngay quy mô, nơi tập trung nhân lực và biến động nếu chỉ đọc từng file rời. Nhóm tổ chức lại nguồn, kiểm số và tạo báo cáo để chuyên viên phân tích nhân lực trả lời ba câu hỏi dưới đây. Persona này do nhóm chọn để thiết kế, chưa phải khách hàng đã được phỏng vấn.

| Dashboard | Câu hỏi | Nguồn và kỳ đo | Phạm vi triển khai đã chọn |
|---|---|---|---|
| D1 — Quy mô và cơ cấu | Tháng đang chọn có bao nhiêu người, phân bố theo cơ quan ra sao? | Employment, một tháng snapshot | K01/K04 và so kỳ trước K02/K03; nghề/cấp bậc/bản đồ chưa bật khi chưa có chiều phục vụ |
| D2 — Lượt hành động nhân sự | Có bao nhiêu lượt tiếp nhận/rời cơ quan, thuộc loại hành động nào? | Accessions và Separations, mặc định tháng báo cáo | K06/K07/K08; agency và category theo family; không gọi mọi accession là tuyển mới |
| D3 — Thay đổi quy mô | Hai snapshot chênh bao nhiêu; cơ quan nào cần xem thêm? | Hai snapshot Employment, cùng agency_code/phạm vi | K01 hai kỳ, K02/K03 và bảng hai kỳ; K09 chỉ Employment, tạm ẩn đến khi xử lý nhóm vắng kỳ/Unknown và đối soát tổng |

K10 là chú thích độ phủ kiểm mã theo file/trường: tỷ lệ chính thức chỉ khi VERIFIED/COMPLETE; eligible=0 hoặc chưa xác minh thì BLANK. Các số tra mã DW `dw_*` trình bày riêng. [Đặc tả đã duyệt](10_dashboard_specs.md), [KPI dictionary](02_kpi_dictionary.csv).

## 2. Những quyết định đã có căn cứ

| Quyết định | Nội dung và trạng thái | Owner / căn cứ |
|---|---|---|
| Baseline | 12 Parquet OPM/EHRI, 03–06/2025; Employment v4, Accessions/Separations v5; **301.504.795 byte**, 9.181.290 bản ghi qua các kỳ | TV2/TV5; [inventory có SHA/schema hash](03_source_inventory.csv), [audit độc lập](../reports/qa_tv2_profiling_review.md) |
| Ngưỡng dung lượng | “100M” được giảng viên xác nhận là **100 MB** qua TV1. Baseline vượt ngưỡng; không yêu cầu 100 triệu dòng | TV1; [ghi nhận xác nhận](../evidence/TV1_week1/100MB_confirmation.md) |
| ERD cho mục OLTP | Thầy chấp thuận **mô hình nguồn quan hệ tái cấu trúc** theo xác nhận TV1. Không gọi đây là OLTP gốc OPM | TV1; [R01](../evidence/TV1_week1/R01_confirmation.md). TV2/TV3/TV5 vẫn phải kiểm khóa và quan hệ; chấp thuận không thay bằng chứng PK/FK |
| Stack và số sản phẩm | Python + PostgreSQL, Raw → Staging/ODS → DW 3 Fact → ít nhất 2 Mart → 3 dashboard Power BI. **Hiện đã xây 4 Mart**, không đổi mục tiêu 3 dashboard | TV3/TV4; [DDL](../sql/04_create_marts.sql), [bàn giao aggregate G3](../handoff/TV3_G3/README.md) |
| Năm vai trò | Giữ TV1–TV5 và trách nhiệm như V3; chưa tự thay bằng tên thật | TV1; [phân công V3](../Phan_cong_DW_BI_Nhom13_5_5_tuan_V3.md) |
| Thời gian | **39 ngày tương đối**, Ngày 1 từ mốc khởi động nhóm thống nhất. Ngày bắt đầu, hạn nộp và lịch trình bày thực tế chưa có nguồn | TV1; theo dõi #64. Không lấy ngày sửa file hoặc T0 giao một gói việc làm ngày khởi động dự án |
| Public | **Hoãn đến khi toàn bộ dự án hoàn thiện**, TV1 tái xác nhận 30/11/2026. L4-01 đã đạt thử khả năng; L5-03/#36 chưa kiểm/PASS công bố | TV1/TV4/TV5; [quyết định và checklist](../reports/qa_powerbi_publish.md). Chưa có xác nhận giảng viên miễn public hoặc duyệt phương án thay thế |

## 3. Phân biệt sản phẩm hiện có với phần chưa nghiệm thu

| Luồng | Đã có bằng chứng | Chưa được suy ra / việc còn lại |
|---|---|---|
| Nguồn | Inventory 12 file, dictionary, ERD nháp, taxonomy, audit nguồn và bản lưu tham chiếu | Không phải mọi miền mã lịch sử đều VERIFIED; Duty Stations hiện tại không tự chứng minh đúng kỳ 2025 |
| Xử lý và lưu trữ | Pipeline nạp đủ 12 file, 3 Fact, 4 Mart; log, J06, quality checks, rerun và dump bàn giao | Có hồ sơ chạy và review ETL; chưa nghiệm thu toàn G2/G3 thay QA độc lập TV5 |
| BI | Thiết kế D1–D3 và bus matrix nháp đã nhận; có MVP và ảnh Windows của TV4 | Chưa hoàn thành 3 dashboard cuối; catalog/SCD L4-04 còn DOING ở #63; SQL–DAX độc lập còn #39/#54; PR48 vẫn review riêng |
| QA | TV5 đã hoàn thành test plan và audit nguồn tuần 1; có kiểm prototype/ERD một phần | Không nhận mẫu kiểm là PASS full pipeline, mọi business FK, benchmark độc lập hoặc public |
| Cập nhật dữ liệu | Có kiểm baseline/version/hash và chạy lại không trùng trong pipeline hiện tại | **Chưa triển khai tự phát hiện kỳ mới từ nguồn ngoài.** `fetch_baseline.py` tải theo inventory khóa sẵn, không phải bộ tự tìm kỳ mới |

Ví dụ tháng 04/2025: Employment 2.271.969, tháng 03 là 2.289.192, chênh **−17.223 người**. Accessions 7.153, Separations 24.088, chênh **−16.935 lượt**. Đây là hai phép đo khác nghĩa; số nguồn đã được đối chiếu và có số kiểm pipeline lưu riêng, không lấy ảnh thiết kế làm bằng chứng chạy thật. [Bằng chứng kiểm G3](../evidence/PR_review_606162/artifact_results.json).

## 4. Ưu tiên và ranh giới triển khai

| Mức | Làm gì | Owner và bàn giao | Điều kiện nhận |
|---|---|---|---|
| P0 — sản phẩm chính | Nguồn/ERD/mapping có căn cứ; pipeline đủ 12 file/3 Fact/ít nhất 2 Mart; 3 dashboard theo phạm vi có dữ liệu phục vụ | TV2 → TV3 → TV4; TV5 kiểm từ đầu, TV1 chốt nghiệp vụ | Không mất/nhân dòng; chạy lại không trùng; KPI cùng kỳ/phạm vi khớp SQL; ảnh/model/demo/báo cáo đúng bằng chứng |
| P1 — mở rộng đã chọn, chưa xong | Tự phát hiện/nhận kỳ mới hoặc version mới, kiểm chất lượng trước khi nạp, log và chống trùng | TV2 định nghĩa kỳ/version/kiểm; TV3 xây; TV4 hiện kỳ cập nhật; TV5 thử; TV1 chốt | Demo cập nhật thật có kiểm và truy vết; không gọi tải baseline là tự phát hiện kỳ mới |
| P2 — chỉ dự kiến | Phân tích lệch tháng báo cáo–hiệu lực | Xem sau P0/P1 nếu còn nguồn lực | Chưa cam kết; không suy chênh kỳ thành nguyên nhân nộp chậm |

Không tạo employee_id hoặc nối lịch sử cá nhân. Không cộng bốn snapshot thành số người duy nhất. REDACTED khác NULL/rỗng/0. Không nối Fact–Fact. Nhóm vắng một kỳ không mặc định bằng 0. Không suy nhân quả, mùa vụ/YoY/dự báo dài hạn từ bốn kỳ. Chưa bật chiều/hierarchy khi thiếu bảng phục vụ và bằng chứng. Không đổi stack, tăng số năm dữ liệu hay thêm hướng mở rộng ngoài quyết định hiện có trong lần chốt này.

## 5. Mỗi người đóng góp và nhận sản phẩm gì?

**TV1 đặt câu hỏi → TV2 giải thích nguồn → TV3 tổ chức/xử lý → TV4 trình bày → TV5 kiểm chứng**, với TV5 kiểm từ đầu và trả lỗi về đúng người; các vai trò làm song song khi đủ đầu vào.

| Vai trò | Trách nhiệm chính | Đầu ra / người nhận |
|---|---|---|
| TV1 | Phạm vi, câu hỏi, nghĩa KPI, quyết định, điều phối, báo cáo và lịch | TV2/TV4 nhận yêu cầu; nhận phát hiện từ mọi người; theo dõi thông báo hành chính tại #64 |
| TV2 | File/cột/mã/thời gian, inventory, dictionary, EDA, ERD/audit và giới hạn | TV3 nhận mapping/quy tắc; TV4 nhận nghĩa cột; TV5 nhận căn cứ; TV1 nhận phát hiện |
| TV3 | PostgreSQL, ETL, Fact/Mart, log, chạy lại, dump/runbook | TV4 nhận Dim/Mart và số SQL; TV5 nhận cách replay/log; TV1 nhận kiến trúc và hạn chế |
| TV4 | Bus matrix/catalog, DAX, dashboard và demo | TV1 review câu hỏi/cách đọc; TV5 kiểm SQL–DAX, bộ lọc và tương tác; TV3 nhận yêu cầu dữ liệu |
| TV5 | Kiểm độc lập nguồn/pipeline/model/BI, lỗi và benchmark | Gửi lỗi kèm kỳ/filter/version/expected/actual cho TV2/TV3/TV4; TV1 nhận kết luận nghiệm thu |

Mỗi bàn giao có đầu vào, sản phẩm, hạn tương đối, người nhận và điều kiện đạt; review trong 24 giờ sau nhận. Mỗi thành viên viết phần báo cáo thuộc trách nhiệm mình. Giữ TV1–TV5 đến khi có tên thật do nhóm cung cấp.

## 6. Lộ trình 39 ngày và khung trình bày dự kiến

| Giai đoạn tương đối | Đầu ra cần đạt |
|---|---|
| Ngày 1–7 | Phạm vi, nguồn, ERD nháp, thử môi trường và kế hoạch kiểm; public đã chuyển về cuối dự án |
| Ngày 8–14 | Chốt grain/KPI/Fact–Dim và bản chạy ba nguồn đến Mart; ít nhất một KPI Power BI khớp SQL |
| Ngày 15–21 | Đủ 12 file/3 Fact/ít nhất 2 Mart, rerun không trùng, đối soát có người review |
| Ngày 22–28 | Hoàn thiện D1–D3, model/filter/SQL–DAX và tương tác |
| Ngày 29–35 | Sửa lỗi, benchmark độc lập, báo cáo và chuẩn bị phương án công bố khi sản phẩm đã hoàn thiện |
| Ngày 36–39 | Tổng duyệt, demo, kiểm công bố theo phương án được chấp nhận và đóng gói |

**Khung tập trình bày 40 phút do nhóm dự kiến**, dùng khi sản phẩm sẵn sàng; chưa phải lịch hoặc thời lượng chính thức lớp. Tài liệu 20252 tham khảo nêu 30–45 phút, cần đối chiếu lại tại #64.

| Người | Nội dung | Phút dự kiến |
|---|---|---:|
| TV1 | Bài toán, phạm vi, ba câu hỏi và các quyết định | 6 |
| TV2 | Nguồn thật, ERD và giới hạn mã/thời gian | 7 |
| TV3 | Luồng ETL, mô hình và bàn giao Mart | 8 |
| TV4 | Demo D1–D3, KPI và thao tác | 11 |
| TV5 | Đối soát, lỗi/benchmark và giới hạn kết quả | 5 |
| TV1 | Chốt phần trình bày và dự phòng câu hỏi | 3 |
| Tổng | Khung tập nội bộ; ngày giờ chưa chốt | 40 |

## 7. Những thông tin vẫn chưa có nguồn

[Issue #64](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/64) giữ mở cho thông báo học kỳ hiện hành, hạn/kênh/định dạng nộp cá nhân và nhóm, lịch trình bày chính thức, mốc khởi động thực tế và việc đối chiếu biểu mẫu 20252. TV1 bổ sung giá trị, nguồn và ngày nhận khi có; TV5 review đối chiếu. Không lấy tên repo “2026.1” làm bằng chứng thông báo áp dụng. Việc này chưa hoàn thành dù L1-01 được nhận về phạm vi/bảng công việc.

Không hỏi lại thầy về ERD hoặc ý nghĩa 100 MB nếu phương án không đổi. Ảnh gốc xác nhận giảng viên chưa đính kèm được ghi trung thực, không bịa ngày/ảnh. Public tiếp tục hoãn; L5-03/#36 vẫn chưa kiểm/PASS.
