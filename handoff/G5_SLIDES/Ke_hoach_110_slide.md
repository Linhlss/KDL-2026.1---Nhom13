# Kế hoạch 110 slide bảo vệ DW & BI · Nhóm 13

**Dàn ý cập nhật ngày 14/12/2026**, dựa trên G5 trên `main` và các cột chấm C01–C11. Mỗi thành viên tự làm và tự ghép phần của mình. TV1 chịu trách nhiệm chốt thứ tự, phiên bản số liệu và bản nộp.

**Template đã chốt.** Dùng mẫu A xanh navy, bìa nền đậm và trang nội dung nền sáng. Mỗi slide trình bày một ý chính cùng hình hoặc bảng và phần diễn giải ngắn. Trang kỹ thuật ghi rõ đơn vị, phạm vi số liệu và cách kiểm. [Tải template PowerPoint](Template_A_Nhom13.pptx) · [Xem ảnh mẫu](Mau_A_Xanh_navy.jpg)

**Mạch bảo vệ.** Quy mô nhân sự thay đổi ra sao từ tháng 03 đến 07/2025 → Luồng tiếp nhận và rời đi cho biết điều gì → Nên xem sâu ở cơ quan nào → Việc chọn tháng báo cáo hay tháng hiệu lực làm thay đổi cách đọc kết quả thế nào.

**Cách dùng bộ slide.** Toàn bộ 110 slide tạo thành báo cáo dạng trình chiếu. **40 slide đánh dấu ★** tạo thành đường trình bày khoảng 38 phút đã tính demo và chuyển người. Các slide còn lại nằm ngay sau nội dung liên quan để người đọc tự xem hoặc mở khi thầy hỏi. Lấy khung 30–45 phút từ hướng dẫn môn học làm mốc tổng duyệt và đối chiếu với lịch thực tế của lớp. [Đối chiếu yêu cầu môn học](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/00_course_requirements.md)

## Phân bổ

| Slide | Số lượng | Chủ trì | Phần và sản phẩm cần có |
| --- | ---: | --- | --- |
| 01–04 | 4 | TV1 | Bìa học phần, thành viên nhóm, mục lục, trang mở chương Khảo sát |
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

## Đối chiếu từng mục chấm với phần trình bày chính

| Mục chấm | Slide dẫn | Bằng chứng cần nhìn thấy khi bảo vệ |
| --- | --- | --- |
| C01 · Quy trình nghiệp vụ | 08, 11 | Người thực hiện, sự kiện, quyết định và đường dẫn từ điểm phân tích tới KPI |
| C02 · Requirement | 13, 16, 79 | Cây yêu cầu riêng cho D1–D4 và đường nối câu hỏi → KPI → bộ lọc → trang |
| C03 · Hệ thống và quy mô dữ liệu | 17, 18, 66 | Số file, dung lượng và số bản ghi của bộ nguồn ban đầu, cùng biên nhận nạp kỳ mới |
| C04 · ERD OLTP | 28, 30, 32 | Grain, PK/FK, quan hệ 1:N, dấu vết về file và ánh xạ tới OLAP |
| C05 · Data Exploration | 37, 38, 41 | Kỳ và cỡ mẫu, trị số, giới hạn diễn giải và hệ quả lên thiết kế KPI hoặc biểu đồ |
| C06 · Kiến trúc Data Warehouse | 45, 48, 55 | K01 đi qua những lớp nào và lớp nào cấp dữ liệu cho D1 |
| C07 · ETL | 59, 63, 66 | Một dòng thật trước–sau, đối soát số lượng và hai biên nhận khi chạy lại P1 |
| C08 · Dimension | 70, 74 | Ba nhóm chiều theo nghiệp vụ, ví dụ thật, số dòng và chiều nào dùng được cho Fact nào |
| C09 · Data model OLAP | 50, 74, 75, 99 | Grain của ba Fact, quan hệ vật lý, hướng lọc trong Power BI và một ca SQL–DAX |
| C10 · Dashboard/BI | 79, 81, 83, 88–91, 94 | Câu hỏi từng trang, thao tác có kết quả quan sát được và cách mở bản dùng để chấm |
| C11 · Bài học tổng kết | 102, 106, 108 | Một kết quả đo, đối chiếu hoặc phát hiện nghiệp vụ dẫn tới một quyết định cụ thể |

P1 và P2 có minh chứng riêng ở 66 và 90–91. Điểm bổ sung do giảng viên quyết định sau khi xem kết quả và phần bảo vệ.

## Bàn giao PowerPoint cho TV1

[TV1_Nhom13_G5_Mo_dau.pptx](TV1_Nhom13_G5_Mo_dau.pptx) là bản 21 slide đang làm, gồm ID 01–16 và 106–110. Tải tệp từ cùng thư mục GitHub và mở bằng PowerPoint trên Windows để sửa tiếp. Khi ghép bộ chính, giữ các ID trong dàn ý để đối chiếu từng mục chấm.

## 01–16 · Mở bài, nghiệp vụ và yêu cầu · TV1

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 01 ★ | Bìa báo cáo học phần MI4214 | Tên trường, khoa, đề tài, Nhóm 13 và giảng viên hướng dẫn theo thông tin đã xác nhận |
| 02 ★ | Thành viên nhóm 13 | Họ tên, MSSV và phần phụ trách của TV1–TV5 |
| 03 ★ | Mục lục bài trình bày | Năm phần, dải số slide và liên kết tới tài liệu |
| 04 | Phần 01 · Khảo sát nghiệp vụ và yêu cầu | Trang mở chương, tách bối cảnh, quy trình và yêu cầu phân tích |
| 05 ★ | Người xem cần ra quyết định gì từ dữ liệu nhân sự | Vai trò quản lý, câu hỏi của từng vai trò |
| 06 | Phạm vi quan sát từ 03 đến 07/2025 | Nguồn, phạm vi phân tích và đơn vị người/lượt |
| 07 | Mô hình nghiệp vụ của đề tài | Bảng người dùng, giá trị, nguồn lực và đầu ra |
| 08 ★ | Quy trình tiếp nhận và các điểm có thể phân tích | Sơ đồ theo vai trò, chỉ ra ai thực hiện, sự kiện nào được ghi và điểm nào dẫn tới chỉ số |
| 09 | Quy trình rời đi và các điểm có thể phân tích | Sơ đồ theo vai trò, ghi thời điểm hiệu lực, thời điểm báo cáo và quyết định quản lý liên quan |
| 10 | Từ dữ liệu công bố đến câu hỏi của nhà quản lý | Gắn nhãn phần mô hình nghiệp vụ do nhóm xây dựng và phần có trường dữ liệu OPM/EHRI hỗ trợ |
| 11 ★ | Cây nghiệp vụ nối quy mô, tiếp nhận và rời đi | Cây A01–A10, chỉ trực tiếp A06 → K06 → D2 và A07 → K07 → D2 |
| 12 | Danh mục các điểm phân tích A01–A10 | Bảng điểm, người dùng, đơn vị và dữ liệu trả lời |
| 13 ★ | Cây yêu cầu của bốn trang D1–D4 | Mỗi trang có câu hỏi chính, góc phân tích, bộ lọc và KPI. D4 thể hiện riêng kỳ báo cáo và kỳ hiệu lực |
| 14 | Yêu cầu chức năng của báo cáo | Bảng yêu cầu có ví dụ thao tác và tiêu chí quan sát được |
| 15 | Yêu cầu phi chức năng của gói phân tích | Tái lập, truy vết, hiệu năng, phạm vi chia sẻ |
| 16 ★ | Câu hỏi nào được trả lời ở trang nào | Ma trận câu hỏi → KPI → D1–D4, kèm đơn vị |

[Phạm vi nghiệp vụ](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/01_business_scope.md) · [Yêu cầu](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/02_requirements.md) · [Từ điển KPI](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/docs/02_kpi_dictionary.csv)

## 17–44 · Nguồn, ERD và EDA · TV2

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 17 ★ | OPM phát hành dữ liệu EHRI theo tháng | Sơ đồ luồng công bố và nhóm tệp |
| 18 ★ | Bộ nguồn ban đầu gồm 12 Parquet, 301,5 MB | Bảng ba họ, bốn kỳ 03–06/2025 và 9.181.290 bản ghi. Tách kỳ nạp tháng 07 ở slide 27 và 66 |
| 19 | Một kỳ phát hành cụ thể · tháng 04/2025 | Ba file, khoảng 75,7 MB và 2.303.210 bản ghi |
| 20 | Họ Employment và phạm vi snapshot | Một hàng nguồn, cột quan trọng, đơn vị đếm theo kỳ |
| 21 | Họ Accessions và Separations | Đối chiếu trường chung và category riêng |
| 22 | Taxonomy cột phục vụ phân tích | Nhóm địa lý, tổ chức, nghề, pay, thời gian và chất lượng |
| 23 | Cách đọc từ điển dữ liệu | Kiểu lưu trữ, nghĩa nghiệp vụ, ví dụ và khả năng tra mã |
| 24 ★ | Snapshot month, report month và effective month phục vụ các câu hỏi khác nhau | Một dòng dữ liệu được đọc theo từng vai trò tháng |
| 25 | Danh mục mã tham chiếu và phạm vi áp dụng | Mẫu codebook kèm phiên bản và miền mã có thể kiểm |
| 26 | Quy ước NULL, Unknown và REDACTED | Một ví dụ mỗi nhóm có nghĩa nghiệp vụ khác nhau |
| 27 | Từ tải dữ liệu đến kiểm kê | Manifest kỳ 07/2025 với ba file theo họ, số byte, checksum và tổng 2.254.844 bản ghi |
| 28 ★ | ERD nguồn tái cấu trúc từ dữ liệu công bố OPM/EHRI | Bốn bảng lõi, grain từng bảng, PK/FK, quan hệ 1:N và trường nguồn gạch chân. Tình trạng áp dụng cho mục C04 đang chờ giảng viên ghi nhận |
| 29 | Grain của ba họ dữ liệu | Cùng một bố cục đối chiếu snapshot và bản ghi hành động |
| 30 ★ | Khóa kỹ thuật cho phép truy từ ODS về file và dòng nguồn | Sơ đồ dùng `(file_id, source_row_ordinal)` |
| 31 | Quan hệ dữ liệu và bằng chứng của mỗi quan hệ | Một trích đoạn audit PK/FK, độ bao phủ và trường hợp ngoại lệ |
| 32 ★ | Từ một trường nguồn đến khóa chiều OLAP | Hiện trên sơ đồ `snapshot_yyyymm` → `dw.fact_employment_snapshot.snapshot_month_key` và liên kết tới ví dụ kiểm quan hệ ở slide 31 |
| 33 | Ánh xạ mã phân loại hành động | Một mã đầu vào, quy tắc lookup và giá trị sau biến đổi |
| 34 | Ánh xạ các trường kỳ của dữ liệu sự kiện | Hai đường từ tệp/ngày hiệu lực tới vai trò tháng trong kho |
| 35 | Ca J02 kiểm việc giữ dòng khi nối | Dùng expected và actual 8/8 dòng của ca đã chạy |
| 36 | EDA kiểm dữ liệu trước khi xây dashboard | Bảng giới hạn kỳ, phạm vi, bản ghi hợp lệ và phương pháp |
| 37 ★ | 24 trong 120 Agency chiếm 97,89% bản ghi Employment tháng 04 | Pareto có cỡ mẫu, phạm vi mẫu và lý do dùng xếp hạng để điều hướng sang chi tiết cơ quan |
| 38 ★ | Phân bố lương trong phạm vi EDA đã chọn | Histogram kèm đơn vị và mẫu 1.217.956/2.271.969 dòng, chỉ rõ điều kiện đưa dòng vào mẫu và thước đo dùng để mô tả phân bố |
| 39 | Ví dụ chiều–số đo · so lương giữa cơ quan trong cùng nhóm GS | Boxplot hoặc bảng trung vị, ghi bậc/nhóm và số mẫu thực |
| 40 | Bảng chéo Agency và mã nghề | Heatmap hoặc phần trích bảng có nhãn rõ |
| 41 ★ | Cramér’s V đo liên hệ giữa Agency và mã nghề | Kết quả 0,247801 trên 2.271.969 dòng đủ điều kiện. Hiện bảng chéo và phạm vi diễn giải của phép đo |
| 42 | Dữ liệu thiếu và ẩn mã phân bố ở đâu | Bảng theo trường và tỷ lệ, tách NULL/REDACTED |
| 43 | Dấu hiệu lệch kỳ đã xuất hiện ở bộ bốn tháng đầu | Ví dụ từ EDA 03–06, ghi rõ phạm vi để so với D4 03–07 |
| 44 | Các phát hiện EDA đã ảnh hưởng đến thiết kế ra sao | Bảng phát hiện → quyết định ETL/BI → phần còn giới hạn |

[Gói C03–C05](https://github.com/Linhlss/KDL-2026.1---Nhom13/tree/main/handoff/TV2_FINAL) · [Đối soát EDA và K01 #69](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/69) · [Kiểm J02 #68](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/68)

## 45–69 · Kiến trúc, ETL và mở rộng P1 · TV3

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 45 ★ | Kiến trúc xuyên suốt từ Parquet tới Power BI | Sơ đồ có công nghệ tại từng lớp. Tô một đường K01 từ Employment qua Staging/ODS, Fact, Mart đến D1 |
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
| 59 ★ | Trình tự các job ETL và điểm kiểm | Sơ đồ các job thực dùng, đầu vào/đầu ra và điểm chặn dữ liệu lỗi |
| 60 | Nạp và kiểm đầu vào | File, schema, checksum và thông báo từ chối |
| 61 | Chuẩn hóa dữ liệu trước khi nạp | Mẫu file thực và trường sau chuẩn hóa |
| 62 | Lookup và xử lý ngoại lệ | Ví dụ Unknown, REDACTED và số dòng giữ lại |
| 63 ★ | Bảng trước–sau xác nhận ETL giữ đúng phạm vi | Một dòng thật từ Parquet → ODS → Fact, kèm số dòng và số nhóm Mart của cùng kỳ |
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
| 70 ★ | Ba nhóm chiều phục vụ nghiệp vụ | Sơ đồ khái niệm Thời gian, Cơ quan, Loại hành động. Với mỗi nhóm, hiện bảng sử dụng, số dòng của bản G5 cuối, một giá trị thật và Fact liên quan |
| 71 | Chiều thời gian và vai trò của từng loại tháng | Sơ đồ tháng snapshot, báo cáo và hiệu lực |
| 72 | Chiều cơ quan và nhóm phân tích | Một cơ quan thật, khóa, nhãn và nhóm/hierarchy đang dùng |
| 73 | Chiều loại hành động và quy tắc nhóm | Mẫu family/category và phạm vi sử dụng |
| 74 ★ | Ma trận Fact–Dimension quyết định chiều nào lọc được KPI nào | Bus matrix trích từ mô hình hiện hành |
| 75 ★ | Quan hệ trong Power BI và khóa trong PostgreSQL | Hai sơ đồ dùng chung màu Fact/Dimension. PostgreSQL hiện PK/FK theo schema. Power BI hiện cardinality, hướng lọc và quan hệ đang dùng, kèm một ca lọc thật |
| 76 | Hướng lọc và hành vi khi chọn một chiều | Ví dụ bộ lọc truyền tới các biểu đồ đang dùng |
| 77 | Các bảng Mart và dimension thực sự có trong bản demo | Bảng ánh xạ từ bảng/cột của kho sang semantic model |
| 78 | Cách KPI lấy số từ mô hình | Ba ví dụ measure có công thức, logic kỳ và đơn vị |
| 79 ★ | Danh mục dashboard theo loại và cây KPI | Mỗi trang D1–D4 có một nhánh câu hỏi → KPI → bộ lọc. Ghi trang chi tiết/tra cứu ở đúng điểm điều hướng |
| 80 | D1 · Toàn cảnh quy mô nhân sự | Ảnh đầy đủ của bản G5 đang dùng, kèm thông điệp chính |
| 81 ★ | D1 · Đường quy mô và cột biến động cùng trục tháng | Dùng một ảnh toàn trang và phóng to phần 03–07. Chọn T07 và chỉ số thay đổi trên trang |
| 82 | D1 · Cơ quan nào chiếm tỷ trọng lớn | Dùng Top 10 Agency và biểu đồ cơ cấu trên trang đang demo. Chỉ đưa bản đồ vào khi kiểm được đúng trang và ghi rõ kỳ dữ liệu theo bang |
| 83 ★ | D2 · Tiếp nhận và rời đi được đọc theo lượt | Ảnh đầy đủ, ba KPI và cách chọn đúng tháng báo cáo |
| 84 | D2 · Loại hành động nào đóng góp vào chênh lệch | Biểu đồ cơ cấu/kết quả đang sử dụng, ghi category và bộ lọc |
| 85 | D2 · Từ tổng số đến chi tiết loại hành động | Chuỗi ảnh tooltip hoặc điều hướng thực tế đã xác nhận |
| 86 | D3 · Cơ quan nào cần xem sâu | Ảnh đầy đủ và tiêu chí đọc số tuyệt đối, tỷ lệ |
| 87 | D3 · Hai thước đo có thể đổi thứ tự ưu tiên | Trích hai cơ quan từ cùng kỳ và bộ lọc; giải thích xếp hạng |
| 88 ★ | D3 · Từ lựa chọn cơ quan đến trang chi tiết | Chỉ tiêu dùng để chọn cơ quan, thay đổi KPI trước/sau và một lần mở Chi tiết cơ quan bằng drill-through |
| 89 ★ | Định dạng có điều kiện và tooltip giúp đọc biến động | Dùng một thao tác thật để hiện tooltip, chỉ quy tắc màu/DAX và giải thích hai trạng thái |
| 90 ★ | D4 · P2 đối chiếu kỳ báo cáo với kỳ hiệu lực | Ảnh đầy đủ, 725/153.693 lượt lệch kỳ trên phạm vi 03–07 |
| 91 ★ | D4 · Từ kỳ báo cáo T07/2025 truy ra 132 lượt hiệu lực T07/2023 | Cặp ảnh filter và ô dữ liệu/truy vấn đã đối chiếu |
| 92 | Cách diễn giải ngày phát sinh và ngày ghi nhận | Hai câu hỏi dùng hai loại kỳ, giới hạn khi giải thích nguyên nhân |
| 93 | Khi nào hiện 0 và khi nào hiện BLANK | Hai ca theo đúng bộ lọc và ảnh hiển thị tương ứng |
| 94 ★ | Cách giảng viên mở bản G5 dùng để chấm | Ghi link, loại bản và kết quả thử bằng cửa sổ ẩn danh kèm ngày kiểm. Ghi riêng trạng thái `Publish to web` của Power BI và để sẵn ảnh/PDF |
| 95 | Các bước thao tác demo và điểm cần dừng để giải thích | T07 trên D1 → lọc loại hành động D2 → chọn cơ quan D3 → truy 132 lượt ở D4 |

[Website G5](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/) · [Ảnh và PDF G5](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/ban-anh.html) · [Bàn giao Power BI](https://github.com/Linhlss/KDL-2026.1---Nhom13/tree/main/handoff/G5_REPORT)

## 96–105 · Kiểm thử, hiệu năng và nghiệm thu · TV5

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 96 | Bằng chứng kiểm theo từng lớp và người thực hiện | Ma trận nguồn → ETL → DW → SQL–DAX → demo |
| 97 | Kiểm độc lập từ inventory đến số dòng | Một mẫu expected/actual có ký hiệu người chạy và phạm vi |
| 98 | Kiểm grain, khóa và số dòng trước–sau JOIN | Bảng kết quả thực đã có, ghi rõ phiên bản kho |
| 99 ★ | Một KPI đi từ SQL đến DAX trên cùng bộ lọc | Một ca có số kỳ vọng, số thực, kỳ, agency/category và phiên bản |
| 100 | Kiểm tương tác và ca biên trên bản dùng để bảo vệ | Bảng slicer, tooltip, drill-through, reset, 0/BLANK; điền theo lượt TV5 |
| 101 | Thiết kế benchmark Fact so với Mart | Máy, cấu hình, dữ liệu, số lần chạy và điều kiện đo |
| 102 ★ | Tốc độ truy vấn khi dùng Fact và Mart | Trung vị của hai đường truy vấn trên cùng bộ lọc, kèm cấu hình, người đo và bằng chứng hai truy vấn trả cùng kết quả |
| 103 | Index ảnh hưởng thế nào đến kế hoạch truy vấn | Trích EXPLAIN trước–sau, điều kiện đo và query dùng chung |
| 104 | Những mục đã có và những mục còn chờ bằng chứng | Checklist C01–C11 với liên kết minh chứng, lỗi còn mở và người xử lý |
| 105 | Bàn giao gói nộp và phương án khi demo gặp sự cố | Danh sách file, commit/phiên bản, link, ảnh/PDF và lượt tổng duyệt đã có |

Phần đo hoặc đối soát của TV3 được ghi tên TV3 ở slide liên quan. TV5 chỉ chốt PASS cho ca có actual của chính lượt kiểm độc lập. Nếu chưa có lượt kiểm, điền trạng thái thực tế ở slide 97–105. [Kiểm độc lập #70](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/70) · [Benchmark #55](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/55) · [Công bố #36](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/36)

## 106–110 · Kết luận và hỏi đáp · TV1

| Slide | Nội dung | Hình hoặc căn cứ |
| --- | --- | --- |
| 106 ★ | Ba kết luận trả lời trực tiếp ba câu hỏi quản lý | Biểu đồ D1 và mức giảm 17.336 người tháng 07/2025, cơ quan cần xem sâu và khác biệt giữa các vai trò tháng |
| 107 | Giới hạn của dữ liệu và phạm vi sử dụng | Số kỳ, không theo dõi cá nhân, giới hạn bản đồ, phân biệt người và lượt |
| 108 ★ | Ba kết quả kiểm dẫn đến ba quyết định thiết kế | Chạy lại P1 thêm 0 → giữ kiểm nạp lặp. D4 có 132 lượt qua hai kỳ → giữ hai vai trò tháng. So Fact–Mart cùng bộ lọc → ghi rõ đường truy vấn được chọn và điều kiện đo |
| 109 | Nguồn và liên kết tra minh chứng | OPM, tài liệu môn học, repo, runbook, dashboard và trang tài liệu |
| 110 ★ | Hỏi đáp và quay lại phần cần giải thích | Link nhanh đến ERD, ETL/P1, D1–D4/P2 và QA/benchmark |

## Ghép và tổng duyệt

1. **TV1 tạo mục lục và cấp vùng slide.** Dùng ID 01–110 trong lúc ghép để tránh lệch người và tài liệu. Mỗi thành viên tự đưa nội dung vào đúng phần, link minh chứng vào ghi chú và ghi số slide ở checklist chung.
2. **Dùng chung một chuẩn trình bày.** Mỗi slide có một thông điệp và một hình/bảng đủ đọc. Dùng sơ đồ cho quy trình, bảng cho đối soát, biểu đồ cho phát hiện, ảnh Power BI cho tương tác. Ghi kỳ, đơn vị, phạm vi và phiên bản khi cần diễn giải số liệu.
3. **Rà chéo trước khi khóa số liệu.** TV2 ↔ TV3 kiểm trường nguồn và đích. TV3 ↔ TV4 kiểm grain, số SQL/DAX và kỳ. TV5 rà bằng chứng kiểm độc lập. TV1 rà mạch kể, link và các câu kết luận.
4. **Chạy đúng đường ★ khi tổng duyệt.** Dùng cùng bản G5 cho ảnh, số liệu và demo. Chọn T07 ở D1, đọc luồng D2, bấm một cơ quan ở D3 rồi truy 132 lượt ở D4. Có biên nhận P1, bản ảnh và PDF để mở ngay.
5. **Tra từng yêu cầu trước khi nộp.** Gắn slide và minh chứng vào checklist C01–C11. TV2 cập nhật ghi chú về tình trạng ERD ở slide 28 theo phản hồi thực tế của giảng viên. TV4 ghi kết quả kiểm từng link ở slide 94. TV5 đánh dấu ca đã kiểm và ca đang chờ.

[Checklist nhóm #73](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/73) · [Quy định và mốc học kỳ #64](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/64)
