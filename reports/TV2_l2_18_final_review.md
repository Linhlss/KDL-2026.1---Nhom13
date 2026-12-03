# L2-18 · Tổng duyệt EDA và Power BI của TV2

Ngày 03/12/2026, TV2 tái lập phép tính EDA từ Parquet gốc và đối chiếu một ca K01 với bản xuất Mart và ảnh Power BI đã lưu. **Hai phép kiểm đạt trong phạm vi bằng chứng dưới đây.** Lượt tổng duyệt trực tiếp trên bản Power BI dùng để thuyết trình chờ TV1 và bản `.pbix` của nhóm.

## 1. Tái lập bảng chéo Agency × mã nghề

Dùng `employment_202504_v4.parquet`, kỳ snapshot `202504`. SHA-256 `d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72` khớp inventory baseline. Giữ mã nghề dạng văn bản. Mỗi trục lấy 10 mã có tần suất biên cao nhất, xếp theo mã nếu bằng tần suất và gom các mã còn lại vào `(Other)` theo cách trong notebook. [Inventory](../docs/03_source_inventory.csv) · [Notebook EDA](../notebooks/01_eda.ipynb)

| Phép kiểm | Kết quả tái lập |
| --- | ---: |
| Dòng đủ điều kiện / tổng số dòng | 2.271.969 / 2.271.969 |
| Ô khớp CSV về số quan sát, tổng biên, số kỳ vọng và đóng góp χ² | 121/121 |
| Ô VA × 0301, số quan sát | 9.765 |
| Ô VA × 0301, số kỳ vọng | 22.763,656027 |
| Ô VA × 0301, đóng góp χ² | 7.422,580024 |
| χ² toàn bảng / bậc tự do | 1.395.108,202648 / 100 |
| Cramér’s V | **0,247801** |
| Ô có số kỳ vọng dưới 5 | 0/121 |

Cramér’s V mô tả mức liên hệ trong snapshot với cách gom nhóm đã chọn. [Bảng chéo đã công bố](05_crosstab_agency_occupation.csv) · [Ví dụ tính từng bước](05_categorical_method_example.md)

## 2. Đối chiếu K01 với Power BI

Chọn **một tháng 04/2025** và **Agency `AF` (Department of the Air Force)**. K01 cộng `count` trong snapshot Employment. Tất cả dòng trong snapshot có `count = 1`. Trên ảnh Power BI, tháng `202504` và nhãn Department of the Air Force đều được chọn. Bảng chi tiết hiển thị mã `AF` và thẻ **K01 Headcount** hiển thị **170,447**.

| Nguồn bằng chứng | K01 | Chênh lệch so với Parquet |
| --- | ---: | ---: |
| Parquet gốc, lọc `snapshot_yyyymm = 202504` và `agency_code = AF` | 170.447 | 0 |
| Bản xuất PostgreSQL Mart, dòng `month_key = 202504` / `agency_code = AF` | 170.447 | 0 |
| Ảnh Power BI của TV4, PR #48 | 170.447 | 0 |

Dòng L2-15 tương ứng trong bảng đối soát cũng ghi chênh lệch 0. TV4 ghi ảnh từ `workforce_mvp_g3.pbix` với dump G3 SHA-256 `3b467c0049ac56ba973ebea4952486d4052631cb71baf99d421c456c9b66dbd7`. Lượt này đối chiếu ảnh đã lưu và bản xuất từ repo. [Bản xuất Mart](week3/05_kpi_agency.csv) · [Bảng đối soát nguồn–Mart](TV2_l2_14_source_mart.csv) · [Ảnh Power BI](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/592745f632d2db9bb4f8e299f0e3e49ee94e9fb3/evidence/TV4_week3/18_g3_report_AF_202504.png) · [Phiên bản và cấu hình TV4](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/592745f632d2db9bb4f8e299f0e3e49ee94e9fb3/docs/12_week3_result.md)

## Đánh giá lại và bàn giao

TV2 đọc lại từng batch bằng PyArrow và tính lại bằng số thập phân. Kết quả lặp lại khớp 121 ô, Cramér’s V 0,247801 và K01 170.447. Kiểm thử thêm xác nhận bộ kiểm phát hiện cả trường hợp lặp ô trong CSV và K01 lệch một bản ghi.

Chạy từ thư mục gốc repo bằng Python và DuckDB, với file Parquet khóa đã tải về.

```powershell
python -B evidence/TV2_week4/review_l2_18.py "<thu-muc-raw>/employment/employment_202504_v4.parquet"
```

Bàn giao TV1 tổng duyệt trên bản trình bày đã chọn. Lặp đúng bộ lọc tháng `202504`, Agency `AF`, xác nhận thẻ K01 bằng 170.447 và ghi phiên bản `.pbix` cùng ảnh lượt chạy đó.
