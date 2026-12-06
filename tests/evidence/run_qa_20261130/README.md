# Kiểm bộ chạy QA TV5 ngày 30/11/2026

Khung runner do TV5 gửi; Codex hoàn thiện và kiểm theo yêu cầu TV1. Kết quả này nhận đúng phạm vi bộ chạy và regression bằng dữ liệu thử. Không ghi thay chữ ký hoặc lượt chạy độc lập của TV5 trên Windows.

| Kiểm đã thực hiện | Kết quả | Bằng chứng |
|---|---|---|
| 11 kiểm hợp đồng của runner | PASS | [runner_contract.log](runner_contract.log) |
| `source` trên PostgreSQL với fixture | PASS, mã thoát 0 | [source.log](source.log) |
| `model` trên PostgreSQL với fixture | PASS, mã thoát 0 | [model.log](model.log) |
| `replay` trên PostgreSQL với fixture | PASS, mã thoát 0 | [replay.log](replay.log) |
| Runner gọi đủ ba nhóm trên | PASS, mã thoát tổng 0 | [qa_summary.csv](qa_summary.csv) |
| CLI thiếu config | Xử lý đúng: mã thoát 2, ba nhóm NOT_RUN, không có log/mã thoát của script chưa chạy | [missing_config_summary.csv](missing_config_summary.csv) |
| Database tạm sau khi chạy | Không phát sinh database `tv3_g2_check_*` còn lại so với trước lượt kiểm | [validation.json](validation.json) |

Môi trường: macOS, Python 3.12.14, PostgreSQL 17.12 (Homebrew); psycopg/psycopg-binary 3.3.9, PyArrow 26.0.1, python-dotenv 1.2.4. Config kết nối chỉ lưu local và không đưa vào bằng chứng.

Lệnh đã chạy với Python trong môi trường QA:

```sh
python -m unittest discover -s tests -p test_run_qa.py -v
python tests/run_qa.py
python tests/run_qa.py --config configs/missing_for_runner_check.local
```

Lệnh cuối cố ý dùng đường dẫn không tồn tại để kiểm nhánh NOT_RUN; mã thoát 2 là kết quả mong đợi. Các kiểm child trả mã 7, lỗi khởi chạy, ngắt lượt, thiếu dependency/script, chọn nhóm, tách thư mục và đường dẫn được thực hiện bằng tiến trình nhỏ/mô phỏng trong bộ unit test; không diễn giải thành chạy các tình huống đó trên dữ liệu thật.

**Chưa kiểm trong lượt này:** chạy trên Windows; nạp đủ 12 Parquet thật; business FK toàn bộ nguồn; PBIX, DAX, SQL–DAX hoặc public. Kết quả 3/3 là số nhóm regression đạt, không phải toàn bộ Q01–Q15 đã đạt. Không đổi tracker hoặc nghiệm thu L5-04/L5-05/L5-06 từ kết quả này. Public Power BI vẫn hoãn.

Hash file và phạm vi chi tiết nằm trong [validation.json](validation.json). Dữ liệu thử, config và thư mục `.qa/` không commit; chỉ lưu các log/CSV được chọn của lượt đã kiểm.
