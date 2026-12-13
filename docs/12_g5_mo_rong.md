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

Mở [PBIP PostgreSQL của bản chính G5](../bi/powerbi/g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip) trong Power BI Desktop. Bản bàn giao dùng database `workforce_g5_extensions` tại `127.0.0.1:55413`. Xem [hướng dẫn restore và Refresh](../handoff/G5_REPORT/README.md). D4 mở phần đối chiếu hai mốc thời gian.

- **Tháng báo cáo** là kỳ công bố của file OPM. **Tháng hiệu lực** là tháng hành động có hiệu lực theo cột nguồn.
- Biểu đồ và hai thẻ đầu áp cùng các tháng lịch đang chọn lên từng trường. Bảng bên phải liệt kê nhóm lệch tháng và nhóm không rõ tháng hiệu lực trong các file của kỳ báo cáo đã chọn.
- Tỷ lệ lệch dùng số lượt có đủ tháng hiệu lực làm mẫu số. Bảng giữ riêng trường hợp không rõ để người xem thấy mẫu số. Chênh lệch chỉ phản ánh hai mốc thời gian trong dữ liệu.
- Mart `personnel_action_timing_monthly` gộp riêng `fact_accessions` và `fact_separations` ở mức tháng báo cáo, tháng hiệu lực và họ hành động. D4 dùng hai bộ lọc độc lập với D1–D3.

## Trình bày hai phần mở rộng

D1 có khung P1 báo kỳ mới nhất đã nạp. Biểu đồ quy mô và biến động hiển thị năm tháng, kể cả khi chọn một tháng để lọc trang. D4 có bộ lọc riêng cho kỳ báo cáo và nhóm hành động.

[Mở G5 trên web](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/) · [Trang D4](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/#d4).
