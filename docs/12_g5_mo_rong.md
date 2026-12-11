# Hai phần mở rộng G5

Bản Power BI dùng một cơ sở dữ liệu PostgreSQL riêng tên `workforce_g5_extensions`. Nguồn của dự án vẫn là dữ liệu EHRI công khai. Các tháng 03–06/2025 và SHA-256 đã bàn giao giữ nguyên. Bản demo thêm tháng 07/2025 từ [OPM Federal Workforce Data API](https://data.opm.gov/get-data/api-access).

## Phát hiện và nạp kỳ mới

Khởi tạo kho G5 từ 12 Parquet đã ghim bằng `etl/g3_pipeline.py`. Dùng cùng tệp cấu hình PostgreSQL cho bước cập nhật.

```sh
python etl/opm_update.py --config configs/.env --database workforce_g5_extensions --through 202507
python etl/opm_update.py --config configs/.env --database workforce_g5_extensions --through 202507 --apply
```

Lệnh đầu lấy danh mục OPM và in các kỳ đã có, đủ ba họ để nạp, đang chờ file hoặc có phiên bản khác cần duyệt. Lệnh thứ hai nạp một kỳ đầy đủ còn thiếu. Bỏ `--through` để tìm kỳ tiếp theo trong toàn bộ danh mục. Mỗi lượt ghi biên nhận JSON dưới `reports/opm_update/`. Có thể đổi thư mục dữ liệu thô bằng `--raw-dir`.

Trước khi nạp, trình cập nhật kiểm schema tương thích, SHA-256, số dòng, `count`, kỳ snapshot và định dạng kỳ hiệu lực. Kho ghi nhận danh tính và phiên bản từng file. Ba file, Fact và Mart của kỳ mới được chốt trong cùng giao dịch sau đối soát. Lỗi ở một file giữ nguyên dữ liệu đã công bố trong kho. Khi gặp phiên bản khác của một kỳ đã lưu, trình cập nhật ghi `VERSION_REVIEW` để nhóm quyết định có xây lại một bản riêng hay không.

Nhãn của kỳ mới được rút từ các mã có duy nhất một nhãn trong dữ liệu công bố cùng kỳ. Mã xung đột giữ `Unknown`, độ phủ tham chiếu chính thức giữ `NOT_CHECKED`. K10 chỉ hiện tỷ lệ tham chiếu khi có nguồn và phạm vi xác minh phù hợp.

## Đối chiếu tháng báo cáo và tháng hiệu lực

Mở `bi/powerbi/workforce_mvp_g3_d1/workforce_mvp_g3_d1.pbip` trong Power BI Desktop. Dự án đọc PostgreSQL ở `localhost:5432`, cơ sở dữ liệu `workforce_g5_extensions`. Cấp quyền đọc ba bảng Dimension và năm Mart cho tài khoản Power BI. Sau Refresh, D1–D3 tự liệt kê kỳ đang có trong kho và D4 mở phần đối chiếu hai mốc thời gian.

- **Tháng báo cáo** là kỳ công bố của file OPM. **Tháng hiệu lực** là tháng hành động có hiệu lực theo cột nguồn.
- Biểu đồ và hai thẻ đầu áp cùng các tháng lịch đang chọn lên từng trường. Bảng bên phải liệt kê nhóm lệch tháng và nhóm không rõ tháng hiệu lực trong các file của kỳ báo cáo đã chọn.
- Tỷ lệ lệch dùng số lượt có đủ tháng hiệu lực làm mẫu số. Bảng giữ riêng trường hợp không rõ để người xem thấy mẫu số. Chênh lệch chỉ phản ánh hai mốc thời gian trong dữ liệu.
- Mart `personnel_action_timing_monthly` gộp riêng `fact_accessions` và `fact_separations` ở mức tháng báo cáo, tháng hiệu lực và họ hành động. D4 dùng hai bộ lọc độc lập với D1–D3.

## Bố cục D1–D3 cập nhật theo v16

Các trang D1–D3 dùng menu dọc, khung 1280 × 1050 và hai bảng chi tiết từ [bản v16 của TV4](https://github.com/Linhlss/KDL-2026.1---Nhom13/commit/90ca2307ed0e3e43bb0f455e9db2bb3cc5518faf). Menu mở được D4. Bảng theo tháng dùng các kỳ đã nạp vào kho và theo bộ lọc cơ quan. D3 chỉ đưa cơ quan có mức tăng dương vào bảng tăng. Bộ lọc nhóm hành động trên D2 áp dụng cho biểu đồ và bảng chi tiết loại hành động.
