"""Summarize measured week-5 benchmark without substituting historical runs."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
d=json.loads((ROOT/'reports/week5/final_data.json').read_text())
folder=d['benchmark_directory'];manifest=json.loads((ROOT/folder/'benchmark_manifest.json').read_text())
assert manifest['status']=='PASS' and manifest['b1_equal'] and manifest['B2-SEP_equal'] and manifest['B2-EMP_equal']
assert not manifest['remaining_benchmark_indexes']
rows=[]
for title,a,b in [('K01 theo agency: Fact → Mart','B1/FACT','B1/MART'),('Index Separations','B2-SEP/BEFORE','B2-SEP/AFTER'),('Index Employment','B2-EMP/BEFORE','B2-EMP/AFTER')]:
    x=d['benchmark'][a]['median_ms'];y=d['benchmark'][b]['median_ms']
    rows.append(f'| {title} | {x:.3f} | {y:.3f} | {x/y:.2f} |')
text='''# Benchmark TV3 tuần 5 trên kho G5

**TV3 tự chạy; nghiệm thu TV5 và máy demo còn chờ.** Dữ liệu: 15 file, 11.436.134 dòng nguồn, năm kỳ 03–07/2025. Mã SQL giữ nguyên bản có checksum trong manifest; không dùng số tuần 4 thay lượt mới.

Mỗi biến thể có một warm-up và ba lượt đo `EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)`. Bảng ghi median execution time, đơn vị ms. Đo trên DB benchmark clone riêng, không tính refresh Power BI hoặc thời gian network/client. Cache không bị xóa trước từng lần đo, nên đây là đo sau làm nóng.

| Phép đo | Fact / trước (ms) | Mart / sau (ms) | Trước/sau |
|---|---:|---:|---:|
'''+ '\n'.join(rows)+f'''

Tỷ số lớn hơn 1 biểu thị nhanh hơn trong lượt đo này. Chênh lệch nhỏ có thể do nhiễu/cache/plan; không suy rộng sang máy khác. Fact và Mart được kiểm bằng EXCEPT hai chiều, hai phép thử index cũng đối chiếu kết quả trước/sau. Tất cả index thử nghiệm đã được gỡ; không bổ sung index vào schema bàn giao.

Máy: Apple M3 Pro, {d['machine']['logical_cpus']} logical CPU, {d['machine']['ram_bytes']/1024**3:.0f} GiB RAM, {d['machine']['os']}; PostgreSQL {d['postgres']}. DB nguồn và DB benchmark, dung lượng còn trống tại thời điểm đo, operator, thời gian UTC, SQL/code checksum và tình trạng phiên kết nối được ghi trong [manifest]({folder.removeprefix('reports/')}/benchmark_manifest.json).

| PostgreSQL setting | Giá trị |
|---|---|
'''+ '\n'.join(f'| {key} | {value} |' for key,value in manifest['pg_settings'].items())+f'''

Nguồn đầy đủ: [CSV từng phép đo]({folder.removeprefix('reports/')}/benchmark_results.csv), [manifest và summary]({folder.removeprefix('reports/')}/benchmark_manifest.json), các plan JSON trong cùng thư mục. Warm-up không tham gia median.

Chạy lại theo [runbook tuần 5](../docs/TV3_week5_runbook.md). TV5 cần chạy trên máy thực tế của mình, giữ operator/máy/commit/plan/kết quả bằng nhau. Thời gian Refresh PostgreSQL → Power BI chưa đo trên Mac; cần ghi riêng khi nhóm chọn máy demo. Không điền con số ước lượng vào kết quả này.
'''
(ROOT/'reports/TV3_week5_benchmark.md').write_text(text)
print('PASS benchmark report from measured release data')
