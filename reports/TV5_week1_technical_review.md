# Kết quả kiểm chứng phần việc tuần 1 của TV5

**Kết luận: L5-01 và L5-02 đạt phạm vi kiểm tra kỹ thuật của tuần 1. L5-03 hoãn, chưa kiểm công bố.**

Ngày kiểm: 29/11/2026. Người thực hiện: **Codex theo yêu cầu TV1**. Đây là kết quả review kỹ thuật của trợ lý; không ghi chữ ký cá nhân của TV1 hoặc TV5. TV1 đã xác nhận hai task qua [tin nhắn trực tiếp](../evidence/TV5_week1/TV1_acceptance_20261129.md); tracker chuyển DONE/PASS sau review kỹ thuật. Không cộng kết quả này thành nghiệm thu DB/ETL/Power BI hoặc toàn bộ tiêu chí môn học.

## Đối chiếu từng đầu việc

| Task | Điều phải có | Bằng chứng đã kiểm | Kết luận |
|---|---|---|---|
| L5-01 | Kế hoạch kiểm thử, ma trận nghiệm thu, cách ghi và xử lý lỗi | Đủ Q01–Q15, C01–C11, owner/reviewer, đầu vào, thao tác, expected/actual, status, evidence; sổ phát hiện có người xử lý, hạn, cách tái hiện và retest | PASS phạm vi sản phẩm kế hoạch tuần 1. Các kịch bản chưa thực thi vẫn NOT_RUN/PARTIAL |
| L5-02 | Kiểm độc lập inventory, số đếm, checksum/version và nghĩa trường cốt lõi | Chạy lại scanner trong workspace tách biệt; đủ 12 Parquet, 9.181.290 dòng, 301.504.795 byte, 804 file-field, 64 mục Dictionary; 6.848 phép đo trùng kết quả đã nộp, 0 FAIL | PASS phạm vi audit nguồn và định nghĩa tuần 1. Miền mã lịch sử và PK/FK nghiệp vụ chưa được nghiệm thu |
| L5-03 | Kiểm công bố phối hợp TV4 | Có hồ sơ hoãn và checklist PUB-01…06 để dùng khi công bố | DEFERRED_NOT_TESTED; không tính PASS và không chặn hai gói tuần 1 hiện làm |

## Những số đã tái kiểm

- Employment tháng 03: **2.289.192**; tháng 04: **2.271.969**; thay đổi **−17.223 người**.
- Accessions tháng 04: **7.153**; Separations: **24.088**; chênh lượt hành động **−16.935**.
- Có **593** lượt hành động lệch tháng hiệu lực với tháng trong tên file: 269 Accessions và 324 Separations.
- 9.181.290 là tổng bản ghi của ba họ qua bốn kỳ, không phải số người duy nhất.

## Phương pháp và giới hạn

Đã đọc mã audit và đối chiếu ý nghĩa các trường cốt lõi với định nghĩa OPM lưu trong hồ sơ. Mã audit được sao chép cùng các đầu vào đối chiếu vào thư mục tạm riêng, quét lại 12 raw gốc ở chế độ đọc, rồi so từng `test_id/scope/expected/actual/status/tolerance` với lượt đã nộp. Không sửa raw, tài liệu nguồn hoặc kết quả chạy gốc của TV5.

12 điều kiện review đều PASS. Phép đo 6.848 PASS là các so sánh nguồn, không phải 6.848 kịch bản toàn hệ thống. 61 mục Dictionary dùng định nghĩa raw; 3 mục `report_month` là trường dẫn xuất. Miền mã đúng kỳ vẫn PARTIAL; `grade` đơn lẻ không trở thành khóa toàn cục.

Chưa chạy DB/ETL, benchmark, SQL–DAX hoặc link public trong lượt review này. Những phần đó không được cộng vào tiến độ tuần 2–3. Lượt review kỹ thuật ban đầu được thực hiện trên hồ sơ cục bộ. Xác nhận TV1 được bổ sung sau review theo liên kết ở trên.

## Cách đọc biểu đồ đã cập nhật

- **Đã kiểm chứng kỹ thuật tuần 1: 2/2 việc hiện làm = 100%.** Một task công bố được hiển thị riêng là hoãn.
- **Trên ba task tuần 1 ban đầu: 2/3 = 66,7%.** Không xóa task hoãn khỏi tracker gốc.
- **Trong chín task tuần 1–3: 2/9 = 22,2% đã kiểm chứng kỹ thuật.** Tuần 2 và 3 chưa được cộng.
- **Nghiệm thu chính thức trong tracker: 2/9.** L5-01/L5-02 đã DONE/PASS, người xác nhận TV1 ngày 29/11/2026. Biểu đồ cho phép xem riêng chỉ số này.

## Bằng chứng review

- [Kết quả máy đọc và 12 điều kiện review](../evidence/TV5_week1/review_20261129/review.json).
- [Chương trình tái kiểm tách biệt](../evidence/TV5_week1/review_20261129/review.py).
- [Summary lượt chạy lại](../evidence/TV5_week1/review_20261129/replay/summary.json).
- [6.848 so sánh lượt chạy lại](../evidence/TV5_week1/review_20261129/replay/checks.csv).
- [Hash đầu vào và bằng chứng gốc trước/sau](../evidence/TV5_week1/review_20261129/protected_hashes.json).

## Việc TV5 làm tiếp

Chuyển sang L5-04/L5-05: chạy môi trường QA riêng, kiểm pipeline và từng quan hệ nguồn; sau đó L5-06 đối soát MVP cùng filter với TV4. Khi tới L5-07/L5-08/L5-09, kiểm đủ 12 file, rerun và SQL–DAX. Giữ nguyên phát hiện miền mã lịch sử để TV2 bổ sung căn cứ.
