# Bằng chứng review PR #60 / #61 / #62

[Kết luận, phạm vi nhận và việc còn mở](../../reports/PR_60_61_62_review_20261129.md).

- `regression_results.json` và sáu `.log`: lượt chạy mới của Codex trên bản ghép, PostgreSQL 17.12, theo yêu cầu TV1. Chỉ DB tạm của regression bị tạo/xóa.
- `artifact_results.json`: đối chiếu manifest/count/digest/code hash trong bằng chứng TV3; kiểm workbook Duty Stations bằng XML; tính lại median benchmark; restore thật dump/schema vào DB tạm; chạy SQL08 chỉ đọc DB đầy đủ đã có. Không gọi đây là lượt nạp mới 12 file hoặc benchmark độc lập của TV5.
- `tv4_category_handoff.json`: các ảnh gốc tại commit PR48 đã được mở kiểm, cùng link và checksum. Không chép thêm ảnh hoặc merge PR48; không chạy Power BI mới trong lượt này.
- `acceptance.json`, `github_sync.json`: nguồn ủy quyền, kết luận chốt L2-02, ba PR đã merge, bốn issue đóng và bốn issue giữ REVIEW.
- `tracker_sync.json`: hash trước/sau, danh sách ô cho phép, diff từng ô, công thức và native features giữ nguyên. Google Sheets `NOT_SYNCED_NO_CONNECTION`; không tạo spreadsheet khác.
- `package_verification.txt`: verifier hồ sơ sau chỉnh tracker, 135 PASS/0 FAIL; kiểm tính nhất quán, không thay nghiệm thu người dùng cho task ngoài phạm vi.

Tái chạy sáu bộ kiểm từ gốc checkout, với config kết nối PostgreSQL riêng:

```sh
python tests/g2_source_checks.py --config configs/.env
python tests/g2_model_checks.py --config configs/.env
python tests/g2_replay_checks.py --config configs/.env
python tests/g3_full_checks.py --config configs/.env
python tests/g2_coverage_checks.py --config configs/.env
python evidence/TV3_review_50_53/review_checks.py --checkout . --config configs/.env
```

`review_checks.py` cần `--checkout` trỏ gốc checkout tuyệt đối khi chạy ở môi trường khác. Config thật và dữ liệu raw không nằm trong gói bằng chứng. Hồ sơ full-run của TV3 giữ nguyên tại `evidence/TV3_review_50_53/`; bản xem trước QA ban đầu vẫn được giữ để truy vết.
