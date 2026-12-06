# Chạy QA tự động của TV5

`run_qa.py` gom ba bộ regression G2 đã có, lưu log và tổng hợp kết quả theo từng lượt. Khung ban đầu do TV5 cung cấp; bản này được Codex hoàn thiện và kiểm theo yêu cầu TV1.

**TV5 chạy trên Windows: [bắt đầu từ hướng dẫn lấy code mới, chạy kiểm và gửi bằng chứng](TV5_WINDOWS_QA.md).** Hướng dẫn dùng bản clone QA riêng và có mẫu kết quả gửi TV1.

## Phạm vi

| Nhóm | Script | Nội dung |
|---|---|---|
| `source` | [g2_source_checks.py](g2_source_checks.py) | Nạp nguồn, checksum/version, chạy lại và rollback khi nạp lỗi |
| `model` | [g2_model_checks.py](g2_model_checks.py) | Fact/Mart, lookup/Unknown, nhãn đã duyệt, giữ dữ liệu các kỳ, category và K10 |
| `replay` | [g2_replay_checks.py](g2_replay_checks.py) | J06 phát hiện thiếu/sai các tầng; cấu hình, đối soát trực tiếp và tách báo cáo QA |

**PASS chỉ có nghĩa các nhóm đã chọn chạy đạt trên dữ liệu thử tổng hợp (fixture).** Các script tạo/xóa database tạm `tv3_g2_check_*` trên PostgreSQL được cấu hình. Chúng cần kết nối database bảo trì `postgres` và quyền `CREATEDB`; `PGDATABASE` không chọn database đích cho ba bộ regression này.

Runner không thực thi lượt nạp đủ 12 Parquet thật, không mở PBIX hay chạy DAX, không kiểm công bố và không tự nghiệm thu Q01–Q15 hoặc L5-04/L5-05/L5-06. Kiểm với dữ liệu thật tiếp tục theo [hướng dẫn TV5 replay G2](../handoff/TV3_G2/TV5_REPLAY.md); kế hoạch toàn bộ ở [test_plan.md](test_plan.md). Public Power BI vẫn hoãn đến khi dự án hoàn thiện.

## Chuẩn bị một lần

Dùng Python 3.12 và PostgreSQL theo môi trường repo. Ví dụ PowerShell tại thư mục gốc:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path configs/.env.qa.local)) { Copy-Item configs/.env.example configs/.env.qa.local }
```

Nếu đã có môi trường/config thì dùng lại, giữ nguyên nội dung cấu hình cũ. Điền `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD` của **server QA** trong file local. Không commit file này. `.gitignore` đã loại `.env.*` và `.qa/`. Không dùng chế độ Python `-O`, `-OO` hoặc `PYTHONOPTIMIZE`, vì các bộ regression có dùng `assert`.

## Chạy

Sau khi kích hoạt môi trường Python có đủ `requirements.txt`:

```sh
python tests/run_qa.py
```

Windows cũng có thể gọi trực tiếp:

```powershell
.\.venv\Scripts\python.exe tests/run_qa.py
```

Chọn config khác hoặc chỉ chạy nhóm liên quan khi ETL/DDL/lookup thay đổi:

```sh
python tests/run_qa.py --config configs/.env.qa.local --checks source model
python tests/run_qa.py --config configs/.env.qa.local --output-root .qa/TV5_manual
```

Các đường dẫn tương đối của `--config` và `--output-root` luôn tính từ gốc repo. Có thể chạy từ thư mục khác bằng đường dẫn tuyệt đối tới `run_qa.py`. Mọi script con dùng cùng Python của runner và chạy tại gốc repo.

## Đọc kết quả

Mỗi lượt tạo thư mục duy nhất `.qa/TV5_Run_<ngày_giờ_microsecond>_<hậu_tố>/`, không ghi đè lượt cũ. Nếu đổi `--output-root`, thư mục nằm dưới đường dẫn đã chọn.

```text
TV5_Run_<thời_gian>_<hậu_tố>/
  source.log
  model.log
  replay.log
  qa_summary.csv
```

`qa_summary.csv` có nhóm kiểm, script, phạm vi, mã thoát mong đợi/thực tế, trạng thái, thời gian, tên log và giải thích. Tên log tính từ thư mục lượt chạy. Nhóm chưa chạy để trống mã thoát thực tế và tên log. Log có cả stdout và stderr; runner không in nội dung config.

| Trạng thái | Ý nghĩa |
|---|---|
| `PASS` | Script đã chạy và trả mã `0` |
| `FAIL` | Script đã chạy và trả mã khác `0`; đọc log để phân biệt lỗi phép kiểm và lỗi môi trường |
| `NOT_RUN` | Chưa chạy, ví dụ thiếu config/phụ thuộc/script hoặc dừng trước lượt này |
| `ERROR` | Không khởi chạy được tiến trình; không được tính PASS |
| `RUNNING` | Lượt chưa kết thúc; không được tính PASS |
| `INTERRUPTED` | Bị ngắt trong lúc chạy; không được tính PASS |

Runner lưu bảng trước khi chạy và sau mỗi nhóm. Nếu một script FAIL, các nhóm còn lại vẫn chạy. Nếu bị ngắt, bảng giữ phạm vi đã thực hiện và các nhóm chưa chạy.

| Mã thoát của runner | Ý nghĩa |
|---|---|
| `0` | Tất cả nhóm **được chọn** đã PASS |
| `1` | Có nhóm FAIL hoặc ERROR |
| `2` | Tham số/điều kiện chạy chưa hợp lệ; không kết luận dữ liệu đã FAIL |
| `130` | Bị ngắt; chưa hoàn thành lượt kiểm |

Trên PowerShell xem `$LASTEXITCODE`; trên macOS/Linux xem `$?`. Chạy chỉ `--checks model` đạt có nghĩa **1/1 nhóm đã chọn**, không phải toàn bộ ba nhóm đã đạt. Các lần đang chạy/bị ngắt không được dùng làm bằng chứng nghiệm thu. Khi gửi kết quả, kèm commit, môi trường, nhóm đã chạy, CSV và log; đọc các điều kiện kiểm, không chỉ đếm dòng chữ PASS.

## Kiểm chính bộ chạy

```sh
python -m unittest discover -s tests -p test_run_qa.py -v
```

Bộ này dùng các tiến trình Python nhỏ trong thư mục tạm để kiểm truyền mã lỗi, stdout/stderr, thiếu config/phụ thuộc/script, đường dẫn, tách lượt chạy, chọn nhóm, ngắt lượt và chế độ tối ưu Python. Đây là kiểm hợp đồng của runner, không thay cho chạy ba bộ regression PostgreSQL.

Hồ sơ kiểm phiên bản ngày 30/11/2026: [evidence/run_qa_20261130/README.md](evidence/run_qa_20261130/README.md).

## Bộ kiểm hỗ trợ TV3 tuần 4

```sh
python tests/tv3_week4_checks.py --config configs/.env.qa.local
```

Bộ kiểm tạo DB tạm và kiểm SQL export thực, BLANK/0, ratio/percent, metadata, ID bộ lọc, import actual một phần, giữ bằng chứng/template và từ chối chạy benchmark trên DB không có marker sandbox. Ca version đổi hai lần xuất liên tiếp phải giữ STALE_VERSION và `dax_data_version` gốc, kể cả khi SQL number không đổi.

Actual dùng trong bộ kiểm là fixture tổng hợp, không được ghi vào bảng đối soát thật hoặc gọi là kết quả TV4/TV5. [Runbook giao nhận](../docs/07_runbook.md) và [runner kiểm gói](../evidence/TV3_week4/run_release_checks.py) mô tả phần kiểm trên G3 thật; [bằng chứng TV3](../evidence/TV3_week4/review_20261206/release_manifest.json) có phạm vi và người chạy riêng.
