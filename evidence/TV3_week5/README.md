# Bằng chứng TV3 tuần 5

[run_20261213](run_20261213/) là lượt dựng sạch hoàn chỉnh được chọn để phát hành. Các thử nghiệm trung gian vẫn nằm trong `.qa/` local và không được dùng thay kết quả cuối. Nguồn Parquet, config và DB đầy đủ không được commit.

| Công cụ | Vai trò |
|---|---|
| `reproduce_week5.py` | Một lệnh baseline → G5 July thật → mapping → final checks |
| `run_baseline.py` | DB mới, 12 file, regression, pipeline và audit |
| `run_g5.py` | P1 thật, bảo toàn lịch sử, May rerun và P1 repeat |
| `verify_mapping.py` | Bản TV2 a511774 giống byte, 228 đích/SQL plan, đủ 50 cột DW |
| `verify_g5.py` | Kiểm nguồn/lineage/tháng/timing/quality/18 fingerprint |
| `run_final_checks.py` | 10 fixture P1, SQL 10–13, restore, benchmark, reference, so v18 |
| `export_handoff.py` | Tám bảng aggregate + schema-only, restore so chính xác |
| `compare_v18.py` | So dữ liệu tám bảng và 34 giá trị v18, giữ provenance/giới hạn |
| `collect_release.py` | Chỉ chọn chứng cứ từ clean replay PASS, chuẩn hóa đường dẫn local |
| `dax_handoff.py` | Query mới và import actual có operator/report commit/dump SHA |
| `build_diagrams.py`, `render_diagrams.mjs` | Draw.io → SVG/PNG 200 dpi từ catalog thực |
| `build_report.py`, `build_slides.mjs` | C06–C07 Word và chỉnh tám slide gốc từ final_data |
| `build_benchmark_report.py` | Tóm tắt số đo mới từ manifest, không dùng số cũ |

Các mã kiểm lõi ETL/SQL được lưu checksum trong từng manifest. `publication_receipt.json` ghi SHA bản gốc local và bản chuẩn hóa được commit: đường dẫn thay bằng `${REPO}`, `${CONFIG_FILE}`, `${BASELINE_RAW}`, `${PYTHON}`, `${HOME}`, newline văn bản về LF; số liệu/measure không đổi. Các file output được chọn gồm metadata, CSV và log kỹ thuật, không có password hoặc raw Parquet. `.gitattributes` giữ nguyên khoảng trắng của log psql/fixture và schema pg_dump đã kiểm, không chỉnh nội dung để làm đẹp diff.

Phụ thuộc chạy kho: Python và `requirements.txt`, PostgreSQL CLI trong PATH. Phụ thuộc authoring Office/hình: bundled runtime do `load_workspace_dependencies` cung cấp; Node cần `RUNTIME_NODE_MODULES`, `PRESENTATIONS_SKILL_DIR`, `RUNTIME_PYTHON`. `build_slides.mjs` import [deck gốc](assets/README.md), sửa nội dung/bảng/notes, giữ layout, rồi kiểm package/layout/native tables và import lại. Chạy `build_report.py` bằng Python có `python-docx`, render toàn bộ trang để kiểm trước khi bàn giao.

Các cổng TV5, máy demo, refresh live, người nhận, ghép slide và freeze đều còn PENDING. Không diễn giải tên người hỗ trợ hay một lượt TV3 chạy thành nghiệm thu độc lập.
