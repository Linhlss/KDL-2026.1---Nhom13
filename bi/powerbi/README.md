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

## Chưa làm / hạn chế (nhờ review góp ý)
- Chưa có trang tooltip và trang drill-through.
- Nhãn loại hành động `accessions` / `separations` là giá trị gốc tiếng Anh.
- Trục tháng hiển thị `202504`, chưa đổi sang `04/2025`.
- Không dự báo / mùa vụ / YoY vì chỉ có 4 kỳ (quy tắc 8 trong spec dashboard).
- Publish to web do TV4 thực hiện sau khi review xong.
