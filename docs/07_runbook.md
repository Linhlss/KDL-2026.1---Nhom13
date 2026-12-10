# Runbook G3 và tiếp nhận tuần 4

**TV3 cập nhật 06/12/2026.** Dùng mã từ một commit/PR đã xác định, 12 Parquet tháng 03–06/2025 và cấu hình của máy chạy. [Catalog/SCD](08_dimension_policy.md) chốt grain và các chiều đang hoãn. [Gói bàn giao](../handoff/TV3_FINAL/README.md) chỉ tới artifact, checksum và bằng chứng theo từng người chạy.

## 1. Chốt phiên bản và môi trường

- Ghi commit, operator, mục đích chạy, máy/OS, Python, PostgreSQL và phiên bản report/model.
- Python 3.11 trở lên; lượt TV3 dùng 3.12.16. Cài `requirements.txt` và kiểm `pip check`.
- PostgreSQL phải hỗ trợ các hàm trong ETL (mã hiện dùng tính năng từ 16). Lượt TV3 đã chạy trên 18.7; dump/schema gốc tạo trên 17.12. Nhóm chốt phiên bản máy demo ở #57 và kiểm thực tế trên máy đó.
- Có `psql`, `pg_dump`, `pg_restore` trong PATH; role kết nối DB `postgres` và có CREATEDB. `pg_restore --list handoff/TV3_G3/workforce_g3.dump` phải đọc được artifact trước khi restore.
- Dùng tên DB ASCII mới cho từng lượt. Runner không reset DB đã tồn tại. Một DB G3 trong lượt TV3 chiếm khoảng 19 GB; benchmark dùng thêm bản sao riêng.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
cp configs/.env.example configs/.env.g3.local
```

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'Install failed' }
.\.venv\Scripts\python.exe -m pip check
if ($LASTEXITCODE -ne 0) { throw 'Dependency check failed' }
Copy-Item .\configs\.env.example .\configs\.env.g3.local
```

Điền `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD` và `RAW_DATA_DIR` trong config cục bộ; không commit config/mật khẩu. Python đọc `--config`. Các CLI PostgreSQL gọi riêng không tự đọc dotenv, cần libpq/pgpass hoặc `-h -p -U` phù hợp. Các script runner đã truyền config vào môi trường subprocess mà không ghi mật khẩu vào log.

## 2. Chạy đầy đủ từ Parquet trên DB sạch

`run_acceptance.py` thực hiện: kiểm nguồn/hash → 5 regression cô lập → G3 12 file → J06/quality/rerun → SQL08 → tạo/restore dump mới → restore schema và so định nghĩa. Output phải là thư mục mới. Dùng tên operator thực tế.

```sh
.venv/bin/python -u evidence/TV3_week4/run_acceptance.py \
  --config configs/.env.g3.local --operator 'TV3 / tên người chạy' \
  --purpose local_validation --database tv3_g3_run01 \
  --raw-dir data/raw --output .qa/TV3/run01
```

```powershell
$Python = '.\.venv\Scripts\python.exe'
& $Python -u evidence/TV3_week4/run_acceptance.py --config configs/.env.g3.local --operator 'TV5 / ten-nguoi-chay' --purpose recipient_replay --database tv5_g3_run01 --raw-dir data/raw --output .qa/TV5/run01 --machine-note 'May nhan, OS va vi tri PostgreSQL thuc te'
if ($LASTEXITCODE -ne 0) { throw 'Replay failed; inspect logs' }
```

Runner kiểm file có sẵn hoặc nhận đúng mirror trong inventory. Nguồn thay hash/version bị từ chối; không sửa manifest để bỏ qua lỗi. Config `--raw-dir` nhận thư mục phẳng hoặc theo family.

| Phép kiểm | Kỳ vọng baseline hiện hành |
| --- | --- |
| Source = Staging = ODS = Fact | 12 file; 9.181.290 dòng |
| Employment / Accessions / Separations | 9.057.997 / 30.782 / 92.511 |
| J06 | 84 PASS + 12 DAX PENDING |
| Quality | 152/152 PASS |
| Rerun May | 17/17 phạm vi snapshot không đổi |
| Agency Unknown | 0 dòng |
| Dimension Month / Agency / Category | 9 / 521 / 53 |
| Mart workforce / flows / category / coverage | 510 / 361 / 1.697 / 104 |

Snapshot đối chiếu định danh Source/Staging/ODS và toàn bộ cột của Dim/Fact/Mart theo thứ tự PK. Audit/timestamp vận hành có thêm lượt mới. Lượt TV3 không thay cho người nhận tự chạy hay nghiệm thu TV5.

## 3. Đọc kết quả và xử lý lỗi

Trong output có `acceptance_manifest.json`, log từng bước và `reports/`. Manifest ghi argv, exit code, thời gian, môi trường và hash script/inventory. Chỉ đọc kết quả là PASS khi lệnh kết thúc exit 0 và manifest PASS. Một file trạng thái RUNNING không tự chứng minh tiến trình còn sống; theo đúng PID/session của lệnh đã khởi chạy.

- Regression cố ý tạo lỗi thiếu file/COPY/count: log có thông báo FAIL của ca âm nhưng toàn bộ bộ kiểm phải exit 0.
- Runner dừng ở bước lỗi, giữ DB/log để chẩn đoán. Không ghi đè output; lần kiểm sạch tiếp theo dùng DB và output mới.
- Pipeline riêng có thể chạy lại trên DB đang có theo phụ lục B; file hợp lệ giữ hash sẽ SKIPPED. Giữ log lỗi lịch sử và không gọi nhánh skip là đã kiểm thành công một bản republish thật.
- Thay key/grain/tên cột hoặc phạm vi KPI phải có nhóm thống nhất theo #54. Cập nhật hướng dẫn sau khi người nhận chỉ ra bước cần hỏi thêm.

Các lệnh riêng để kiểm lại bước schema và artifact đang phát hành:

```sh
.venv/bin/python evidence/TV3_week4/verify_schema.py --config configs/.env.g3.local --database tv3_g3_run01 --output .qa/TV3/schema.json
.venv/bin/python evidence/TV3_week4/verify_shipped_handoff.py --config configs/.env.g3.local --database tv3_g3_run01 --output .qa/TV3/shipped.json
```

Schema checker so relation, cột/kiểu/default/identity, ràng buộc, index và VIEW sau restore. PostgreSQL 18 còn liệt kê NOT NULL trong `pg_constraint`, nên tổng loại ràng buộc khác báo cáo PostgreSQL 17; so cùng định nghĩa/phiên bản, không chỉ so một tổng đếm.

## 4. Bàn giao Power BI và vai trò thời gian

[README G3](../handoff/TV3_G3/README.md) có SHA và lệnh restore artifact hiện hành. Artifact gồm **3 Dimension + 4 Mart**, không chứa Staging/ODS/Fact. Khóa surrogate có thể khác giữa hai DB dựng độc lập; khi kiểm artifact với DB khác, so cả nội dung và quan hệ theo khóa tự nhiên. Rerun trong cùng DB phải giữ nguyên khóa.

- K01 dùng snapshot month, không cộng bốn snapshot thành số người duy nhất.
- K06/K07 dùng report month; effective month vẫn giữ trong Fact để giải thích sự kiện khác kỳ.
- K02/K03 đối chiếu cùng agency_code qua các tháng; thiếu kỳ trước trả NULL/BLANK.
- K04 bỏ lọc agency ở mẫu số và giữ các bộ lọc còn được mô hình hỗ trợ.
- K10 chính thức chỉ có khi VERIFIED/COMPLETE và eligible > 0. `official_coverage_pct` trong Mart là thang 0–100; khối SQL K10 xuất tỷ lệ 0–1. Các cột `dw_*` là trạng thái tra mã thực tế, không thay độ phủ chính thức.
- Nghề/địa điểm/Pay Plan–Grade đang hoãn. K05 chưa triển khai, K09 đang ẩn theo phạm vi hiện hành.

## 5. SQL–DAX: xuất SQL, nhận actual và giữ bằng chứng

```sh
.venv/bin/python evidence/TV3_week4/build_sql_dax_reference.py \
  --config configs/.env.g3.local --database tv3_g3_run01 \
  --operator 'TV3 / tên người chạy' --output-dir .qa/TV3/sql_run01
```

Output gồm 9 khối SQL đầy đủ, bảng `sql_dax_reference.csv`, template actual và manifest. Bộ ca mẫu hiện có 283 dòng: đủ bốn tháng, tổng/các agency VA/TR/IN/AF, category và bộ lọc kết hợp, 104 dòng coverage; 3 dòng UNKNOWN là SQL_ONLY. Đây là bộ SQL kiểm được, chưa tự xác nhận bao phủ mọi tương tác của report cuối. TV4/TV5 chốt danh sách ca đang hiển thị ở #54/#39/#70.

TV4 hoặc TV5 sao chép `sql_dax_actuals_template.csv` sang file riêng rồi điền:

| Cột | Cách điền |
| --- | --- |
| case_id | Giữ ID của bộ lọc đã chốt |
| dax_value | Số thực tế; không nhập dấu phân cách hàng nghìn |
| dax_is_blank | `true` cho BLANK, `false` cho số; ô trống chưa phải bằng chứng BLANK |
| value_unit | `count`, `ratio` (0–1), hoặc `percent` (0–100) |
| display_decimals | Số chữ số thập phân của số đang đọc |
| operator | Người đã trực tiếp chạy/đọc DAX |
| report_version | SHA đầy đủ của commit PBIP/model đã dùng để đo |
| data_version | Giống phiên bản dữ liệu đã chốt trong bảng SQL |
| evidence | Đường dẫn ảnh/log đủ thấy số và filter, hoặc URL truy cập được |

```sh
.venv/bin/python evidence/TV3_week4/build_sql_dax_reference.py \
  --config configs/.env.g3.local --database tv3_g3_run01 \
  --output-dir .qa/TV3/sql_run01 --actuals .qa/TV4/actuals.csv \
  --report-version "<SHA commit PBIP cần nghiệm thu>"
```

Nhập một phần giữ actual đã có ở các ca khác. Lệnh không ghi đè template đã tạo. Nếu SQL đổi ở ca đã có DAX, xuất thư mục mới và tái kiểm; actual khác data_version là STALE_VERSION. Thiếu actual/metadata giữ PENDING, count so chính xác, tỷ lệ so theo đơn vị và độ làm tròn đã ghi. Các ca ngoài report ghi quyết định phạm vi riêng; không tự biến thành PASS. Bằng chứng TV5 độc lập và phản hồi TV4 vẫn cần người tương ứng ghi nhận.

`data_version` của dòng là phiên bản SQL; `dax_data_version` giữ riêng phiên bản actual đã nhận. Xuất lại bảng không được đổi actual cũ thành phiên bản mới, kể cả khi hai kết quả số giống nhau. Regression tuần 4 kiểm hai lượt xuất liên tiếp cho trường hợp này.

Manifest lưu `expected_report_version` để lần nhập hoặc xuất lại dùng cùng commit. Khi đổi bản PBIP, truyền `--report-version` mới. Actual của report cũ giữ nguyên bằng chứng và chuyển sang `STALE_REPORT_VERSION`, kể cả khi dump và giá trị không đổi. Bản cũ đã có actual nhưng chưa chốt SHA cần chọn phiên bản nghiệm thu trước khi chứng nhận lại.

Ảnh MVP cũ của TV4 được đối chiếu riêng trong `reports/week4/historical_tv4_mvp/`; không nhập các giá trị đó vào actual của D1–D3 mới. Muốn tái lập phép chép ảnh từ một clone chỉ có nhánh TV3, nhận đối tượng Git nguồn trước: `git fetch origin a9f1b78791196ef1f5ad56cc05ce8c43fbced3ec`. Script giữ URL/hash ảnh gốc và không suy ra filter K10 không nhìn thấy.

## 6. Benchmark trên DB riêng, giữ lịch sử từng lượt

Nguồn cho benchmark là DB G3 đầy đủ có Fact, không chỉ aggregate. Đóng các kết nối vào DB nguồn trước khi clone; script không ngắt kết nối của người khác. Cả source identity và SQL08 phải khớp trước khi copy.

```sh
.venv/bin/python evidence/TV3_week4/prepare_benchmark.py --config configs/.env.g3.local --source tv3_g3_run01 --target tv3_bench_run01 --output .qa/TV3/bench_prepare.json
.venv/bin/python evidence/TV3_week4/run_benchmark.py --config configs/.env.g3.local --database tv3_bench_run01 --operator 'TV3 / tên người chạy' --output .qa/TV3/bench_run01
```

Trên Windows thay Python như mục 2 và kiểm `$LASTEXITCODE` sau từng lệnh. TV5 tự chạy bằng operator/tên của mình trên máy mình; lệnh chỉ nhận DB sandbox được script prepare đánh dấu. Không giả tên TV5 cho lượt TV3.

Mỗi biến thể có một lần warm-up rồi ít nhất 3 lần đo. Lưu JSON plan từng lần, EXPLAIN text, kết quả truy vấn, cấu hình CPU/RAM/OS/PostgreSQL, cache protocol, commit và operator. B1 kiểm EXCEPT hai chiều; B2 kiểm trước/sau bằng nhau. Index thử nghiệm được xóa ở finally; nếu ngắt cưỡng bức, kiểm DB trước khi chạy lại. Output cũ bị từ chối để giữ lịch sử.

Lượt TV1 cũ nằm ở `reports/week4/benchmark_results.csv`. Lượt TV3 mới và lượt TV5 sau này để thư mục riêng trong `reports/week4/benchmark_runs/`; báo cáo so sánh đọc đúng operator/máy. CSV/JSON cũ không thay cho một lượt TV5 thực chạy.

## 7. Backup và checksum

| Bản | Nội dung | Đường dẫn/phạm vi |
| --- | --- | --- |
| Aggregate | 7 bảng cho Power BI | `handoff/TV3_G3/` + SHA-256 |
| Schema-only | 7 schema, 22 bảng, 1 view | `handoff/TV3_schema/` + SHA-256 |
| DB đầy đủ | Raw/Staging/ODS/Fact/Mart và audit | Lưu cục bộ/kênh riêng, không commit; ghi vị trí thật trong biên bản giao nhận |

Ví dụ tạo backup đầy đủ từ DB đã kiểm:

```sh
pg_dump -h 127.0.0.1 -p 5432 -U <role> -d <DB-full> -Fc --no-owner --no-acl -f <noi-luu-rieng>/workforce_full.dump
shasum -a 256 <noi-luu-rieng>/workforce_full.dump
pg_restore --list <noi-luu-rieng>/workforce_full.dump
```

Windows dùng `Get-FileHash -Algorithm SHA256`. Restore vào **DB mới** bằng `pg_restore --no-owner --no-acl --exit-on-error`, kiểm số liệu theo mục 2/4. Gói final ghi rõ bản nào đã restore thực tế và bản nào mới được tạo/kiểm checksum; không đánh đồng hai phạm vi.

## 8. Rà hình và sơ đồ

Ba nguồn `.drawio` ở `diagrams/06_architecture_components`, `06_etl_data_flow`, `09_dw_physical_overall` có bản SVG chữ native và PNG 200 dpi. Manifest render ghi hash, kích thước và kiểm text overflow. Mở `.drawio`/SVG để phóng to và chỉnh sửa; không thu nhỏ sơ đồ vật lý nhiều bảng đến mức mất khả năng đọc nhãn.

Bộ xuất nội bộ đọc đúng geometry/text của các nguồn hiện có. Khi thêm loại shape khác, cập nhật renderer hoặc xuất lại bằng diagrams.net và kiểm ảnh. Rà hình trực quan sau mỗi lần xuất; kiểm tự động không thay cho việc đọc hình.

## 9. Người nhận, demo và chốt phiên bản

Kiểm lại thành phẩm đã dựng dùng `evidence/TV3_week4/run_release_checks.py`; lệnh đầy đủ ở [gói TV3_FINAL](../handoff/TV3_FINAL/README.md). Runner ghi riêng regression, hash bằng chứng/mã ETL, số Fact hiện tại, sơ đồ so DDL, schema/dump restore, SQL, đối chiếu ảnh lịch sử và benchmark. Lượt này dùng DB đã có; không thay cho lượt `run_acceptance.py` từ DB sạch.

- #56: TV4/TV5 trực tiếp dựng từ Parquet theo runbook, lưu manifest/log và bước hướng dẫn phải sửa.
- #57: TV1/TV4/TV5 chốt máy, PostgreSQL và bản demo; TV3 chạy/giải thích pipeline, TV4 đo refresh và DAX, TV5 nghiệm thu hiệu năng độc lập. Có thể dùng chung lượt #56 nếu đúng người chạy và đủ phạm vi.
- #58: dùng danh mục/checksum và bộ slide kỹ thuật trong `handoff/TV3_FINAL/`; TV1 ghép vào bài chính, TV5 xác nhận tái lập.

Chỉ tạo tag freeze sau khi TV1 xác nhận. Kết quả chưa chạy hoặc chưa có actual giữ PENDING; phần hoãn ghi theo quyết định nhóm. Bản giao kỹ thuật TV3 không tự chốt các gate độc lập này.

## Phụ lục B — Runbook G3 chi tiết

Xem [`TV3_week3_runbook.md`](TV3_week3_runbook.md): cách đọc từng file kết quả, phục hồi lỗi, version và lệnh PowerShell đầy đủ. Phần TV4/TV5 trong đó nay dùng dump và bảng của mục 6 ở trên.

## Phụ lục A — Runbook G2 tháng 04/2025 (lịch sử, giữ để replay bằng chứng G2)

Tuần 3 có [runbook G3 riêng](TV3_week3_runbook.md) để nạp đủ 12 file, đối soát bốn kỳ và kiểm May rerun. Các lệnh/trạng thái MVP tháng 04 dưới đây được giữ để replay bằng chứng G2.

Pipeline dùng PostgreSQL 18, Python 3.12 và ba file Parquet baseline của TV2. Chạy các lệnh dưới từ thư mục gốc repo trên nhánh `tv3/g2-pipeline`. [Thiết kế G2](TV3_g2_model_decisions.md) ghi grain, khóa, kỳ thời gian và phần đang chờ TV4. [Báo cáo tuần 2](../reports/TV3_week2_summary.md) liên kết kết quả thực chạy và các mục review.

**TV5 trên Windows:** dùng [hướng dẫn PowerShell đầy đủ](../handoff/TV3_G2/TV5_REPLAY.md) để tạo Python 3.12/venv, nhận và kiểm hash ba Parquet, tạo database QA riêng, chạy regression và lưu expected/actual độc lập.

### Môi trường và nguồn

Mở Postgres.app, kiểm server đang chạy, rồi dùng môi trường Python đã chuẩn bị ở tuần 1. Điền `configs/.env` theo `configs/.env.example`, gồm host, port, database và user của máy chạy. Mật khẩu được lưu cục bộ khi server yêu cầu. [Hướng dẫn môi trường](06_environment_setup.md) có lệnh tạo venv và kiểm kết nối.

Các script Python đọc `configs/.env`. Công cụ `psql`, `createdb`, `pg_dump` và `pg_restore` dùng cấu hình libpq của Terminal; điều chỉnh host/port và thêm `-U <user>` theo máy thực tế. Mật khẩu được hỏi qua Terminal khi server yêu cầu.

Pipeline và trình đối soát trực tiếp chọn database theo `--database` → `PGDATABASE` trong file `--config` → `workforce_dw`; raw directory theo `--raw-dir` → `RAW_DATA_DIR` trong cấu hình → `data/raw` của repo. Đường dẫn tương đối trong CLI hoặc `RAW_DATA_DIR` tính từ thư mục đang chạy, vì vậy mở Terminal tại gốc repo. Có thể dùng đường dẫn tuyệt đối để tránh nhầm.

`--report-dir` của pipeline chọn nơi ghi cả ba CSV `07_load_log.csv`, `07_before_after.csv`, `07_reconciliation.csv`. Mặc định vẫn là `reports/` để tương thích. Reviewer luôn truyền thư mục QA riêng, ví dụ `.qa/TV5_G2/run01/reports` (được Git bỏ qua), để giữ báo cáo bàn giao. Các lượt chạy trong cùng thư mục ghi lại CSV, nên dùng thư mục mới khi cần giữ bằng chứng từng lượt.

```sh
psql --version
.venv/bin/python --version
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python etl/g2_pipeline.py --help
```

Đặt ba file sau trong `data/raw/`, hoặc truyền đường dẫn bằng `--raw-dir`. Loader cũng nhận cấu trúc `<raw-dir>/<family>/<filename>` của bộ dữ liệu TV2. So đúng filename và SHA-256 từ inventory trước khi chạy.

| File | Số dòng | Số cột |
| --- | ---: | ---: |
| `employment_202504_v4.parquet` | 2.271.969 | 64 |
| `accessions_202504_v5.parquet` | 7.153 | 68 |
| `separations_202504_v5.parquet` | 24.088 | 69 |

Ba checksum đầy đủ nằm trong [manifest](../data/manifest/sha256.txt) và [inventory TV2](03_source_inventory.csv). Schema hash được tính theo thứ tự các cặp `field_name:Arrow_type`, nối bằng `|`, SHA-256 lấy 16 ký tự đầu, khớp phương pháp TV2. Giữ các file raw ngoài Git.

Inventory/manifest tiếp nhận có 12 file. Lượt MVP TV3 chỉ tính lại hash, kiểm metadata và nạp ba file 202504 trên máy cục bộ. Kết quả kiểm 9 file các kỳ khác vẫn dựa trên đầu vào TV2 cho đến khi TV3 mở rộng pipeline và đo lại.

### Tạo bảng và chạy

Database `workforce_dw` đã được dùng cho tuần 1. Nếu replay trên máy mới, kiểm tên database trước rồi chỉ tạo khi chưa tồn tại. Dùng database riêng `workforce_dw_g2_check` cho kiểm DDL sạch. CLI đọc cấu hình cục bộ và nhận `--database` để chọn đích.

```sh
createdb -h 127.0.0.1 workforce_dw_g2_check
.venv/bin/python etl/g2_pipeline.py \
  --config configs/.env --database workforce_dw_g2_check \
  --month 202504 --raw-dir data/raw --job all \
  --report-dir .qa/TV5_G2/run01/reports
```

Luồng thực thi gồm J00 kiểm manifest/file/schema, J01 COPY theo batch vào Staging, J02 chuẩn hóa vào ODS, J03–J05 build Dimension/Fact/Mart và J06 đối soát. Mỗi dòng nguồn giữ cặp `file_id`–ordinal. Log ghi run_id, phiên bản mã, checksum, expected/actual, thời gian và lỗi.

Để kiểm riêng từng nhóm, dùng các job sau.

```sh
.venv/bin/python etl/g2_pipeline.py --database workforce_dw_g2_check --job init --report-dir .qa/TV5_G2/run01/reports
.venv/bin/python etl/g2_pipeline.py --database workforce_dw_g2_check --month 202504 --raw-dir data/raw --job source --report-dir .qa/TV5_G2/run01/reports
.venv/bin/python etl/g2_pipeline.py --database workforce_dw_g2_check --month 202504 --job model --report-dir .qa/TV5_G2/run01/reports
.venv/bin/python etl/g2_pipeline.py --database workforce_dw_g2_check --month 202504 --job check --report-dir .qa/TV5_G2/run01/reports
```

Lượt chạy cùng baseline đã nạp được kiểm rồi SKIPPED. Nếu checksum, bytes, schema hoặc row count lệch inventory, CLI ghi FAIL và kết thúc thất bại. Nếu file đổi version/hash so với metadata đã đăng ký, TV2/TV3 phải xác minh phiên bản dùng tính KPI. Khi xử lý lỗi, kiểm `audit.load_run`, CSV log và dữ liệu theo file_id trước khi chạy lại. Thay đổi nguồn hoặc rule chuẩn hóa cần cập nhật bằng chứng và chạy lại các phép đối soát liên quan.

### Kiểm SQL và dữ liệu bàn giao

```sh
psql -X -v ON_ERROR_STOP=1 -h 127.0.0.1 -d workforce_dw_g2_check \
  -v month=202504 -f sql/05_g2_kpi.sql
```

K01 toàn tháng 04 kỳ vọng 2.271.969. K06 theo report month kỳ vọng 7.153 và K07 kỳ vọng 24.088. Khi lọc agency trên Power BI, SQL tham chiếu dùng cùng `month_key` và `agency_key` hoặc `agency_code` của Mart. Key 0 là nhóm Unknown, tập hợp các mã chưa có một nhãn READY trong lookup theo kỳ. Mã gốc vẫn nằm trong ODS/Fact để TV2/TV5 kiểm lại.

Lượt chạy G2 tháng 04 (bản cũ) có 206.687 dòng Employment, 1.591 dòng Accessions và 1.936 dòng Separations trong agency Unknown.

> **Đã sửa ngày 27/11/2026.** Các dòng Unknown này đều thuộc 7 mã cơ quan ở trạng thái `REVIEW` vì nhãn khác EHRI. TV2 đã duyệt các mã đó là chỉ khác cách viết. Từ bản tích hợp G3, pipeline dùng kết quả duyệt này ([data/reference/README.md](../data/reference/README.md)), nên Agency Unknown của bốn kỳ bằng 0. Hãy dùng số của [báo cáo tuần 3](../reports/TV3_week3_summary.md); các con số ở trên chỉ còn giá trị lịch sử của G2.

TV4 cần trình bày rõ nhóm Unknown, nếu có, khi thử slicer; TV2/TV5 dùng mã gốc và trạng thái lookup để xác minh nhãn. [Báo cáo tuần 2](../reports/TV3_week2_summary.md) ghi phạm vi kết quả SQL và phần còn chờ xác nhận.

J06 yêu cầu đúng một file active/LOADED cho mỗi family trong tháng rồi kiểm source → Staging → ODS → Fact theo từng file và tổng measure Mart cùng kỳ. Thiếu hoặc trùng nguồn trả mã lỗi, CSV ghi FAIL tại `active_loaded_sources` và `audit.load_run` giữ J06 FAIL. Khi đủ nguồn và đúng số có 21 dòng PASS (3 coverage + 18 SQL), 3 dòng DAX PENDING chờ TV4/TV5. Truy vấn [lineage TV2](../sql/tests/06_fact_lineage.sql) là mẫu SQL cần bind cặp bảng cụ thể; CLI thực hiện các phép kiểm đã gắn tên bảng. Các trường hợp tháng hiệu lực khác tháng báo cáo được giữ. Baseline 202504 có 43 Accessions và 61 Separations lệch kỳ theo đối chiếu TV2.

Để đọc trực tiếp Parquet và đối chiếu chất lượng với ODS, chạy script sau. [Kết quả đã lưu](../evidence/TV3_week2/07_source_direct_crosscheck.txt) kiểm count, NULL/rỗng/REDACTED của pay, mã nghề có số 0 đầu và khác kỳ trên toàn ba file tháng 04.

```sh
.venv/bin/python evidence/TV3_week2/reconcile_sources.py \
  --config configs/.env --database workforce_dw_g2_check --month 202504 --raw-dir data/raw
```

### TV4 nhận DB và thử Power BI

TV4 nhận bản dump đã bổ sung trong nhánh tại [handoff/TV3_G2/workforce_g2.dump](../handoff/TV3_G2/workforce_g2.dump), dùng PostgreSQL 18 trên Windows và restore vào database mới/rỗng. [Hướng dẫn PowerShell và checksum](../handoff/TV3_G2/README.md) có lệnh kiểm file, restore và SELECT KPI. `localhost` trong kết nối Power BI chỉ đến PostgreSQL trên máy Windows của TV4.

```sh
# Máy Mac TV3: ví dụ xuất bản bàn giao từ database TV3 đã kiểm.
.venv/bin/python etl/g2_transfer.py --config configs/.env \
  --source workforce_dw --target workforce_g2_transfer
mkdir -p db_dumps
pg_dump -h 127.0.0.1 -d workforce_g2_transfer \
  -Fc --no-owner --no-acl -f db_dumps/workforce_g2.dump

# Kiểm restore trên Mac với database kiểm thử mới.
createdb -h 127.0.0.1 workforce_g2_restore_check
pg_restore -h 127.0.0.1 -d workforce_g2_restore_check \
  --no-owner --no-acl --exit-on-error db_dumps/workforce_g2.dump
```

Script chuyển dữ liệu chỉ nhận target rỗng, tự tạo database target nếu chưa có và đọc source trong một snapshot nhất quán. Nó chép ba Dimension và hai Mart rồi đối chiếu số dòng từng bảng. Bản xuất cục bộ trong `db_dumps/` được Git bỏ qua. Bản bàn giao đã kiểm được theo dõi riêng tại `handoff/TV3_G2/workforce_g2.dump`, với ngoại lệ Git áp dụng đúng đường dẫn này. Lần kiểm lại dùng tên database đích mới để giữ các bản đã kiểm.

Lượt bàn giao hiện tại đã copy và restore thử trên Mac vào `workforce_g2_restore_check`, với ba KPI sau restore khớp 2.271.969, 7.153 và 24.088. [Bằng chứng restore](../evidence/TV3_week2/06_transfer_restore.txt) ghi số dòng và SHA-256 dump để TV4 đối chiếu bản nhận.

```powershell
# Chạy từ thư mục gốc repo trên máy TV4, thay TV4_ROLE bằng user thực tế.
createdb -h 127.0.0.1 -U TV4_ROLE workforce_g2
pg_restore -h 127.0.0.1 -U TV4_ROLE -d workforce_g2 --no-owner --no-acl --exit-on-error .\handoff\TV3_G2\workforce_g2.dump
psql -X -h 127.0.0.1 -U TV4_ROLE -d workforce_g2 -c "SELECT month_key, SUM(headcount) FROM mart.workforce_monthly GROUP BY month_key;"
```

Trong Power BI Desktop, chọn PostgreSQL database, điền host `localhost:5432` và database `workforce_g2` cùng thông tin xác thực của TV4. Nạp `mart.workforce_monthly` và `mart.personnel_flows_monthly`. TV4 duyệt model/filter theo bus matrix, tạo measure thử và chụp model cùng filter đang dùng.

Nạp thêm `dw.dim_month` và `dw.dim_agency`, đổi tên bảng Power Query tương ứng thành `dim_month`, `dim_agency`, `workforce_monthly`, `personnel_flows_monthly`. Xem [sơ đồ quan hệ đề xuất và cách giữ Unknown](../handoff/TV3_G2/README.md): hai Dimension lọc một chiều tới cả hai Mart, slicer lấy từ Dimension. Tắt tự tạo quan hệ qua Month → Agency hoặc giữa hai Mart. Mart hiện hỗ trợ tháng/cơ quan; phân tích category cần TV4 thống nhất grain bổ sung.

```dax
K01 Headcount = SUM(workforce_monthly[headcount])
K06 Accessions = SUM(personnel_flows_monthly[accessions])
K07 Separations = SUM(personnel_flows_monthly[separations])
```

Lọc `month_key = 202504` khi đối soát. TV5 so SQL–DAX với cùng agency, kỳ và source version, ghi actual/PASS/FAIL vào báo cáo reconciliation và gắn ảnh bằng chứng. TV4 cần phản hồi cả kết quả restore, SELECT và kết nối PBIX. Phần kiểm Power BI trên Windows và ký xác nhận độc lập đang chờ TV4/TV5.

### Gói reviewer cần nhận

- Mã SQL/ETL, requirements, cấu hình mẫu và commit dùng chạy.
- Inventory/manifest cùng commit đầu vào TV2 và ba file raw qua kênh riêng.
- Log nạp, before–after, reconciliation và bằng chứng SQL trong `evidence/TV3_week2/`.
- Ba sơ đồ draw.io và PNG, bản thiết kế cần TV4 duyệt.
- [Dump tổng hợp cho TV4](../handoff/TV3_G2/workforce_g2.dump), checksum và kết quả kiểm restore.

TV5 replay dữ liệu nguồn và kiểm độc lập trên database riêng. Chỉ chốt G2 sau khi nhóm ghi nhận kết quả Power BI và QA thực tế trong [báo cáo bàn giao](../reports/TV3_week2_summary.md).
