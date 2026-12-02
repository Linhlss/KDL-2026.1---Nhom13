# Review tuần 2 TV1 TV2 TV4 ngày 02/12/2026

Đã review tám task trong yêu cầu của người dùng. **L2-07 DONE/PASS** trong phạm vi bảng mã có provenance và ref nạp được. Hai task TV1 chưa đủ bằng chứng bàn giao slide; năm task còn thiếu điều kiện nghiệm thu. Tổng tracker **31/92 DONE/PASS (33,7%)**, tuần 2 **11/22 (50,0%)**.

Người review: **Codex theo yêu cầu trực tiếp của người dùng**. Phần TV5 không thuộc đợt này. Giữ người review được phân công, mức tự báo và toàn bộ task TV5. Báo cáo nhóm được kiểm theo nội dung trong slide; không yêu cầu thêm báo cáo dọc chỉ để khớp tên file cũ.

| Task | Kết luận | Điều kiện còn lại |
|---|---|---|
| L1-07 | Chưa xác minh bàn giao slide | Khối TV1 có persona, FR/NFR và cây yêu cầu |
| L1-10 | DOING, chưa nghiệm thu | Quyết định G2 thống nhất và kiểm tới DAX |
| L1-11 | Chưa xác minh bàn giao slide | Khối TV1 bao phủ III.1–III.3 |
| L2-07 | **DONE/PASS** | Giữ giới hạn miền mã, #17 chốt đúng scope |
| L2-11 | DOING/FAIL phần còn thiếu | Giải thích Pearson và gắn output notebook |
| L4-04 | DOING/FAIL bản hiện hành | SCD, phạm vi các chiều và catalog khớp DDL; #63 mở |
| L4-05 | REVIEW/FAIL | Sửa vai trò tháng và tên trường trong sơ đồ; #33 mở |
| L4-06 | REVIEW/FAIL điều kiện bàn giao | Nhận PBIX đúng phiên bản để mở/refresh/slicer/DAX; #33 mở |

## Phạm vi và bằng chứng

Main được kiểm ở `06a620f47614fb998deef367eaf3d69084bab6a1`. Các PR đã đọc: #48 `592745f6`, #66 `c97cd5ab`, #67 `fde35dbc`, #68 `1fc440ca`. Các PR vẫn mở và không được merge trong đợt review này.

[Ma trận máy đọc](../evidence/TV1_week2/batch_review_20261202/review_matrix.json) · [Kiểm provenance/ref](../evidence/TV1_week2/batch_review_20261202/ref_scope_checks.json) · [Kiểm nguồn độc lập](../evidence/TV1_week2/batch_review_20261202/source_verification.json) · [Kiểm database](../evidence/TV1_week2/batch_review_20261202/database_verification.json).

Lượt kiểm nguồn/database cùng ngày trên cùng commit xác nhận: 12 file/9.181.290 dòng khớp hash và metadata; 48 phạm vi Agency/Occupational Series/Duty Station không sai lệch; hai bảng chéo/242 ô khớp. Nạp mới tháng 04 vào database QA tạm giữ 2.303.210 dòng qua Source/Staging/ODS/Fact. PK/FK kỹ thuật được xác thực, lookup không nhân dòng, nhóm pay thiếu/REDACTED không bị ép thành số. Tổng K01/K06/K07 = 2.271.969/7.153/24.088, AF = 170.447/270/1.269. Database tạm đã dừng. Đây là kiểm Codex, không phải chữ ký cá nhân TV5 hoặc thực thi Power BI/DAX.

## Kết luận từng task

### L1-07

Tài liệu `docs/02_requirements.md` có câu hỏi D1–D3 và quy tắc nghiệp vụ. Chưa nhận khối slide TV1 để kiểm đủ persona, FR/NFR có tiêu chí kiểm và cây yêu cầu tổng. Giữ DOING, chưa xác minh. Chấp nhận nội dung tương đương trong slide; không dùng việc thiếu file Markdown/draw.io riêng để kết luận chưa làm.

### L1-10

Có quyết định thực thi của TV3 và phản hồi grain của TV4. Chưa có quyết định chốt G2 thống nhất các bên và đoạn kiểm SQL–DAX được nghiệm thu. Giữ DOING. Bản ghi quyết định có thể nằm trong slide/phụ lục, nhưng phải có nội dung thống nhất và xác nhận thật.

### L1-11

PR66 có chương nguồn/ERD/EDA và chín slide của TV2. Chưa nhận slide chung hoặc khối TV1 để xác minh phần nghiệp vụ/yêu cầu/nguồn III.1–III.3. Giữ chưa xác minh bàn giao. Không yêu cầu viết thêm báo cáo dọc chỉ vì tracker cũ đặt đường dẫn `.md`.

### L2-07

**DONE/PASS.** Điều kiện gốc của #17 yêu cầu provenance, không gán nhãn đoán, tách derived lookup và nạp ref không trùng trong phạm vi khóa. Không yêu cầu mọi miền mã lịch sử phải thành VERIFIED trước khi nhận sản phẩm này.

Lookup có 2.657 dòng: 2.521 READY, 131 REVIEW, 5 UNKNOWN. Không có khóa READY trùng `(relation, report_month, code)`. Provenance đều là DERIVED_LOOKUP; nhãn của nhóm cách ly để trống. Bảng duyệt 131 khóa có 123 trường hợp nhãn đã đối chiếu và 8 HOLD_ORG_SCOPE. DDL có unique index cho READY; loader/model giữ đúng provenance và REVIEWED_TV2, dùng Unknown cho trường hợp không đủ điều kiện. Bằng chứng database và regression trên cùng main xác nhận ref/model nạp được, giữ dòng và xử lý khóa trùng.

Manifest tiếp tục giữ PARTIAL và Grade riêng UNSUPPORTED. K10 chính thức vẫn phụ thuộc VERIFIED/COMPLETE, không lấy tỷ lệ lookup DW làm độ đầy đủ danh mục lịch sử. Chốt #17 theo phạm vi này; không nghiệm thu QA TV5, full G2/G3 hoặc mọi business FK.

### L2-11

PR66 đã có slide 9 tính tay. Ô VA × 0301 có E = 22.763,656027 và đóng góp chi-square = 7.422,580024; tổng chi-square = 1.395.108,202648, V = 0,247801. Số liệu khớp raw/CSV. Phần findings có giới hạn p-value/N lớn. Bộ bàn giao còn thiếu giải thích vì sao tương quan Pearson trên mã phân loại không có ý nghĩa và cần gắn output notebook đã chạy vào phần phương pháp. Giữ DOING/FAIL phần còn thiếu. #20 đã đóng cho EDA L2-10, không mở lại hay dùng việc đóng #20 để tự chốt L2-11.

### L4-04

TV2 đã có đề xuất hoãn nghề/địa điểm/Pay Plan–Grade tại PR67. TV4/TV3 còn chốt SCD hoặc ghi chưa áp dụng, phạm vi triển khai/hoãn và source_field đúng tên DDL. Column dictionary vẫn có mô tả READY-only/Unknown cũ; catalog Separations còn ghi trường chung. Giữ DOING/FAIL bản hiện hành, #63 mở. Không bắt buộc bổ sung tất cả chiều mở rộng để hoàn thành catalog.

### L4-05

Sơ đồ `diagrams/09_dw_logical.drawio` trong main và PR48 vẫn gọi effective_month là inactive/USERELATIONSHIP ở DW, trong khi đây là FK PostgreSQL và Power BI hiện dùng Mart chưa có effective month. Fact event vẫn ghi lookup_state chung thay hai cột agency_lookup_state/category_lookup_state. Bus matrix đã giải thích đúng nhưng sơ đồ chưa đồng bộ. Giữ REVIEW/FAIL, #33 mở.

### L4-06

Đã kiểm ảnh mô hình, total và AF của PR48; số hiển thị khớp SQL. Chưa có PBIX/PBIP/PBIT hoặc link tải trong repo/PR và thư mục đã kiểm. Chưa thể mở, refresh, đổi/reset slicer hay chạy DAX độc lập. Giữ REVIEW/FAIL điều kiện bàn giao, không kết luận TV4 chưa dựng dashboard. #33 chứa cả L4-05/L4-06 nên giữ mở. Public tiếp tục hoãn.

## Cập nhật một đợt

Tracker, README, board, đối chiếu ID, biểu đồ tiến độ và biên bản/evidence được đưa lên repo trong một commit. Chỉ #17 được đóng. #33/#63 cập nhật kết luận một lần và giữ mở. Không tạo comment lặp hoặc thông báo @mention. Không sửa task/issue/PR/file của TV5; Google Sheets và website không nằm trong đợt này.
