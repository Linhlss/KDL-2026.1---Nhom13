# Kế hoạch 110 slide bảo vệ DW & BI · Nhóm 13

**Dàn ý đã chốt ngày 14/12/2026**, dựa trên G5 trên `main`. Mỗi thành viên tự làm và tự ghép phần của mình. TV1 chịu trách nhiệm chốt thứ tự, phiên bản số liệu và bản nộp.

**Template đã chốt.** Dùng mẫu A xanh navy, bìa nền đậm và trang nội dung nền sáng. Mỗi slide trình bày một ý chính cùng hình hoặc bảng và phần diễn giải ngắn. Trang kỹ thuật có chỗ ghi đơn vị, phạm vi số liệu và cách kiểm. [Tải template PowerPoint](Template_A_Nhom13.pptx) · [Xem ảnh mẫu](Mau_A_Xanh_navy.jpg)

**Mạch bảo vệ.** Quy mô nhân sự thay đổi ra sao từ tháng 03 đến 07/2025 → Luồng tiếp nhận và rời đi cho biết điều gì → Nên xem sâu ở cơ quan nào → Việc chọn tháng báo cáo hay tháng hiệu lực làm thay đổi cách đọc kết quả thế nào.

**Cách dùng bộ slide.** Toàn bộ 110 slide tạo thành báo cáo dạng trình chiếu. **40 slide đánh dấu ★** tạo thành đường trình bày khoảng 38 phút đã tính demo và chuyển người. Các slide còn lại nằm ngay sau nội dung liên quan để người đọc tự xem hoặc mở khi thầy hỏi. Lấy khung 30–45 phút từ hướng dẫn môn học làm mốc tổng duyệt và đối chiếu với lịch thực tế của lớp. [Đối chiếu yêu cầu môn học](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/00_course_requirements.md)

## Phân bổ

| Slide | Số lượng | Chủ trì | Phần và sản phẩm cần có |
| --- | ---: | --- | --- |
| 01–04 | 4 | TV1 | Mở bài, phát hiện chính, sơ đồ điều hướng |
| 05–16 | 12 | TV1 | C01–C02 · Hai quy trình, mô hình nghiệp vụ, cây yêu cầu, danh mục KPI |
| 17–27 | 11 | TV2 | C03 · Nguồn, quy mô, lịch cập nhật, taxonomy, từ điển |
| 28–35 | 8 | TV2 | C04 · ERD nguồn, khóa, data flow, mapping sang OLAP |
| 36–44 | 9 | TV2 | C05 · Chất lượng dữ liệu, phân bố, bảng chéo, hệ quả thiết kế |
| 45–58 | 14 | TV3 | C06 · Kiến trúc, công nghệ, ODS, Fact và Mart |
| 59–69 | 11 | TV3 | C07 và P1 · ETL, trước–sau, dựng lại, cập nhật kỳ mới |
| 70–78 | 9 | TV4 | C08–C09 · Dimension, mô hình logic/vật lý, quan hệ và bộ lọc |
| 79–95 | 17 | TV4 | C10 và P2 · KPI, câu chuyện D1–D4, tương tác, công bố và demo |
| 96–105 | 10 | TV5 | C11 · Kiểm độc lập, benchmark, kết quả và hồ sơ nghiệm thu |
| 106–110 | 5 | TV1 | Kết luận, giới hạn, bài học, nguồn và hỏi đáp |

Tổng theo người **TV1 21 · TV2 28 · TV3 25 · TV4 26 · TV5 10**. Thời lượng nói dự kiến **TV1 6 phút · TV2 7 phút · TV3 8 phút · TV4 10 phút · TV5 5 phút**, thêm khoảng 2 phút chuyển người.

## 01–16 · Mở bài, nghiệp vụ và yêu cầu · TV1

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 01 ★ | Bìa Federal Workforce Intelligence | Tên đề tài, học phần, nhóm và thành viên |
| 02 ★ | Tháng 07/2025 ghi nhận 2.224.444 người, giảm 17.336 so với tháng trước | Trích biểu đồ D1 và ghi −0,77% |
| 03 ★ | Các câu hỏi dẫn đường cho buổi bảo vệ | Quy mô → luồng nhân sự → cơ quan → lệch kỳ |
| 04 | Điều hướng theo chương và trạng thái bộ tài liệu | Mục lục có liên kết chương, dashboard, phụ lục |
| 05 ★ | Người xem cần ra quyết định gì từ dữ liệu nhân sự | Vai trò quản lý, câu hỏi của từng vai trò |
| 06 | Phạm vi quan sát từ 03 đến 07/2025 | Nguồn, phạm vi phân tích và đơn vị người/lượt |
| 07 | Mô hình nghiệp vụ của đề tài | Bảng người dùng, giá trị, nguồn lực và đầu ra |
| 08 ★ | Quy trình tiếp nhận và các điểm có thể phân tích | Sơ đồ luồng sự kiện và điểm lấy chỉ số |
| 09 | Quy trình rời đi và các điểm có thể phân tích | Sơ đồ luồng và kỳ ghi nhận hành động |
| 10 | Từ dữ liệu công bố đến câu hỏi của nhà quản lý | Đối chiếu những gì OPM công bố với những gì nhóm mô hình hóa |
| 11 ★ | Cây nghiệp vụ nối quy mô, tiếp nhận và rời đi | Cây nghiệp vụ dùng mã A01–A10 ở nút cần tra |
| 12 | Danh mục các điểm phân tích A01–A10 | Bảng điểm, người dùng, đơn vị và dữ liệu trả lời |
| 13 ★ | Cây yêu cầu tổng và ba nhánh phân tích chính | Cây D1–D3, chỉ ra câu hỏi bổ sung dẫn đến D4 |
| 14 | Yêu cầu chức năng của báo cáo | Bảng yêu cầu có ví dụ thao tác và tiêu chí quan sát được |
| 15 | Yêu cầu phi chức năng của gói phân tích | Tái lập, truy vết, hiệu năng, phạm vi chia sẻ |
| 16 ★ | Câu hỏi nào được trả lời ở trang nào | Ma trận câu hỏi → KPI → D1–D4, kèm đơn vị |

[Phạm vi nghiệp vụ](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/01_business_scope.md) · [Yêu cầu](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/02_requirements.md) · [Từ điển KPI](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/02_kpi_dictionary.csv)

## 17–44 · Nguồn, ERD và EDA · TV2

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 17 ★ | OPM phát hành dữ liệu EHRI theo tháng | Sơ đồ luồng công bố và nhóm tệp |
| 18 ★ | Bộ nguồn ban đầu gồm 12 Parquet, 301,5 MB | Bảng ba họ và bốn kỳ, tổng 9.181.290 bản ghi |
| 19 | Một kỳ phát hành cụ thể · tháng 04/2025 | Ba file, khoảng 75,7 MB và 2.303.210 bản ghi |
| 20 | Họ Employment và phạm vi snapshot | Một hàng nguồn, cột quan trọng, đơn vị đếm theo kỳ |
| 21 | Họ Accessions và Separations | Đối chiếu trường chung và category riêng |
| 22 | Taxonomy cột phục vụ phân tích | Nhóm địa lý, tổ chức, nghề, pay, thời gian và chất lượng |
| 23 | Cách đọc từ điển dữ liệu | Kiểu lưu trữ, nghĩa nghiệp vụ, ví dụ và khả năng tra mã |
| 24 ★ | Snapshot month, report month và effective month phục vụ các câu hỏi khác nhau | Một dòng dữ liệu được đọc theo từng vai trò tháng |
| 25 | Danh mục mã tham chiếu và phạm vi áp dụng | Mẫu codebook kèm phiên bản và miền mã có thể kiểm |
| 26 | Quy ước NULL, Unknown và REDACTED | Một ví dụ mỗi nhóm có nghĩa nghiệp vụ khác nhau |
| 27 | Từ tải dữ liệu đến kiểm kê | Manifest, số byte, số dòng và checksum của tệp |
| 28 ★ | ERD mô hình hóa lại dữ liệu nguồn công bố | ERD có chú giải và trường nguồn được gạch chân |
| 29 | Grain của ba họ dữ liệu | Cùng một bố cục đối chiếu snapshot và bản ghi hành động |
| 30 ★ | Khóa kỹ thuật cho phép truy từ ODS về file và dòng nguồn | Sơ đồ dùng `(file_id, source_row_ordinal)` |
| 31 | Quan hệ dữ liệu và bằng chứng của mỗi quan hệ | Một trích đoạn audit PK/FK, độ bao phủ và trường hợp ngoại lệ |
| 32 ★ | Từ một trường nguồn đến khóa chiều OLAP | Ví dụ `snapshot_yyyymm → snapshot_month_key` với đích hiện trên sơ đồ |
| 33 | Ánh xạ mã phân loại hành động | Một mã đầu vào, quy tắc lookup và giá trị sau biến đổi |
| 34 | Ánh xạ các trường kỳ của dữ liệu sự kiện | Hai đường từ tệp/ngày hiệu lực tới vai trò tháng trong kho |
| 35 | Ca J02 kiểm việc giữ dòng khi nối | Dùng expected và actual 8/8 dòng của ca đã chạy |
| 36 ★ | EDA kiểm dữ liệu trước khi xây dashboard | Bảng giới hạn kỳ, phạm vi, bản ghi hợp lệ và phương pháp |
| 37 ★ | 24 trong 120 Agency chiếm 97,89% bản ghi Employment tháng 04 | Pareto có cỡ mẫu và phạm vi mẫu |
| 38 ★ | Phân bố lương trong phạm vi EDA đã chọn | Histogram đã có, ghi kỳ, nhóm, đơn vị và cỡ mẫu |
| 39 | Ví dụ chiều–số đo · so lương giữa cơ quan trong cùng nhóm GS | Boxplot hoặc bảng trung vị, ghi bậc/nhóm và số mẫu thực |
| 40 | Bảng chéo Agency và mã nghề | Heatmap hoặc phần trích bảng có nhãn rõ |
| 41 | Cramér’s V đo quan hệ giữa hai biến phân loại | Kết quả 0,247801 trên 2.271.969 dòng đủ điều kiện, giải thích lựa chọn phương pháp |
| 42 | Dữ liệu thiếu và ẩn mã phân bố ở đâu | Bảng theo trường và tỷ lệ, tách NULL/REDACTED |
| 43 | Dấu hiệu lệch kỳ đã xuất hiện ở bộ bốn tháng đầu | Ví dụ từ EDA 03–06, ghi rõ phạm vi để so với D4 03–07 |
| 44 | Các phát hiện EDA đã ảnh hưởng đến thiết kế ra sao | Bảng phát hiện → quyết định ETL/BI → phần còn giới hạn |

[Gói C03–C05](https://github.com/Linhlss/KDL-2026.1---Nhom13/tree/main/handoff/TV2_FINAL) · [Đối soát EDA và K01 #69](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/69) · [Kiểm J02 #68](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/68)

## 45–69 · Kiến trúc, ETL và mở rộng P1 · TV3

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 45 ★ | Kiến trúc xuyên suốt từ Parquet tới Power BI | Sơ đồ nguồn → Staging/ODS → DW → Mart → BI |
| 46 | Thành phần triển khai và lý do chọn | Ma trận Python, PostgreSQL, Parquet, Power BI theo vai trò |
| 47 | Các lớp dữ liệu nằm ở đâu khi chạy | Sơ đồ triển khai có cấu hình máy được dùng cho số đo |
| 48 ★ | Staging/ODS giữ được dấu vết dữ liệu nguồn | Một bản ghi từ file vào ODS cùng khóa truy vết |
| 49 | Theo dõi file, kỳ, checksum và lượt chạy | Một mẫu log/manifest có giải thích các trường |
| 50 ★ | Ba Fact lưu ba loại bản ghi với grain riêng | Chú thích grain Employment, Accession và Separation |
| 51 | Mô hình vật lý của kho | Sơ đồ schema, bảng, cột khóa chính và quan hệ có kiểm |
| 52 | Thiết kế bảng Fact Employment | Bố cục bảng, thời điểm snapshot, ví dụ dữ liệu |
| 53 | Thiết kế Fact Accessions và Separations | Đối chiếu grain, category, report month và effective month |
| 54 | Cấu trúc phục vụ truy vấn PostgreSQL | Một view hoặc lớp tổng hợp đang dùng, với truy vấn tiêu biểu |
| 55 ★ | Mỗi Mart cung cấp dữ liệu cho một câu hỏi BI | Bảng mục đích, grain, KPI và trang sử dụng |
| 56 | Kho đầy đủ và gói aggregate phục vụ demo | Sơ đồ phạm vi dữ liệu giữa bản dựng Parquet và dump gọn |
| 57 | Khóa và index phục vụ các đường truy vấn chính | Một truy vấn và các cột lọc/nối tương ứng |
| 58 | Dấu vết từ kết quả Mart về nguồn | Một kỳ và điều kiện lọc được truy qua từng lớp |
| 59 ★ | Trình tự các job ETL và điểm kiểm | DAG hoặc flowchart theo các job thực dùng |
| 60 | Nạp và kiểm đầu vào | File, schema, checksum và thông báo từ chối |
| 61 | Chuẩn hóa dữ liệu trước khi nạp | Mẫu file thực và trường sau chuẩn hóa |
| 62 | Lookup và xử lý ngoại lệ | Ví dụ Unknown, REDACTED và số dòng giữ lại |
| 63 ★ | Bảng trước–sau xác nhận ETL giữ đúng phạm vi | Số dòng nguồn, ODS, Fact và số nhóm Mart của cùng một kỳ |
| 64 | Chạy lại một kỳ mà kết quả vẫn nhất quán | Log lượt nạp lại kỳ 05 và đối chiếu count/digest |
| 65 | P1 phát hiện kỳ mới từ OPM và kiểm đủ ba họ dữ liệu | Sơ đồ phát hiện → tải → kiểm → nạp → biên nhận |
| 66 ★ | P1 nạp tháng 07 thêm 2.254.844 bản ghi, chạy lại thêm 0 | Biên nhận thực, loại hành động và số dòng của hai lượt |
| 67 | P1 từ chối đầu vào sai và bảo toàn dữ liệu | Trích ca từ chối/rollback từ bộ minh chứng |
| 68 | Máy demo khôi phục kho và làm mới báo cáo như thế nào | Bản PostgreSQL được chọn, tên DB, bằng chứng restore/Refresh tương ứng |
| 69 | Sau khi có kỳ mới, Power BI đọc được gì | Route P1 từ biên nhận đến lựa chọn T07 trên D1/D4 |

[Bàn giao kỹ thuật tuần 5](https://github.com/Linhlss/KDL-2026.1---Nhom13/tree/main/handoff/TV3_WEEK5) · [Runbook P1 và P2](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/12_g5_mo_rong.md)

## 70–95 · Mô hình BI, dashboard và mở rộng P2 · TV4

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 70 ★ | Các chiều đang phân tích và mẫu dữ liệu cụ thể | Dimension catalog, tên trường, số dòng và mẫu đã kiểm |
| 71 | Chiều thời gian và vai trò của từng loại tháng | Sơ đồ tháng snapshot, báo cáo và hiệu lực |
| 72 | Chiều cơ quan và nhóm phân tích | Một cơ quan thật, khóa, nhãn và nhóm/hierarchy đang dùng |
| 73 | Chiều loại hành động và quy tắc nhóm | Mẫu family/category và phạm vi sử dụng |
| 74 ★ | Ma trận Fact–Dimension quyết định chiều nào lọc được KPI nào | Bus matrix trích từ mô hình hiện hành |
| 75 ★ | Quan hệ trong Power BI và khóa trong PostgreSQL | Hai sơ đồ logic/vật lý có khóa, cardinality và chú giải đúng lớp |
| 76 | Hướng lọc và hành vi khi chọn một chiều | Ví dụ bộ lọc truyền tới các biểu đồ đang dùng |
| 77 | Các bảng Mart và dimension thực sự có trong bản demo | Bảng ánh xạ từ bảng/cột của kho sang semantic model |
| 78 | Cách KPI lấy số từ mô hình | Ba ví dụ measure có công thức, logic kỳ và đơn vị |
| 79 ★ | Danh mục dashboard theo loại và cây KPI | D1–D4, trang chi tiết/tra cứu, dạng dashboard và KPI theo trang |
| 80 ★ | D1 · Toàn cảnh quy mô nhân sự | Ảnh đầy đủ của bản G5 đang dùng, kèm thông điệp chính |
| 81 ★ | D1 · Đường quy mô và cột biến động cùng trục tháng | Phóng to chart tháng 03–07, đánh dấu T07 và thao tác chọn kỳ |
| 82 | D1 · Nhân sự tập trung ở bang và cơ quan nào | Bản đồ kèm phạm vi 03–06/2025 và biểu đồ cơ cấu hiện có |
| 83 ★ | D2 · Tiếp nhận và rời đi được đọc theo lượt | Ảnh đầy đủ, ba KPI và cách chọn đúng tháng báo cáo |
| 84 | D2 · Loại hành động nào đóng góp vào chênh lệch | Biểu đồ cơ cấu/kết quả đang sử dụng, ghi category và bộ lọc |
| 85 | D2 · Từ tổng số đến chi tiết loại hành động | Chuỗi ảnh tooltip hoặc điều hướng thực tế đã xác nhận |
| 86 ★ | D3 · Cơ quan nào cần xem sâu | Ảnh đầy đủ và tiêu chí đọc số tuyệt đối, tỷ lệ |
| 87 | D3 · Hai thước đo có thể đổi thứ tự ưu tiên | Trích hai cơ quan từ cùng kỳ và bộ lọc; giải thích xếp hạng |
| 88 ★ | D3 · Bấm cơ quan để KPI và biểu đồ đổi theo | Cặp ảnh trước/sau và đường mở Chi tiết cơ quan |
| 89 | Định dạng có điều kiện và tooltip giúp đọc biến động | DAX hoặc quy tắc màu, ảnh hai trạng thái và điều kiện áp dụng |
| 90 ★ | D4 · P2 đối chiếu kỳ báo cáo với kỳ hiệu lực | Ảnh đầy đủ, 725/153.693 lượt lệch kỳ trên phạm vi 03–07 |
| 91 ★ | D4 · Từ kỳ báo cáo T07/2025 truy ra 132 lượt hiệu lực T07/2023 | Cặp ảnh filter và ô dữ liệu/truy vấn đã đối chiếu |
| 92 | Cách diễn giải ngày phát sinh và ngày ghi nhận | Hai câu hỏi dùng hai loại kỳ, giới hạn khi giải thích nguyên nhân |
| 93 | Khi nào hiện 0 và khi nào hiện BLANK | Hai ca theo đúng bộ lọc và ảnh hiển thị tương ứng |
| 94 | Phát hành dashboard và chuẩn bị tài liệu demo | Link web G5, ảnh/PDF và trạng thái kiểm; ghi riêng trạng thái link Power BI nếu thầy yêu cầu |
| 95 | Các bước thao tác demo và điểm cần dừng để giải thích | T07 trên D1 → lọc loại hành động D2 → chọn cơ quan D3 → truy 132 lượt ở D4 |

[Dashboard công khai](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/) · [Ảnh và PDF G5](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/ban-anh.html) · [Bàn giao Power BI](https://github.com/Linhlss/KDL-2026.1---Nhom13/tree/main/handoff/G5_REPORT)

## 96–105 · Kiểm thử, hiệu năng và nghiệm thu · TV5

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 96 ★ | Bằng chứng kiểm theo từng lớp và người thực hiện | Ma trận nguồn → ETL → DW → SQL–DAX → demo |
| 97 | Kiểm độc lập từ inventory đến số dòng | Một mẫu expected/actual có ký hiệu người chạy và phạm vi |
| 98 | Kiểm grain, khóa và số dòng trước–sau JOIN | Bảng kết quả thực đã có, ghi rõ phiên bản kho |
| 99 ★ | Một KPI đi từ SQL đến DAX trên cùng bộ lọc | Một ca có số kỳ vọng, số thực, kỳ, agency/category và phiên bản |
| 100 | Kiểm tương tác và ca biên trên bản dùng để bảo vệ | Bảng slicer, tooltip, drill-through, reset, 0/BLANK; điền theo lượt TV5 |
| 101 | Thiết kế benchmark Fact so với Mart | Máy, cấu hình, dữ liệu, số lần chạy và điều kiện đo |
| 102 ★ | Tốc độ truy vấn khi dùng Fact và Mart | Biểu đồ trung vị theo cấu hình thật; ghi nhà đo và kiểm hai kết quả bằng nhau |
| 103 | Index ảnh hưởng thế nào đến kế hoạch truy vấn | Trích EXPLAIN trước–sau, điều kiện đo và query dùng chung |
| 104 | Những mục đã có và những mục còn chờ bằng chứng | Checklist C01–C11 với liên kết minh chứng, lỗi còn mở và người xử lý |
| 105 | Bàn giao gói nộp và phương án khi demo gặp sự cố | Danh sách file, commit/phiên bản, link, ảnh/PDF và lượt tổng duyệt đã có |

Phần đo hoặc đối soát của TV3 được ghi tên TV3 ở slide liên quan. TV5 chỉ chốt PASS cho ca có actual của chính lượt kiểm độc lập. Nếu chưa có lượt kiểm, điền trạng thái thực tế ở slide 97–105. [Kiểm độc lập #70](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/70) · [Benchmark #55](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/55) · [Công bố #36](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/36)

## 106–110 · Kết luận và hỏi đáp · TV1

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 106 ★ | Ba kết luận trả lời trực tiếp ba câu hỏi quản lý | Xu hướng, nhóm cần xem sâu và khác biệt giữa các vai trò tháng |
| 107 | Giới hạn của dữ liệu và phạm vi sử dụng | Số kỳ, không theo dõi cá nhân, giới hạn bản đồ, phân biệt người và lượt |
| 108 | Bài học từ xây kho, thiết kế BI và kiểm thử | Ba bài học gắn với quyết định thiết kế hoặc ca thực tế |
| 109 | Nguồn và liên kết tra minh chứng | OPM, tài liệu môn học, repo, runbook, dashboard và trang tài liệu |
| 110 ★ | Hỏi đáp và quay lại phần cần giải thích | Link nhanh đến ERD, ETL/P1, D1–D4/P2 và QA/benchmark |

## Ghép và tổng duyệt

1. **TV1 tạo mục lục và cấp vùng slide.** Dùng ID 01–110 trong lúc ghép để tránh lệch người và tài liệu. Mỗi thành viên tự đưa nội dung vào đúng phần, link minh chứng vào ghi chú và ghi số slide ở checklist chung.
2. **Dùng chung một chuẩn trình bày.** Mỗi slide có một thông điệp và một hình/bảng đủ đọc. Dùng sơ đồ cho quy trình, bảng cho đối soát, biểu đồ cho phát hiện, ảnh Power BI cho tương tác. Ghi kỳ, đơn vị, phạm vi và phiên bản khi cần diễn giải số liệu.
3. **Rà chéo trước khi khóa số liệu.** TV2 ↔ TV3 kiểm trường nguồn và đích. TV3 ↔ TV4 kiểm grain, số SQL/DAX và kỳ. TV5 rà bằng chứng kiểm độc lập. TV1 rà mạch kể, link và các câu kết luận.
4. **Chạy đúng đường ★ khi tổng duyệt.** Dùng cùng bản G5 cho ảnh, số liệu và demo. Chọn T07 ở D1, đọc luồng D2, bấm một cơ quan ở D3 rồi truy 132 lượt ở D4. Có biên nhận P1, bản ảnh và PDF để mở ngay.
5. **Tra từng yêu cầu trước khi nộp.** Dùng mục lục C01–C11 và gắn số slide vào checklist. Xác nhận với lớp yêu cầu về link công bố và ghi đúng trạng thái kiểm của link đang dùng.

[Checklist nhóm #73](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/73) · [Quy định và mốc học kỳ #64](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/64)
