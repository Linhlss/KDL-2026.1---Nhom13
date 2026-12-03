# Review tuần 2 TV1 TV2 TV4 ngày 02/12/2026

> Lịch sử đợt đầu 02/12. Kết luận hiện hành sau bổ sung nội dung và review đủ 8 task nằm tại [biên bản cuối 02/12](Week2_final_review_20261202.md): 7/8 DONE/PASS, còn L1-10.

Đã review tám task trong yêu cầu của người dùng. **L2-07 và L4-06 DONE/PASS**. L2-07 đạt phạm vi provenance/ref; L4-06 được nhận theo ảnh MVP theo tiêu chí người dùng chốt. Hai task TV1 chưa đủ bằng chứng bàn giao slide; bốn task còn thiếu điều kiện nghiệm thu. Tổng tracker **32/92 DONE/PASS (34,8%)**, tuần 2 **12/22 (54,5%)**.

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
| L4-06 | **DONE/PASS theo ảnh** | Đủ phạm vi MVP; #33 chỉ còn L4-05 |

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

**DONE/PASS theo ảnh.** Người dùng chốt chấp nhận ảnh làm bằng chứng hoàn thành MVP và không yêu cầu PBIX để nghiệm thu task này. Rà lại ảnh `04_model_view.png`, `05_report_total.png`, `07_report_agency.png` cùng bảng SQL/DAX trong `docs/11_mvp_k01_result.md` tại PR48 `592745f6`: đã có mô hình Dim–Mart, bộ lọc Month/Agency, K01/K06/K07 và các giá trị theo hai trạng thái lọc.

Ảnh toàn kỳ 202504 hiển thị K01/K06/K07 = 2.271.969/7.153/24.088. Ảnh lọc AF hiển thị 170.447/270/1.269. Các số này khớp SQL kiểm độc lập cùng ngày. [Bằng chứng và hash ảnh](../evidence/TV1_week2/batch_review_20261202/screenshot_acceptance.json).

Đây là nghiệm thu sản phẩm MVP qua ảnh và tài liệu đã có. Codex chưa mở PBIX, refresh hoặc thực thi slicer/DAX trực tiếp. Những việc đó không còn là điều kiện giữ L4-06 mở theo tiêu chí mới. Không nghiệm thu thay QA độc lập của TV5, full G3 hoặc public. #33 gộp L4-05/L4-06 nên vẫn mở cho phần sửa sơ đồ L4-05.

Kết luận này thay phần yêu cầu PBIX trong review trước đó ngày 30/11 và đợt đầu 02/12; giữ nguyên kết quả kiểm kỹ thuật đã thực hiện.

## Cập nhật một đợt

Đợt đầu 02/12 đã chốt L2-07 và đóng #17 trong một commit. Sau khi người dùng chốt tiêu chí nhận ảnh, bổ sung một commit đồng bộ L4-06 DONE/PASS trong tracker, README, board, đối chiếu ID, biểu đồ và bằng chứng. #33 được sửa nội dung một lần, giữ mở chỉ vì L4-05; không sửa lại #17/#63 hoặc tạo comment. Không sửa task/issue/PR/file của TV5; Google Sheets và website không nằm trong đợt này.
