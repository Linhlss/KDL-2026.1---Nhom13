# TV3 review #50 và #53 — PostgreSQL 18

Người thực hiện: **TV3 / TrTung208, có hỗ trợ Codex**. Đây là review kỹ thuật của TV3; TV1 quyết định nghiệm thu/merge và TV2 tự xác nhận nghiệp vụ. Không thay chữ ký của TV1, TV2, TV4 hay TV5.

## Kết quả thực đo

| Kiểm tra thực đo | main | PR #60 |
| --- | ---: | ---: |
| Regression exit 0 | 4/4 | 5/5 |
| J06 | 84 PASS + 12 DAX PENDING | 84 PASS + 12 DAX PENDING |
| Chất lượng | 152/152 | 152/152 |
| Rerun May: bảng có count/digest không đổi | 15/15 | 17/17 |
| Agency Unknown | 0 | 0 |
| Fact Employment / Accessions / Separations | 9.057.997 / 30.782 / 92.511 | 9.057.997 / 30.782 / 92.511 |
| Dimension tháng / agency / category | 9 / 521 / 53 | 9 / 521 / 53 |
| Nhóm workforce / flows Mart | 510 / 361 | 510 / 361 |
| Category / K10 Mart | Chưa có | 1.697 / 104 |
| Dump trong repo đã kiểm restore | 30343 byte / 5 bảng | 53139 byte / 7 bảng |

**Kết luận TV3: đồng ý phần sửa pipeline và cách giữ hai nhánh logic ở PR #60.** Không phát hiện thay đổi grain, mất/nhân dòng hoặc sai KPI trong phạm vi đã chạy. Bản sửa nhỏ của hồ sơ review loại bỏ số bàn giao ghi cứng trong script sinh biên bản; đã chạy được trên cả main (2 Mart) và PR #60 (4 Mart).

15 phạm vi snapshot chung có digest COPY nhị phân theo PK trùng nhau giữa hai DB độc lập (định danh Source/Staging/ODS và toàn bộ cột Dim/Fact/Mart); các trạng thái tra mã và kết quả KPI tổng/theo cơ quan không đổi trên 12 file thật. Khác biệt là 2 Mart bổ sung và coverage audit của TV2. K10 có 104 dòng, 2 dòng có tỷ lệ chính thức và 20 dòng có trạng thái DW. Giữ đủ 593 event khác kỳ.

Dump của cả hai phiên bản khớp nội dung và các quan hệ theo khóa tự nhiên với DB tương ứng; xem `exact_row_equality` để phân biệt phân bổ khóa surrogate giữa hai lượt độc lập. Dùng lại dump đã được TV1 tạo trong PR #60; không tạo một archive khác chỉ vì thời điểm chạy lại khác.

Hai full-run chạy đồng thời trên cùng máy; thời gian trong execution.json dùng truy vết lượt chạy, không phải benchmark hiệu năng.

## Phạm vi và phiên bản

- [#50](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/50): review 7 thay đổi của TV1 ở `51ab0d9416ec7acde0b37afa58967af1146750d7` và `3fab5b9f7b466a4d20838a37c486e0faef2c5bf7`.
- Checkout `main` được kiểm: **`c372e7edc6b1593c1e291e7079468d75f4823860`** (đã chứa PR #49).
- [#53](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/53): review bản gộp đã có trong [PR #60](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/60), HEAD **`160f4795476568b1f87f124a8f9115b1c5d76004`**. Không tạo lại bản gộp hoặc tự merge PR của TV1.
- PR #60 giữ tác giả TV2: `f7f9afa` có trailer cherry-pick từ `aaee4ce2b94e9d899483023944a6f4060a95d71c`; `f8ecfb0` từ `dfc3cc509184d6167d175c8221aff9c893b2e3ad`.
- Hai checkout sạch, hai DB mới; cùng 12 Parquet thật tháng 03–06/2025, cùng cấu hình PostgreSQL 18.7/Python 3.12.14. Raw/config không được commit. Các file có hậu tố ` 2` do đồng bộ ở workspace không được dùng cho lượt chạy.

## Cách đọc bằng chứng

- `main/` và `pr60/`: log regression, full pipeline, execution metadata, manifest và các CSV/digest của lượt chạy tương ứng.
- `comparison.json`: kết quả đối chiếu do [compare_runs.py](compare_runs.py) kiểm trực tiếp trên hai DB sau khi chạy xong, gồm SQL08 và restore dump trong repo.
- `comparison.log`: đầu ra lệnh đối chiếu.
- `generator_check.log`: chạy script sinh biên bản đã sửa trên DB thật, trong checkout kiểm thử riêng.
- `review_checks.py`: ca biên độc lập bổ sung cho những thay đổi không được baseline thật kích hoạt.

Các log regression có thể chứa thông báo FAIL từ ca âm được cố ý kích hoạt (file thiếu/COPY lỗi). Kết quả toàn bộ lệnh phải đọc ở `execution.json` (`exit_code=0`), không suy ra từ việc tìm chuỗi FAIL trong log.

## Review 7 thay đổi của #50

| Mục | Nhận xét kỹ thuật và bằng chứng |
| --- | --- |
| 1. Nhãn REVIEW | Chỉ 5 phân loại trong hợp đồng được chấp nhận; dùng `proposed_display_label`, đánh dấu `REVIEWED_TV2`; không nâng thành VERIFIED. Group toàn bộ khóa trước HAVING `count(*)=1` chặn lookup trùng, PK của `ref.label_review` chặn nhân join. Ca bổ sung kiểm đủ 5 lớp cùng HOLD, chưa duyệt, nhãn NULL/rỗng và khóa trùng. |
| 2. J06 | `mart_measure` so tổng Fact theo snapshot month cho Employment và report month cho event. Ca bổ sung có 2 dòng/file nhưng chỉ 1 dòng thuộc snapshot month đang đối soát; đồng thời chứng minh Mart bị sửa sai bị từ chối. |
| 3. SQL07 | FULL JOIN theo `(month_key, agency_key)` giữ cơ quan chỉ có event. Ca bổ sung có cơ quan AG2: headcount 0, Accessions 1, Separations 1, ở cả hai kỳ. |
| 4. Transfer DDL | Chạy guard trên DDL hiện tại và bản tạm đổi kiểu headcount; bản lệch bị từ chối trước khi chuyển dữ liệu. |
| 5. UTF-8 | Các điểm đọc/ghi text của ETL dùng encoding rõ ràng; ca nhãn tiếng Việt có dấu được giữ nguyên trong PostgreSQL. Chưa gọi đây là thử máy Windows. |
| 6. Sinh biên bản | DB/commit lấy từ manifest; máy và operator phản ánh lượt chạy; Unknown và nhóm Mart đo từ DB. Có lỗi còn sót ở đoạn bàn giao ghi cứng `9/493/53/486/340`; PR review này sửa để đọc danh mục từ `g2_transfer.TABLES` và số dòng từ DB. Không dùng số dòng DB để tự khẳng định dump đã restore đúng. |
| 7. Regression | `check_label_review` được gọi ở cả main và PR #60; log có đúng dòng `PASS TV2-reviewed REVIEW agency loads with display label; HOLD stays Unknown`. |

CSV TV2 có 131 dòng: FORMATTING 44, ABBREVIATION 43, TEXT_VARIANT 20, DOCUMENTED_RENAME 8, APOSTROPHE_REPAIR 8, HOLD_ORG_SCOPE 8. Trong đó 28 Agency–tháng (7 mã × 4 kỳ) đều là ABBREVIATION. Các HOLD là đơn vị con AF4F/ARE1; không tự suy ra thay đổi cơ cấu tổ chức. Đây là đối chiếu với phân loại TV2 đã bàn giao, chưa phải xác nhận mới của TV2 trên issue.

## Review tích hợp #53

- Giữ `lookup_state_sql()` và toàn bộ đường nạp/áp dụng `ref.label_review`/`BENIGN_REVIEW`.
- `btrim/upper` chỉ phân loại sentinel và loại sentinel khỏi lookup; join mã bình thường vẫn so nguyên chuỗi. Test TV2 kiểm `001` map được, ` 001 ` vẫn UNKNOWN, ` redacted ` là REDACTED và chuỗi gốc không đổi.
- `ref.label_review` và `audit.lookup_coverage_snapshot`/`audit.fk_lookup_coverage` cùng tồn tại. Coverage ràng buộc hash/số dòng với audit nguồn gốc; view chỉ nhận file active LOADED cùng SHA. VERIFIED đòi COMPLETE; mẫu/PARTIAL không có tỷ lệ chính thức, mẫu số 0 cho NULL.
- Grain Fact giữ `(file_id, source_row_ordinal)`. Lookup duy nhất theo relation/kỳ/mã; Dimension có UNIQUE tự nhiên; category Mart tổng hợp riêng từng event rồi UNION ALL. Hai Marts mới không làm nhân dòng Fact hay đổi tổng K01/K06/K07.
- Cả `check_lookup_states`, `check_label_review`, `check_new_marts` được gọi trong bộ model; chạy thêm `g2_coverage_checks.py`.
- Trước/sau dữ liệu thật và dump: đọc kết quả đo trong `comparison.json`; các thay đổi về sentinel được kiểm riêng bằng fixture, không suy diễn baseline có thay đổi nếu số thực đo bằng 0.

## Chạy lại

Tạo hai checkout bằng Git từ đúng SHA trên, cài `requirements.txt`, dùng config riêng ngoài Git và PostgreSQL 18. Mỗi phiên bản chạy trên một DB trống riêng; không tái sử dụng DB bàn giao.

```sh
python tests/g2_source_checks.py --config <config>
python tests/g2_model_checks.py --config <config>
python tests/g2_replay_checks.py --config <config>
python tests/g3_full_checks.py --config <config>
# Chỉ có ở PR #60:
python tests/g2_coverage_checks.py --config <config>
python -u etl/g3_pipeline.py --config <config> --database <DB-moi> \
  --raw-dir <12-Parquet> --report-dir <reports-rieng> --verify-rerun --quality-check
```

Từ nhánh chứa hồ sơ review:

```sh
python evidence/TV3_review_50_53/review_checks.py --checkout <checkout-main-hoac-PR60> --config <config>
python evidence/TV3_review_50_53/compare_runs.py --runs-dir <thu-muc-hai-luot> --config <config>
```

`compare_runs.py` đọc tên DB/checkout ở `<thu-muc-hai-luot>/{main,pr60}/execution.json` và báo cáo ở `reports/`. Các lệnh chính xác, thời gian, exit code và đường dẫn thực tế của lượt này được giữ trong `execution.json`. Restore dùng DB tạm rồi xóa DB tạm; chỉ đọc hai DB full-run. Những file evidence đã lưu không tự tạo lại DB đã bị xóa.

## Ranh giới nghiệm thu

Đề nghị TV1 review bản sửa biên bản và kết quả kỹ thuật của TV3; TV2 xác nhận cách gộp trên #53. Giữ hai issue mở đến khi reviewer chốt. Giữ nhánh `codex/g2-alignment` cho đến khi PR #60 merge và TV2 đồng ý. Windows/Power BI/SQL–DAX, republish thật và nghiệm thu độc lập TV5 không được coi là đã PASS bởi lượt chạy này.
