# L2-13 · Tác động của quy tắc chất lượng trên kết quả ETL

TV2 đối chiếu [48 phép đo trước–sau](week3/07_before_after.csv) với [số dòng theo tầng](week3/07_file_counts.csv) và [chất lượng theo file](week3/09_source_quality.csv) của lượt PostgreSQL ngày 27/11/2026. Bảng mới ghi thêm quy tắc và tác động chỉ số cho từng file. [Bảng 48 dòng](TV2_l2_13_etl_quality_impact.csv) · [Run manifest](week3/run_manifest.json)

| Trước | Quy tắc | Sau | Số dòng ảnh hưởng | Tác động |
| --- | --- | --- | ---: | --- |
| `count` dạng văn bản | Kiểm và chuyển sang `BIGINT`, giữ giá trị gốc | Mỗi dòng có trọng số 1 | 9.181.290 được chuyển, 0 sai | K01, K06, K07 cộng trọng số bằng số dòng trong kỳ tương ứng. |
| Lương có giá trị số hoặc trạng thái thiếu | Tách `NULL`, rỗng, `REDACTED` và giá trị sai kiểu | Lưu giá trị gốc và trạng thái, giá trị số chỉ dùng cho phân tích lương | 4.236.467 thiếu hoặc bị che. Gồm 14.836 `NULL`, 0 rỗng, 4.221.631 `REDACTED`. Có 0 sai kiểu. | Tổng bản ghi của họ vẫn giữ đủ. Với histogram lương Employment 04/2025, mẫu số chỉ gồm giá trị số trong snapshot. |
| Mã Agency gốc | Tra theo mã và tháng báo cáo, dùng khóa Unknown khi thiếu ánh xạ duy nhất | Giữ mã gốc, `agency_key` có giá trị cho từng dòng | 0 dòng Agency Unknown trong lượt ETL đã lưu | Số theo Agency cộng khớp tổng. K10 dùng độ phủ tham chiếu chính thức theo phạm vi riêng. |
| Tháng trong file và tháng nghiệp vụ | Lưu tháng báo cáo và tháng nghiệp vụ tách riêng | Bảo toàn cả hai tháng và giữ đủ sự kiện | 593 lệch kỳ, gồm 269 Accessions và 324 Separations | Tháng 04/2025, lọc theo kỳ báo cáo cho K06/K07 là 7.153/24.088. Lọc theo tháng hiệu lực cho 7.110/24.027. |

## Ví dụ để kiểm lại

- **Lương bị che.** Employment 03/2025 có 1.054.348 lương `REDACTED` và 118 `NULL`. Phân tích lương trên file đó có 1.234.726 giá trị số. K01 của snapshot cộng đủ 2.289.192 bản ghi.
- **Mã không tra được.** Lượt đủ 12 file ghi 0 Agency Unknown. Trong ca kiểm PostgreSQL, mã giả lập `999` trả `UNKNOWN` và vẫn giữ một dòng. Kiểm thử Fact đưa ánh xạ không duy nhất về khóa Unknown `0` và giữ dòng. [Ca SQL](../evidence/TV2_week2/review_checks.py) · [Kiểm Fact](../tests/g2_model_checks.py) · [Kết quả PostgreSQL](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/68)
- **Lệch kỳ.** 43 Accessions và 61 Separations trong file 04/2025 có tháng hiệu lực khác tháng báo cáo. K06/K07 trên Mart dùng tháng báo cáo. Sai khác theo bộ lọc được [đối chiếu tại báo cáo nguồn–Mart](TV2_l2_14_source_mart.md).

Tổng số dòng trước và sau khớp theo từng file. Các nhóm ảnh hưởng của từng quy tắc có thể cùng xuất hiện trên một dòng, nên đọc số ảnh hưởng theo quy tắc.

## Tái lập

Từ thư mục gốc repo, chạy `python evidence/TV2_week4/etl_quality_impact.py`. Script đối chiếu khóa file và quy tắc qua ba báo cáo của lượt ETL đã lưu rồi tái tạo CSV. TV1/TV5 có thể dùng bảng gốc và bảng tác động để review L2-13. [Issue #19](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/19)
