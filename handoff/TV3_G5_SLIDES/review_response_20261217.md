# TV3 — phản hồi review TV1 ngày 17/12/2026

Nguồn yêu cầu: [nhận xét Linhlss trên PR #76](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/76#issuecomment-7800348527), bản được review `7de9272`. Bản sửa giữ 25 slide và Notes/Sources, cùng đường dẫn PPTX/PDF để PR cập nhật tại chỗ.

| Slide | Chỉnh sửa trong bản 17/12 |
|---|---|
| 45 ★ | Tô đường K01 của AF tháng 04, hiện tên Fact/Mart và D1. Giới hạn khóa dòng ở Staging–ODS–Fact, nêu grain Mart theo tháng/cơ quan. |
| 46 | Viết rõ PyArrow đọc schema/metadata và kiểm count. Gắn Python với điều phối, PostgreSQL với lưu kho. |
| 47 | Đổi trạng thái thành chờ TV4 Refresh Windows. Giữ cấu hình Mac gắn đúng lượt TV3. |
| 48 ★ | Đổi tiêu đề đi đến Fact, hiện chuỗi count='1' và số count_value=1. Rút nhãn snapshot để số đi cùng trường. |
| 49 | Đổi tiêu đề chỉ nói định danh tệp. Bổ sung link run_manifest thật trong Sources, không tự tạo mã lượt nạp. |
| 50 ★ | Viết đơn vị K01 là người tại tháng snapshot, K06/K07 là lượt theo tháng báo cáo. Giữ hiệu lực riêng cho D4. |
| 51 | Thay ma trận bằng sơ đồ Dimension–Fact 1:N chỉnh sửa được, có tên bảng, PK/FK và màu đường theo Dimension. Giữ chú thích FK ghép về ODS. |
| 52 | Ghi PK ghép ở Fact và FK ghép về ODS Employment, thêm dẫn tới mẫu thật ở 48. |
| 53 | Nêu hai kỳ 07/2025 và 07/2023, gắn một dòng minh họa. Tách cờ DQ khỏi số tổng 132 ở 69. |
| 54 | Ghi 2.271.969 là tổng cộng các agency từ kết quả query. |
| 55 ★ | Tô hàng Workforce nối K01–D1. Ghi đúng điều kiện K10 VERIFIED/COMPLETE và eligible_rows > 0. Chuyển benchmark sang trang 57. |
| 56 | Dùng cách gọi 8 bảng dành cho BI, gồm 3 Dim + 5 Mart. Nêu gói N17 và TV3 khác SHA nhưng khớp nghiệp vụ. |
| 57 | Tách hai bảng: Fact/Mart và trước/sau index. Nêu query K01 Agency 04/2025, median 3 lượt sau warm-up, máy TV3 và giới hạn cache. |
| 58 | Nêu trường lọc snapshot_month_key và agency_code của AF, dùng lại màu K01 từ 45. |
| 59 ★ | Nối đủ J02–J03 và J05–J06 theo mạch hai hàng. Ghi J03–J05 là một audit baseline, J06 sau lượt dựng. Tách P1 với 3 họ và so Fact–Mart trước commit. |
| 60 | Cụ thể hóa count=1 của P1. Ghi kiểm trong apply và rollback cả kỳ khi lỗi. |
| 61 | Dùng REDACTED và cờ PAY_REDACTED làm ví dụ cụ thể, tái dùng biến đổi count ở 63. |
| 62 | Viết pay_state='NULL' để phân biệt nhãn text. Tách quy tắc Unknown khỏi số đo lương tháng 04. |
| 63 ★ | Thêm dải biến đổi thật file 4/dòng 26. Giữ bảng đếm dòng, ghi 120/94/410 là số nhóm Mart và đối soát tổng KPI theo kỳ. |
| 64 | Giới hạn count/hash ở các cột đã chọn trên 18 đối tượng. Nêu riêng rerun tháng 05 và P1 lặp sau tháng 07, raw hash riêng, bỏ audit timestamp. |
| 65 | Thể hiện kế hoạch --through 202507 và nạp với --apply. Thống nhất cách ghi 07/2025. |
| 66 ★ | Thêm hai nhãn bấm mở JSON APPLIED và NO_NEW_MONTH, timestamp bắt đầu cùng UTC+7. Phân biệt 2.254.844 bản ghi với 2.224.444 người trên D1. |
| 67 | Hiện mã test rollback và PASS/trạng thái trước–sau. Notes phân biệt fixture 8 bảng với ca vận hành 18 đối tượng. |
| 68 | Ghi TV3 restore DB tạm ngày 16/12, 8 bảng khớp nghiệp vụ theo khóa tự nhiên. Giữ tạo dw/mart, cổng model 55413 và --exit-on-error trên một dòng. |
| 69 | Ghi KPI kỳ vọng từ SQL, đơn vị người/lượt của D1/D2. Nêu D4 báo cáo 07/2025, hiệu lực 07/2023, 132 lượt và nguồn đối soát. |

## Những kết quả chưa thể cập nhật

Chưa nhận bằng chứng TV4 Refresh N17 trên Windows hoặc ảnh actual D1/D2/D4 cùng version. Vì vậy 68–69 giữ trạng thái chờ và ghi chú đỏ, không dùng số SQL để gọi là DAX đã chạy. Chưa có máy demo được nhóm xác nhận, QA/benchmark TV5 độc lập, tiếp nhận tự dựng và file slide chung. Hai lượt diễn tập vẫn NOT_RUN, freeze vẫn chờ TV1.

Không nạp lại tháng 07 trên môi trường trình chiếu chưa xác nhận. Hai biên nhận trên 66 là lượt TV3 đã lưu ngày 13/12 theo giờ Việt Nam. Sau khi chốt máy, dùng biên nhận nạp đầu và chỉ thử lượt lặp theo runbook trên đúng DB.

Giữ bảy trang chính 45, 48, 50, 55, 59, 63, 66. Kịch bản nói có mục tiêu 480 giây. Nếu TV1 gộp thao tác vào cùng thời lượng, dùng 435 giây nói + 45 giây thao tác rồi ghi actual khi tập. Báo cáo Word ngày 16/12 giữ nguyên vì đợt này sửa slide và lời dẫn, số liệu/hồ sơ kỹ thuật không đổi.
