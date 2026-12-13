# Power BI · Nhóm 13

| Bản G5 hiện hành | Cách mở |
| --- | --- |
| [Ngoại tuyến](g5/offline/Nhom13_G5_Ban_Chinh_N17.pbip) | Clone hoặc giải nén toàn bộ repo rồi mở PBIP trong Power BI Desktop. Nếu Desktop chưa hiện dữ liệu ở lần mở đầu, chọn **Refresh** để nạp dữ liệu tổng hợp trong mô hình. |
| [Kết nối PostgreSQL](g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip) | Khôi phục dump tổng hợp theo [hướng dẫn bàn giao G5](../../handoff/G5_REPORT/README.md), mở PBIP và chọn **Refresh**. |

D1–D3 có sáu khung mỗi trang. D1 có bản đồ và thẻ kỳ snapshot mới. Báo cáo có D4 Lệch kỳ, trang Chi tiết cơ quan mở từ D3 và hai tooltip theo ngữ cảnh. Cụm bộ lọc dùng khung sáng bo góc.

## Tài liệu kỹ thuật của PBIP v1

Bản PBIP D1–D3 cho gói kỹ thuật G5. [Hướng dẫn mở và kiểm cùng bản](../../handoff/G5_TECHNICAL/DUNG_CHUNG.md). Định dạng PBIP/PBIR (thư mục văn bản, so sánh được bằng diff).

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

Mỗi trang có menu điều hướng, slicer và nút xóa bộ lọc. D1 ưu tiên đường xu hướng, D2 dùng ba thẻ tiếp nhận/rời cơ quan/chênh lệch, D3 đọc mức giảm theo người rồi đối chiếu tỷ lệ. Hai chỉ số thay đổi có định dạng màu theo DAX.

## Measure thêm trong v1
`K08 Color` (personnel_flows_monthly), `Period Status` (workforce_monthly); `K06+K07 Events` đổi format `#,0`.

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
| BI-08 | Dùng nhãn `MM/YYYY` sắp theo khóa tháng. Dùng hàng audit agency đã khớp hash với file active và LOADED. Kiểm phạm vi cơ quan–kỳ trước khi trả 0, kể cả khi file hợp lệ rỗng. K08 trống nếu thiếu một vế. D1–D3 có mốc làm mới mô hình theo UTC. | Có trong bản G5. Đối chiếu mỗi lượt chạy với dump đã ghim. |
| BI-09 | Tooltip cho D1–D3. D2 giữ drill `family → category`. Trang `Chi tiết cơ quan` giữ cơ quan và kỳ từ D3, ghi kỳ ngay trên thẻ. Ba biểu đồ và bảng dùng một trục tháng nội bộ để giữ lịch sử bốn kỳ của cơ quan. K05/K09/K10 vẫn hoãn theo đặc tả. | Đã chỉnh trong mã nguồn cục bộ. **Chờ kiểm trên Power BI Desktop** (QA-14). |

File visual, page đã kiểm hợp lệ với JSON schema Microsoft (`visualContainer` 2.13.0, `page` 2.1.0, `pagesMetadata` 1.1.0, `report` 3.3.0). Các ca AG, BO và Xóa bộ lọc đã chạy thật trong Power BI Desktop (TV4, 07/12/2026); bằng chứng độc lập vẫn cần TV5.

Sửa thêm ngoài danh sách: thẻ K02 không còn chữ "Giảm" và icon mũi tên xuống cố định (sai khi cơ quan tăng, ví dụ AG +738); thay bằng icon hai chiều và dòng "Lệch so với kỳ liền trước".

## Chưa làm / hạn chế (nhờ review góp ý)
- Ba trang phụ (hai tooltip, một drill-through) hiện thành tab trong Desktop nhưng được đặt `HiddenInViewMode`, nên không hiện trong menu khi xem hoặc publish.
- K05, K09, K10 chưa hiển thị. Measure K10 chỉ trả giá trị khi có một tháng, một họ, một trường, danh mục VERIFIED/COMPLETE và mẫu số dương.
- Trục lịch sử trên trang drill-through là bảng tính từ `dim_month` trong semantic model. Nguồn PostgreSQL vẫn gồm 3 Dimension và 4 Mart. Các measure lịch sử dùng lại KPI của báo cáo cho từng tháng trên trục.
- Không dự báo / mùa vụ / YoY vì chỉ có 4 kỳ (quy tắc 8 trong spec dashboard).
- Publish to web do TV4 thực hiện sau khi review xong.

## Kiểm lại trong Power BI Desktop

1. Mở và refresh từ dump G3. Xác nhận ba slicer tháng hiện 03–06/2025 theo thứ tự, D1/D3 đồng bộ và đặt lại về 04/2025. Kiểm biểu đồ xu hướng còn đủ kỳ khi chọn AF.
2. D2, 04/2025: xác nhận phạm vi tất cả cơ quan có 7.153 / 24.088 / −16.935 lượt và AF có 270 / 1.269 / −999 lượt. AA có snapshot, không có lượt và có dữ liệu hai họ ở toàn kỳ, nên hiện 0 / 0 / 0. Nếu thử dữ liệu giả lập thiếu họ Separations, K07 và K08 phải BLANK. Tệp rỗng có hàng audit khớp nguồn active và LOADED vẫn cho 0 khi cơ quan có dữ liệu phạm vi.
3. Xem tooltip và đi sâu vào loại hành động. Từ bảng D3 tháng 04/2025, drill-through AF. Thẻ kỳ vọng hiện `AF, 04/2025`. Bảng lịch sử có bốn kỳ và kỳ 04 có 170.447 người, thay đổi −1.303 người. Quay lại D3 và xác nhận kỳ 04 giữ nguyên. Lặp lại với BO tháng 05 từ bảng D3 để kiểm trường hợp kỳ 04 vắng và thay đổi kỳ 05 trống. Chụp ảnh màn hình và lưu SHA report cùng checksum dump.
4. Sau khi refresh toàn bộ mô hình, so mốc UTC ở chân D1–D3. Cả ba trang đọc cùng một giá trị lưu trong bảng tính `report_refresh`. Đổi slicer hoặc chuyển trang không làm thay đổi mốc. Refresh lại ở phút khác để kiểm mốc cập nhật. Phạm vi dữ liệu vẫn căn theo tháng nghiệp vụ ghi rõ trên báo cáo.
