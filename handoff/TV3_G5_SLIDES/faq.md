# TV3 — câu hỏi bảo vệ và bằng chứng mở nhanh

| Câu hỏi | Trả lời | Mở tiếp |
|---|---|---|
| Một dòng Fact đại diện cho ai? | Một dòng nguồn của họ tương ứng. Ordinal là dấu vết kỹ thuật, không phải ID nhân viên xuyên kỳ. Không cộng nhiều snapshot thành số người duy nhất. | Slide 48–50; DDL và mapping trong Sources |
| Tại sao không JOIN ba Fact raw? | Grain khác nhau; JOIN có thể nhân dòng. Aggregate riêng theo kỳ/agency trước khi kết hợp vào Mart. | Slide 50, 55; sql/04_create_marts.sql |
| Report month khác effective month ra sao? | K01 theo snapshot; K06/K07 theo report; D4 đọc cả report/effective. Giữ nguyên 132 lượt July có effective July 2023, chưa xác minh nguyên nhân. | Slide 53, 69; sql/tests/12_g5_action_timing.sql |
| Khóa surrogate khác giữa hai dump có phải sai? | So dữ liệu nghiệp vụ theo khóa tự nhiên, bỏ surrogate khi so chéo. Trong mỗi gói khóa/FK phải nhất quán. | technical_evidence.json, 8 bảng fingerprint |
| Tại sao NULL/REDACTED không đổi thành 0? | Giá trị thiếu/ẩn khác giá trị đo bằng 0. Giữ state, giữ dòng, dùng Unknown key 0 khi lookup không map. | Slide 62; docs/08_dimension_policy.md |
| P1 có tự chạy theo lịch không? | Đây là CLI do người vận hành gọi; chưa có scheduler định kỳ. Có giới hạn through và review nguồn trước apply. | Slide 65; etl/opm_update.py |
| Nếu lỗi ở họ thứ hai? | Ba họ cùng transaction; fixture gây lỗi ở họ thứ hai xác nhận rollback cả kỳ. July thật có receipt riêng. | Slide 66–67; p1_regression.json và opm_receipts |
| Chạy lại làm gì để tránh trùng? | So 18 phạm vi count/digest, loại timestamp audit; giữ hash nguồn riêng. P1 lặp trả NO_NEW_MONTH, 0 dòng thêm. | Slide 64, 66; g5_before_may/g5_after_may/g5_after_repeat.json |
| Dump gọn có dựng được ODS/Fact không? | Không. Dump gọn gồm 3 Dim + 5 Mart; dựng đầy đủ phải dùng Parquet hoặc full backup. Schema-only chỉ có cấu trúc. | Slide 56, runbook |
| Benchmark chứng minh nhanh hơn trên mọi máy? | Chỉ là lượt đo TV3 ngày 13/12: một warm-up, ba lượt, không reset cache. TV5 phải đo riêng, giữ EXPLAIN và cấu hình. | Slide 57; reports/week5/benchmark/TV3_20261213 |
| Đã nghiệm thu Power BI chưa? | Dump/SQL đã kiểm ở TV3; Refresh, actual DAX mới trên Windows và TV5 độc lập vẫn PENDING. | Slide 68–69; recipient_acceptance.csv |

Các đường dẫn trong cột “Mở tiếp” tính từ gốc repository. Liên kết chi tiết từng trang nằm trong Notes/Sources của PowerPoint và slide_coverage.csv.
