# Rà v16 của TV4 và bản tích hợp G5

Bản v16 gốc ở commit `90ca230`. Bản G5 chờ kiểm Power BI ở commit `1244a93`. [Mã nguồn v16](https://github.com/Linhlss/KDL-2026.1---Nhom13/commit/90ca2307ed0e3e43bb0f455e9db2bb3cc5518faf)

| Phần | Kết quả rà và điều chỉnh |
|---|---|
| Tháng dữ liệu | v16 ghim kỳ 03–06/2025. Bản G5 dùng các tháng đã nạp và cho hai bảng lịch sử hiển thị cả 07/2025. |
| Xếp hạng D3 | Bảng cơ quan tăng của v16 chỉ sắp xếp. Bản G5 lọc mức tăng dương và giữ trạng thái thiếu kỳ. |
| Bố cục | Đưa menu dọc, trang cuộn và sáu bảng chi tiết vào D1–D3. Menu mở được D4. |
| D2 và tương tác | Bộ lọc nhóm hành động áp dụng cho biểu đồ và bảng loại hành động. Kiểm mã xác nhận nút đặt lại, liên kết tooltip và drill-through của G5 vẫn có đủ. |
| P1 và P2 | Mã ETL, SQL, mô hình và dump giữ nguyên. P2 giữ hai bộ lọc D4 và cập nhật định dạng thẻ số. |

Đã kiểm PBIR trên 185 thành phần và khôi phục dump để tính số SQL cho 12 ca kiểm mới. [File HTML đi kèm](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/f51de317b79beba69e69f9b382eb6c5b340c3848/handoff/G5_REPORT/Tien_do_Nhom13_G5.html) ghi rõ các ảnh minh chứng hiện có thuộc G5 `14ff2db`.

Power BI Desktop mở được bản v16 tích hợp. Lượt Refresh, đối chiếu DAX và xuất ảnh D1–D4 của bản v16 chưa có kết quả. Bản mở ngoại tuyến nằm trong [G5-v16-PowerBI-offline.zip](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/d83d97b85cf284503874d5e3cdafdef88f79d335/handoff/G5_REPORT/G5-v16-PowerBI-offline.zip). Sau khi giải nén, mở `PowerBI/Nhom13_G5_V16.pbip` trên Windows.
