# Rà soát bản G5 v18 · Nhóm 13

G5 tích hợp giao diện từ TV4 `f3dfe8140ae282d72e893c98432e3be1cd6a3117` lên gói bàn giao `3b78ec60435922c4015379553c0942ce29398250`. Mã SHA-256 của bộ nguồn đã kiểm là `d1598d02a41725c832bc7ce7dc50d413b4f03b4bc8a292243b70d00986d3855a`.

## Các thay đổi đã ghép

- D1 dùng biểu đồ xu hướng toàn chiều ngang và giữ bảng cơ quan cùng lịch sử các kỳ. D2 dùng bố cục luồng mới và đặt bộ lọc nhóm hành động cạnh biểu đồ cơ cấu. D3 dùng các bảng xếp hạng theo số người và tỷ lệ. Ba trang giữ hai bảng chi tiết G5 ở phần cuộn bên dưới.
- D1–D3 có nút mở D4, khôi phục nút đặt lại bộ lọc, lọc kỳ đến 07/2025 và giữ đồng bộ tháng D1–D3. Các trang tooltip và trang drill-through được giữ trong báo cáo. Phụ đề trên nền màu đã đổi sang chữ trắng. Ghi chú tỷ lệ ghi rõ mẫu số là quy mô kỳ trước.

## Kết quả kiểm

- **PBIR đạt.** Kiểm 190 visual, 208 tham chiếu trường và 8 quan hệ đang hoạt động. Đã đối chiếu ba bookmark đặt lại bộ lọc, các đích điều hướng và phạm vi tác động của bộ lọc nhóm hành động. [Cấu trúc PBIR](PBIR-validation.json) · [Tương tác trong cấu hình](PBIR-interactions.txt)
- **Đã xuất đủ bốn trang** sau khi mở D4 và thu phóng 80% trước khi xuất. Bản xuất lần đầu bị cắt phần cuối D4. [PDF D1–D4](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/f51de317b79beba69e69f9b382eb6c5b340c3848/handoff/G5_REPORT/evidence-v18/G5-D1-D4.pdf) · [Biên nhận kiểm ảnh](PDF-check.json)
- **Refresh mô hình ngoại tuyến đạt.** Mở bằng Power BI Desktop, làm mới mô hình và xuất tệp PBIX chứa dữ liệu nhúng. [Refresh](Desktop-refresh.json) · [Kiểm tệp PBIX](PBIX-check.json)
- **DAX đạt 34/34 ca** trên Power BI Desktop với dữ liệu nhúng. Số tham chiếu lấy từ bản dump tổng hợp đã khôi phục và truy vấn độc lập trên PostgreSQL. Các ca bao gồm tháng 07/2025, phân biệt 0 với ô trống, lịch sử và hai nhãn tháng. [Đối soát SQL–DAX](DAX-SQL-v18.json)
- **P1 cập nhật kỳ OPM.** Báo cáo xem được dữ liệu 03–07/2025 với **2.224.444 người** cuối tháng 07. Mã ETL và dump của gói G5 được tái sử dụng. Minh chứng nạp tháng 07 trong bàn giao G5 trước đó vẫn dùng được cho phần chạy luồng.
- **P2 đối chiếu kỳ báo cáo và kỳ hiệu lực.** D4 đạt **725/153.693 lượt lệch kỳ**. Riêng tháng báo cáo 07/2025 có **132 lượt** mang kỳ hiệu lực 07/2023.

Gói ngoại tuyến dùng dữ liệu tổng hợp đã chốt đến 07/2025. Gói PostgreSQL phục vụ cập nhật từ kho. Lượt kiểm Refresh trong tài liệu này là lượt xử lý mô hình ngoại tuyến trên Desktop. Các thao tác rê tooltip và mở chi tiết theo cơ quan cần xác minh trên cửa sổ demo nếu dùng khi bảo vệ.
