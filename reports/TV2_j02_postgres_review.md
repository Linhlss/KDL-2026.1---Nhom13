# TV2 kiểm chứng J02 và đối soát nguồn → ETL

Ngày 02/12/2026, TV2 chạy kiểm chứng trên Windows ở commit `06a620f47614fb998deef367eaf3d69084bab6a1`. Kết quả **PASS** trong phạm vi ca J02 trên PostgreSQL và đối soát 12 file Parquet với báo cáo ETL tuần 3.

## Ca J02 trên PostgreSQL

Chạy [bộ SQL 8 dòng](../evidence/TV2_week2/review_checks.py) trên PostgreSQL 18.7. Lookup giữ đủ **8/8 dòng** với 8 khóa dòng khác nhau và trả về **0 sai lệch** khi so hai chiều bằng `EXCEPT ALL`.

| Trạng thái lookup trong bộ ca | Số dòng | Ca kiểm |
| --- | ---: | --- |
| `MATCHED` | 1 | Mã `001` khớp duy nhất và giữ số 0 đầu. |
| `UNKNOWN` | 1 | Mã `999` thiếu trong danh mục. |
| `AMBIGUOUS` | 2 | Mã `002` có hai nhãn và mã `003` có hai bản ghi cùng nhãn. |
| `NULL` | 1 | Thiếu mã ở nguồn. |
| `EMPTY` | 2 | Chuỗi rỗng và chuỗi chỉ có dấu cách. |
| `REDACTED` | 1 | Nhận diện sau khi bỏ dấu cách và chuẩn hóa hoa thường. |

Trường lương trong bộ ca có 2 giá trị `PRESENT`, 2 `NULL`, 2 `EMPTY` và 2 `REDACTED`. Hai bộ kiểm dùng mã ETL thật cũng PASS trên cùng phiên bản PostgreSQL. [Kiểm loader J01/J02](../tests/g2_source_checks.py) xác nhận chạy lại bỏ qua nguồn giống hệt và lỗi COPY được rollback. [Kiểm Fact và lookup](../tests/g2_model_checks.py) xác nhận khóa tham chiếu trùng được đưa về Unknown key `0`, giữ số dòng Fact và giữ nguyên mã gốc.

### Cách chạy lại

Xuất SQL từ thư mục gốc của repo, rồi chạy SQL trên PostgreSQL qua trình khách SQL. Truy vấn trả về 0 dòng khi đạt.

```sh
python evidence/TV2_week2/review_checks.py --postgres-j02
python tests/g2_source_checks.py --config configs/.env
python tests/g2_model_checks.py --config configs/.env
```

Hai lệnh test cần cấu hình PostgreSQL có quyền tạo database thử nghiệm. Các test tạo và dọn database tạm khi chạy.

## Đối soát từng file nguồn với log ETL

TV2 tính lại SHA-256 cho cả 12 file, quét lại Parquet bằng DuckDB 2.0.0, rồi so theo họ dữ liệu, tháng báo cáo và `file_id`. Kiểm chứng dùng báo cáo của [lượt ETL ngày 27/11/2026](week3/run_manifest.json) tại commit `0d36e106eb7693a6eb46d179efee7c66c033f02f`. Phạm vi lần này gồm quét nguồn và đối chiếu kết quả đã công bố của lượt ETL đó.

| Tháng báo cáo | Dòng nguồn và sau J02 | Employment lệch kỳ | Accessions lệch kỳ | Separations lệch kỳ | Tổng lệch kỳ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 03/2025 | 2.316.115 | 0 | 53 | 63 | 116 |
| 04/2025 | 2.303.210 | 0 | 43 | 61 | 104 |
| 05/2025 | 2.290.284 | 0 | 53 | 54 | 107 |
| 06/2025 | 2.271.681 | 0 | 120 | 146 | 266 |
| **Tổng** | **9.181.290** | **0** | **269** | **324** | **593** |

- **Log nạp.** Cả 12 file có SHA-256 khớp baseline và log. Từng file có số dòng kỳ vọng, đọc, ghi và thực tế khớp nhau, với 0 dòng bị từ chối. Lượt chạy lại tháng 05/2025 ghi `SKIPPED` cho cả ba file và ghi thêm 0 dòng. [Log ETL](week3/07_load_log.csv) · [Số dòng theo tầng](week3/07_file_counts.csv) · [SHA-256 baseline](../evidence/TV1_week2/baseline_crosscheck.csv)
- **DQ01 và DQ02.** Cả 9.181.290 dòng có `count = 1`. Đối soát từng file cho kết quả 14.836 lương `NULL`, 0 rỗng, 4.221.631 `REDACTED` và 0 lỗi chuyển kiểu. [Chất lượng nguồn trong lượt ETL](week3/09_source_quality.csv)
- **DQ03 và DQ04.** Cả 48 dòng đo trước–sau giữ nguyên số dòng theo từng file. Số `Unknown` của DQ03 khớp báo cáo chất lượng cùng lượt, với 0 dòng trên 12 file. Kết quả này áp dụng cho lookup dẫn xuất, phạm vi danh mục theo kỳ vẫn `PARTIAL`. DQ04 khớp đủ 593 lượt lệch kỳ khi đo `snapshot_yyyymm` cho Employment và tháng hiệu lực cho Accessions/Separations. ETL giữ tháng báo cáo và tháng nghiệp vụ ở các trường riêng. [Báo cáo trước–sau](week3/07_before_after.csv) · [Phép đo nguồn của TV2](07_source_quality_to_etl_rules.csv)

## Bàn giao

TV2 ghi **PASS** cho phép kiểm ở trên. TV3 đối chiếu các chỉ tiêu với kết quả J02, TV5 xác minh độc lập và ghi kết luận trên các issue. [L2-11/12/13 #19](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/19) · [J02 #27](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/27)
