# L2-14 · Đối chiếu nguồn Parquet với Mart

**TV2 · REVIEW · Rà lại ngày 02/12/2026.** Đối chiếu 12 Parquet kỳ 03–06/2025 với bản xuất PostgreSQL đã lưu trên `main` tại `bf9c1fb`. Bản xuất có run manifest ghi phiên bản mã `0d36e10`. Phạm vi là K01, K06, K07 và chi tiết theo Agency. [Bản xuất và run manifest](week3/run_manifest.json)

## Kết quả

**36/36 phép đối chiếu khớp** ở ba phạm vi toàn hệ thống, Agency `AF` và Agency `UNKNOWN`. Kiểm thêm cả ba chỉ số trên **520 tổ hợp tháng–Agency** trong bản xuất chi tiết. Tổng chi tiết theo tháng khớp tổng Mart và số liệu J06. Có **0 nhóm bị bỏ khỏi bản xuất**. [Kết quả 36 phép kiểm](TV2_l2_14_source_mart.csv) · [Kết quả tìm nhóm thiếu](TV2_l2_14_mart_export_gaps.csv)

| Kỳ | K01 Employment | K06 Accessions | K07 Separations |
| --- | ---: | ---: | ---: |
| 03/2025 | 2.289.192 | 4.862 | 22.061 |
| 04/2025 | 2.271.969 | 7.153 | 24.088 |
| 05/2025 | 2.255.056 | 8.813 | 26.415 |
| 06/2025 | 2.241.780 | 9.954 | 19.947 |

Các phép kiểm giữ đủ **9.181.290 bản ghi nguồn** trên 12 file. Mỗi dòng có `count = 1`. Các file đều có cùng số dòng ở Source, Staging, ODS và Fact. Kiểm khóa ODS → Fact trong J06 cho cả 12 file đều trả về 0 sai biệt. [Số dòng từng file](week3/07_file_counts.csv) · [J06](week3/07_reconciliation.csv)

## Giải thích chênh lệch giữa các cách lọc

- **Kỳ thời gian.** K01 theo tháng snapshot. K06 và K07 theo tháng báo cáo mặc định. Có **269 Accessions** và **324 Separations** lệch tháng báo cáo. Giá trị nguồn ghi tháng hiệu lực trong 03–06/2023 cho cả 593 dòng. Nếu lọc theo tháng hiệu lực 04/2025, K06 là **7.110** và K07 là **24.027**, thấp hơn lọc theo kỳ file lần lượt 43 và 61 lượt. [KPI Dictionary](../docs/02_kpi_dictionary.csv) · [Chất lượng theo file](week3/09_source_quality.csv)
- **Bộ lọc Agency.** Để so liên kỳ, lọc theo `agency_code` vì `agency_key` gắn với tháng. K01 của `AF` từ **171.750** tháng 03 xuống **170.447** tháng 04, nên K02 là **−1.303**. [Chi tiết Agency](week3/05_kpi_agency.csv)
- **Unknown.** Sau khi áp dụng các nhãn đã duyệt, Agency Unknown bằng **0** ở mọi file trong bản xuất mới. DuckDB và PyArrow cùng tái tạo kết quả với một khóa tra duy nhất theo tháng và mã. Nhãn sử dụng sau review vẫn mang trạng thái `REVIEWED_TV2`, còn các miền mã lịch sử thiếu chứng cứ giữ `PARTIAL`. [Giải trình G3](../docs/TV1_giai_trinh_tich_hop_G3.md) · [Manifest codebook](../data/reference/verified_codebook_manifest.csv)
- **Phạm vi chi tiết Agency.** Bản xuất ngày 25/11 thiếu 42 lượt ở 14 tổ hợp kỳ/KPI/Agency có sự kiện nhưng vắng ở Workforce. Truy vấn trên `main` dùng `FULL JOIN` giữa hai Mart theo tháng và `agency_key`. Lần kiểm này cộng lại mọi nhóm chi tiết và khớp với cả nguồn lẫn tổng Mart. [Bằng chứng cũ](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/a782dedb7efbee3a02da5b678d5c0bf18c73b424/reports/TV2_l2_14_mart_export_gaps.csv) · [SQL xuất chi tiết](../sql/07_g3_kpi.sql#L19)

## Rà lại và tái lập

1. Kiểm SHA-256, schema và số dòng của 12 Parquet với baseline. Kiểm inventory và các tệp mã theo SHA-256 trong run manifest.
2. Đếm lại theo Agency và kỳ nghiệp vụ bằng DuckDB. Dùng PyArrow đọc từng batch để kiểm độc lập đúng các tổng và phân bố kỳ.
3. So từng nhóm xuất SQL với kết quả nguồn, cộng chi tiết theo tháng và đối chiếu với J06. Phạm vi kiểm là PostgreSQL export. TV4 và TV5 phụ trách kiểm Power BI/DAX độc lập.

Chạy tại gốc repo có commit `bf9c1fb`, với Python, DuckDB, PyArrow và thư mục 12 Parquet đã khóa.

```powershell
$tv2Raw = 'E:\TV2_Data_Profiling\data\raw'
python -X utf8 -B evidence/TV2_week4/reconcile_source_mart.py $tv2Raw
```
