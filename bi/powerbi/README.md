# Dashboard Power BI v1 (D1, D2, D3) — TV4

Bản dashboard v1 để cả nhóm review. Định dạng PBIP/PBIR (thư mục văn bản, so sánh được bằng diff).

## Cách mở
1. Cần Power BI Desktop bản mới (bật *Power BI Project* trong Options → Preview features nếu chưa có).
2. Cần PostgreSQL local `localhost:5432`, database `workforce_g3b_tv4` (mô hình 3 Dim + 4 Mart, 8 quan hệ).
3. Mở `workforce_mvp_g3_d1/workforce_mvp_g3_d1.pbip`, chọn **Refresh** khi được hỏi thông tin đăng nhập.

## Nội dung
| Trang | Câu hỏi | Biểu đồ chính |
|---|---|---|
| D1 Tổng quan | Headcount đang xu thế nào? | Đường headcount, cột thay đổi K02 theo tháng, Top 10 cơ quan |
| D2 Luồng nhân sự | Vào và ra bao nhiêu lượt? | Cột tiếp nhận/rời, K08, theo loại hành động (drill nhóm → category), Top 10 cơ quan rời đi |
| D3 Thay đổi | Cơ quan nào thay đổi nhiều? | Top 10 giảm nhiều (người), Top 10 giảm nhanh (%), bảng so sánh hai kỳ |

Mỗi trang: tiêu đề, menu điều hướng giữa 3 trang, slicer tháng/cơ quan, nút xóa bộ lọc, 4 thẻ KPI có icon, màu điều kiện bằng DAX (`MoM Color`, `K08 Color`), ghi chú "Cách đọc", nguồn dữ liệu.

## Measure thêm trong v1
`K08 Color`, `Selected Month` (personnel_flows_monthly), `Period Status` (workforce_monthly); `K06+K07 Events` đổi format `#,0`.

## Số đối chiếu (tháng 202504, tất cả cơ quan)
K01 2,271,969 · K02 −17,223 · K03 −0.75% · K06 7,153 · K07 24,088 · K08 −16,935 · AF 170,447 (7.5%).

## Sửa theo review của TV1 (PR #71)
| Mục | Thay đổi | Trạng thái |
|---|---|---|
| BI-01 | `Prev Month Key` dùng `EDATE` lấy đúng tháng lịch liền trước; `K01 Prev` BLANK khi thiếu kỳ, nên K02/K03/`Period Status` đúng | Đã sửa; kiểm trong Desktop: BO tháng 202505 cho K01 Prev trống, K02/K03 trống, trạng thái *Thiếu một kỳ* (đạt) |
| BI-02 | Bỏ khoảng cố định 2,2–2,3 triệu của trục Y biểu đồ đường D1 | Đã sửa |
| BI-03 | Biểu đồ đường D1 và các biểu đồ theo tháng sắp theo `month_key` tăng dần | Đã sửa |
| BI-04 | Thêm `K02 Decline`, `K03 Decline` (chỉ trả giá trị khi âm); hai Top 10 giảm lọc theo measure này + TopN + *is not blank* | Đã sửa; kiểm: AG tháng 202504 (+738) cho hai Top 10 trống (đạt) |
| BI-05 | Slicer tháng D1 và D3 cùng sync group `snapshot_month`; D2 độc lập | Đã sửa; kiểm: danh sách tháng và đồng bộ D1→D3 (đạt) |
| BI-06 | Slicer tháng chỉ liệt kê 202503–202506 (bộ lọc mức visual); giữ chọn một tháng bắt buộc | Đã sửa; nút *Xóa bộ lọc* đưa về 202504 và All (đạt, QA-09) |
| BI-07 | `MoM Color`: vàng `#E9A23B` đổi `#8A4B00`, xám `#9AA0A6` đổi `#5B6877` (đạt tương phản chữ) | Đã sửa |
| BI-08 | Nhãn `MM/YYYY`, phân biệt 0 và BLANK cho flows | **Một phần**: đã có `dim_month[month_label]` (MM/YYYY, sắp theo month_key) và `dim_action_category[family_label]` (Tiếp nhận / Rời cơ quan), bỏ placeholder `[ngày]`, rút gọn "Cách đọc". Còn: quy ước 0 vs BLANK cho flows (bàn với TV3); cần Refresh dữ liệu sau khi mở để tính cột mới |
| BI-09 | 2 trang tooltip (`Tooltip cơ quan` cho D1/D3, `Tooltip luồng nhân sự` cho D2) kèm đơn vị, phạm vi, cách đọc thiếu kỳ; trang drill-through `Chi tiết cơ quan` từ D3 (headcount, K02, flows theo tháng, bảng chi tiết). D2 giữ drill `family → category`. K05/K09/K10 vẫn hoãn theo đặc tả | Đã làm; tooltip kiểm trong Desktop 13/12/2026 (QA-14 PASS: D1/D2/D3, VA 04/2025 khớp bảng So sánh hai kỳ); drill-through D3 → Chi tiết cơ quan đã kiểm với AF |

File visual, page đã kiểm hợp lệ với JSON schema Microsoft (`visualContainer` 2.13.0, `page` 2.1.0, `pagesMetadata` 1.1.0). Các ca AG, BO và Xóa bộ lọc đã chạy thật trong Power BI Desktop (TV4, 07/12/2026); bằng chứng độc lập vẫn cần TV5.

Sửa thêm ngoài danh sách: thẻ K02 không còn chữ "Giảm" và icon mũi tên xuống cố định (sai khi cơ quan tăng, ví dụ AG +738); thay bằng icon hai chiều và dòng "Lệch so với kỳ liền trước".

## Chưa làm / hạn chế (nhờ review góp ý)
- Tooltip trang báo cáo: biểu đồ chỉ khai báo `visualTooltip.section` (không thêm `show`/`type`, nếu không Desktop bỏ qua và hiện tooltip mặc định); trang tooltip dùng thẻ `card` riêng cho từng chỉ số.
- Ba trang phụ (hai tooltip, một drill-through) hiện thành tab trong Desktop nhưng được đặt `HiddenInViewMode`, nên không hiện trong menu khi xem hoặc publish.
- K05, K09, K10 chưa hiển thị (hoãn theo đặc tả).
- Nhãn loại hành động `accessions` / `separations` là giá trị gốc tiếng Anh.
- Cột tính mới `month_label` và `family_label` chỉ có giá trị sau khi **Refresh** trong Power BI Desktop (cần PostgreSQL local).
- Không dự báo / mùa vụ / YoY vì chỉ có 4 kỳ (quy tắc 8 trong spec dashboard).
- Publish to web do TV4 thực hiện sau khi review xong.

## Giao diện v15
Thanh menu dọc bên trái (nút D1/D2/D3, trang đang chọn tô màu), thẻ/biểu đồ có bóng nhẹ. Mỗi trang cao 1050 và cuộn dọc (FitToWidth); phần dưới có 2 bảng chi tiết mỗi trang (D1: theo cơ quan, theo tháng; D2: theo cơ quan, theo loại hành động; D3: cơ quan tăng nhiều nhất, theo tháng). Đã thử sparkline trong thẻ KPI nhưng hiển thị lỗi nên bỏ.

## Giao diện v17
Bố cục theo mẫu tham chiếu: sidebar màu bên trái (tiêu đề, slicer, nút xóa bộ lọc, cách đọc, nguồn), nút chuyển trang D1/D2/D3 nằm ngang phía trên, 4 thẻ KPI có dải tiêu đề màu, mỗi trang có 1 biểu đồ chủ đạo rộng toàn hàng (D1 xu hướng headcount, D2 tiếp nhận và rời theo tháng, D3 top 10 giảm nhiều nhất) rồi 5 biểu đồ phụ. Slicer Loại hành động (D2) nằm ngay trên biểu đồ cơ cấu và chỉ lọc biểu đồ đó. Thông điệp mỗi trang ghi rõ phạm vi toàn liên bang. Tiêu đề biểu đồ có nền màu. Thêm measure `K02 Growth`, `K03 Growth` (chỉ dương) cho top tăng. Trang cuộn dọc (cao 996).
