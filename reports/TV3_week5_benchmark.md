# Benchmark TV3 tuần 5 trên kho G5

**TV3 tự chạy; nghiệm thu TV5 và máy demo còn chờ.** Dữ liệu: 15 file, 11.436.134 dòng nguồn, năm kỳ 03–07/2025. Mã SQL giữ nguyên bản có checksum trong manifest; không dùng số tuần 4 thay lượt mới.

Mỗi biến thể có một warm-up và ba lượt đo `EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)`. Bảng ghi median execution time, đơn vị ms. Đo trên DB benchmark clone riêng, không tính refresh Power BI hoặc thời gian network/client. Cache không bị xóa trước từng lần đo, nên đây là đo sau làm nóng.

| Phép đo | Fact / trước (ms) | Mart / sau (ms) | Trước/sau |
|---|---:|---:|---:|
| K01 theo agency: Fact → Mart | 254.220 | 0.050 | 5084.40 |
| Index Separations | 6.309 | 1.085 | 5.81 |
| Index Employment | 218.453 | 215.270 | 1.01 |

Tỷ số lớn hơn 1 biểu thị nhanh hơn trong lượt đo này. Chênh lệch nhỏ có thể do nhiễu/cache/plan; không suy rộng sang máy khác. Fact và Mart được kiểm bằng EXCEPT hai chiều, hai phép thử index cũng đối chiếu kết quả trước/sau. Tất cả index thử nghiệm đã được gỡ; không bổ sung index vào schema bàn giao.

Máy: Apple M3 Pro, 11 logical CPU, 18 GiB RAM, macOS-27.0-arm64-arm-64bit; PostgreSQL 18.7 (Postgres.app). DB nguồn và DB benchmark, dung lượng còn trống tại thời điểm đo, operator, thời gian UTC, SQL/code checksum và tình trạng phiên kết nối được ghi trong [manifest](week5/benchmark/TV3_20261213/benchmark_manifest.json).

| PostgreSQL setting | Giá trị |
|---|---|
| server_version | 18.7 (Postgres.app) |
| shared_buffers | 128MB |
| work_mem | 4MB |
| max_parallel_workers_per_gather | 2 |

Nguồn đầy đủ: [CSV từng phép đo](week5/benchmark/TV3_20261213/benchmark_results.csv), [manifest và summary](week5/benchmark/TV3_20261213/benchmark_manifest.json), các plan JSON trong cùng thư mục. Warm-up không tham gia median.

Chạy lại theo [runbook tuần 5](../docs/TV3_week5_runbook.md). TV5 cần chạy trên máy thực tế của mình, giữ operator/máy/commit/plan/kết quả bằng nhau. Thời gian Refresh PostgreSQL → Power BI chưa đo trên Mac; cần ghi riêng khi nhóm chọn máy demo. Không điền con số ước lượng vào kết quả này.
