# Kế hoạch kiểm thử TV5 — Q01 đến Q15

Ngày lập/cập nhật: **2026-11-29**, múi giờ Asia/Ho_Chi_Minh. Owner: **TV5**. Reviewer nghiệm thu hồ sơ: **TV1 đã xác nhận L5-01/L5-02 ngày 29/11/2026**, [nguồn xác nhận](../evidence/TV5_week1/TV1_acceptance_20261129.md). TV2/TV3/TV4 nhận phát hiện theo sản phẩm mình sở hữu.

## Phạm vi và quyết định áp dụng

- Bản phân công V3, mục 10 xác định Q01–Q15. Kế hoạch thực thi mục 6 yêu cầu mỗi test có owner, thao tác, expected, actual, status, evidence, reviewer và thời gian.
- **Tuần 1:** hoàn thiện L5-01, kiểm nguồn/Dictionary L5-02. Không cần chạy trước các phép DB/BI của tuần 2–4 để hoàn thành test plan.
- **Quyết định trực tiếp của người dùng ngày 29/11/2026:** bỏ qua công bố công khai của TV4 lúc này, chỉ public sau khi làm xong toàn bộ. Vì vậy Q13/L5-03 được **DEFERRED_BY_USER đến cuối dự án**, không gắn FAIL/BLOCKED cho tuần 1. Yêu cầu kiểm an toàn và anonymous vẫn giữ ở giai đoạn công bố.
- Chạy độc lập bằng PyArrow; không import hoặc chạy mã đo của TV1/TV2/TV3. Hồ sơ các thành viên chỉ là giá trị đối chiếu. Raw, báo cáo gốc và Dictionary của TV2 không bị sửa.
- Kết quả thực thi của trợ lý được ghi đúng nguồn. TV1 đã trực tiếp xác nhận hai sản phẩm tuần 1; cập nhật DONE/PASS theo xác nhận đó. Các kịch bản toàn hệ thống chưa chạy vẫn NOT_RUN/PARTIAL.

## Baseline và cách chạy đã kiểm

12 Parquet, ba family, bốn kỳ 202503–202506; Employment **v4**, Accessions và Separations **v5**. Mọi so sánh phải giữ cùng version/hash/kỳ/filter.

```sh
python -m venv .qa/tv5_week1_venv
.qa/tv5_week1_venv/bin/python -m pip install -r evidence/TV5_week1/requirements-qa.txt
.qa/tv5_week1_venv/bin/python tests/tv5_source_audit.py \
  --raw Group13_HR_Management_Dataset --run-id run_20261129_recheck01
python evidence/TV5_week1/build_week1_package.py
python tests/verify_tv5_week1_package.py
```

Trên Windows dùng `py -m venv .qa\tv5_week1_venv`, thay Python bằng `.qa\tv5_week1_venv\Scripts\python.exe`. `--raw` trỏ tới thư mục gồm `employment/`, `accessions/`, `separations/`. Mỗi lần chạy dùng run-id mới; script từ chối ghi đè lượt cũ. `LATEST_RUN.json` chỉ tới lượt mới nhất. Script đo chỉ đọc nguồn, ghi đầu ra của TV5.

Lượt đã chạy: **run_20261129_week1_audit**, 2026-11-29T11:19:56.440442+07:00 → 2026-11-29T11:20:26.701338+07:00. Quét **9.181.290 dòng**, **6.848 kiểm tra PASS / 0 FAIL** trong 30.261 giây. Đây là số phép so sánh đo nguồn, không phải 6.848 kịch bản end-to-end hoặc Q01–Q15 đều PASS.

## Quy ước kết quả

| Status | Ý nghĩa |
|---|---|
| PASS | Đã thực thi đúng phạm vi của test và có actual/evidence phù hợp expected. |
| PARTIAL | Chỉ phần nguồn/định nghĩa đã kiểm; phần DB/BI hoặc miền mã lịch sử chưa đủ. |
| FAIL | Đã chạy và expected khác actual; mở phát hiện, không sửa nguồn của thành viên khác để khớp. |
| NOT_RUN | Chưa thực thi; dữ liệu mẫu và kết quả tự kiểm của owner không thay QA TV5. |
| DEFERRED_BY_USER | Hoãn theo quyết định người dùng; không phải PASS, FAIL hoặc blocker tuần 1. |

## Danh sách 15 kịch bản

File máy đọc đầy đủ trường bắt buộc: [test_cases_q01_q15.csv](test_cases_q01_q15.csv). Tóm tắt phạm vi:

| ID | Kiểm tra | Owner | Kỳ thực hiện | Kết quả hiện tại |
|---|---|---|---|---|
| Q01 | 12 file / baseline | TV5; phối hợp TV2 | Tuần 1 | PASS |
| Q02 | Row count / count | TV5; phối hợp TV2;TV3 | Tuần 1 | PASS |
| Q03 | Data Dictionary / nghĩa và miền mã | TV5; phối hợp TV1;TV2 | Tuần 1, kiểm miền lịch sử tiếp ở tuần 2 | PARTIAL |
| Q04 | Source PK/FK | TV5; phối hợp TV1;TV2;TV3 | Tuần 2 | NOT_RUN |
| Q05 | Không tạo quan hệ nhân viên giả | TV5; phối hợp TV1;TV3 | Nguồn tuần 1, model tuần 2 | PARTIAL |
| Q06 | Headcount end-to-end | TV5; phối hợp TV3;TV4 | Tuần 2 | NOT_RUN |
| Q07 | Report month / effective month | TV5; phối hợp TV2;TV3 | Nguồn tuần 1, DB/BI tuần 3 | PARTIAL |
| Q08 | Rerun / version | TV5; phối hợp TV2;TV3 | Tuần 3 | NOT_RUN |
| Q09 | NULL / empty / REDACTED | TV5; phối hợp TV2;TV3 | Nguồn tuần 1, ETL tuần 2 | PARTIAL |
| Q10 | Data Mart thật | TV5; phối hợp TV3 | Tuần 3 | NOT_RUN |
| Q11 | Mô hình vật lý / keys / hierarchy | TV5; phối hợp TV3;TV4 | Tuần 2–3 | NOT_RUN |
| Q12 | 3 dashboard / 10 SQL–DAX cases | TV5; phối hợp TV1;TV4 | Tuần 4 | NOT_RUN |
| Q13 | Public model / anonymous / export | TV5; phối hợp TV1;TV4 | Cuối dự án theo quyết định người dùng 29/11/2026 | DEFERRED_BY_USER |
| Q14 | Benchmark công bằng | TV5; phối hợp TV1;TV3 | Tuần 4 | NOT_RUN |
| Q15 | Hồ sơ / 5 chữ ký / backup | TV5; phối hợp TV1 | Cuối dự án | NOT_RUN |

## Thao tác, expected, actual và evidence

### Q01 — 12 file / baseline

- Task / tiêu chí: **L5-02 / C03**; owner TV5, phối hợp TV2.
- SQL / script / bước chạy: python tests/tv5_source_audit.py --raw Group13_HR_Management_Dataset --run-id <NEW_RUN_ID>
- Expected: Đủ 3 family × 4 kỳ 202503–202506; Employment v4, event v5; metadata/schema/SHA-256 khớp inventory, manifest, TV1; không có file thừa/trùng.
- Actual: 12/12 file, 301.504.795 byte; SHA-256 và schema khớp; đã quét trực tiếp toàn file.
- Status: **PASS**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/inventory_crosscheck.csv`.
- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.

### Q02 — Row count / count

- Task / tiêu chí: **L5-02 / C03;C07**; owner TV5, phối hợp TV2;TV3.
- SQL / script / bước chạy: Cùng lệnh audit Q01; đọc checks.csv có test_id Q02.
- Expected: Employment 9057997; Accessions 30782; Separations 92511; tổng 9181290; SUM(count)=số dòng, count parse được và bằng 1.
- Actual: 9057997 + 30782 + 92511 = 9181290; count chỉ bằng 1 trong cả 12 file.
- Status: **PASS**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/checks.csv`.
- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.

### Q03 — Data Dictionary / nghĩa và miền mã

- Task / tiêu chí: **L5-02 / C03**; owner TV5, phối hợp TV1;TV2.
- SQL / script / bước chạy: Chạy audit Q01; đối chiếu từng field/family/definition với FWD workbook; kiểm reports/qa_dictionary_semantics_review.csv; đối chiếu manifest codebook theo kỳ.
- Expected: 64 mục khớp kiểu, mẫu số, tỷ lệ và ví dụ; nghĩa có locator; mã chỉ VERIFIED khi có miền đúng kỳ và audit đầy đủ.
- Actual: 64/64 mục dữ liệu khớp; 61 mục raw có định nghĩa và family đúng trong FWD; 3 report_month là derived. Miền mã lịch sử vẫn PARTIAL, Grade độc lập UNSUPPORTED.
- Status: **PARTIAL**. Evidence: `reports/qa_dictionary_semantics_review.csv`.
- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.

### Q04 — Source PK/FK

- Task / tiêu chí: **L5-05 / C04**; owner TV5, phối hợp TV1;TV2;TV3.
- SQL / script / bước chạy: Trên DB QA đã nạp: SELECT file_id,source_row_ordinal,count(*) FROM ods.ods_accessions_record GROUP BY 1,2 HAVING count(*)<>1; lặp cho employment/separations. Với từng ref, LEFT JOIN theo đúng key và kỳ, đếm NULL/orphan/trùng ref và số dòng trước/sau; ghi CSV VERIFIED/PARTIAL/UNSUPPORTED.
- Expected: Không trùng source identity; ref key unique đúng scope; không mất/nhân dòng; exception có log và không tự công nhận R01 thay audit.
- Actual: Chưa chạy DB QA trong gói tuần 1.
- Status: **NOT_RUN**. Evidence: `docs/04_relationship_audit.csv; docs/04_source_model_handoff.md`.
- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.

### Q05 — Không tạo quan hệ nhân viên giả

- Task / tiêu chí: **L5-02;L5-05 / C04;C09**; owner TV5, phối hợp TV1;TV3.
- SQL / script / bước chạy: Audit Q01 kiểm schema không có employee_id. Tiếp theo review source→target, DDL và diagram; rà JOIN Fact–Fact theo agency/month; so grain và SQL trước/sau JOIN.
- Expected: Không phát minh employee_id; không dùng agency để match người; event aggregate riêng trước JOIN.
- Actual: 12 schema nguồn không có employee_id. Chưa review toàn bộ mô hình và câu JOIN trong gói này.
- Status: **PARTIAL**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/checks.csv`.
- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.

### Q06 — Headcount end-to-end

- Task / tiêu chí: **L5-06 / C07;C10**; owner TV5, phối hợp TV3;TV4.
- SQL / script / bước chạy: Tại 202504 và cùng agency_code: đọc Parquet, ODS, Fact; SELECT SUM(headcount) FROM mart.workforce_monthly WHERE month_key=202504; so DAX K01 cùng filter; ghi actual/delta và ảnh SQL/DAX.
- Expected: K01 toàn kỳ 2271969; từng agency và Unknown cùng filter khớp, không SUM bốn snapshot thành người duy nhất.
- Actual: Chưa chạy đối soát end-to-end TV5.
- Status: **NOT_RUN**. Evidence: `reports/07_mvp_reconciliation.csv (sẽ tạo tuần 2)`.
- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.

### Q07 — Report month / effective month

- Task / tiêu chí: **L5-02;L5-09 / C07;C10**; owner TV5, phối hợp TV2;TV3.
- SQL / script / bước chạy: Audit Q01 so time_field với tháng tên file. Sau này kiểm Fact report_month_key và effective_month_key rồi DAX từng vai trò tháng; đối chiếu SQL 202504 K06/K07 và toàn 4 kỳ.
- Expected: Nguồn có 269 Accessions + 324 Separations lệch kỳ; giữ đủ 593 dòng và cả hai time roles; K06/K07 mặc định report month.
- Actual: Đã đo trực tiếp 593 dòng nguồn lệch kỳ. Chưa kiểm bảo toàn qua DB/BI trong lượt này.
- Status: **PARTIAL**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/inventory_crosscheck.csv`.
- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.

### Q08 — Rerun / version

- Task / tiêu chí: **L5-08 / C07**; owner TV5, phối hợp TV2;TV3.
- SQL / script / bước chạy: Theo docs/TV3_week3_runbook.md, chạy vào DB QA riêng và --report-dir .qa/TV5_G3/<run>; lưu count/digest/KPI/FK trước; rerun 3 file 202505; so sau; thử mismatch version/hash trên fixture riêng.
- Expected: Count/digest/KPI/FK không đổi cho mọi kỳ; run log SKIPPED; mismatch bị reject và rollback; replacement nguồn thật chỉ PASS khi đã thử đúng file republish.
- Actual: Chưa chạy lại pipeline TV5; không lấy 17 PASS tự kiểm TV3 thay kết quả của TV5.
- Status: **NOT_RUN**. Evidence: `tests/idempotence_results.md (sẽ tạo tuần 3)`.
- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.

### Q09 — NULL / empty / REDACTED

- Task / tiêu chí: **L5-02;L5-04 / C03;C07**; owner TV5, phối hợp TV2;TV3.
- SQL / script / bước chạy: Audit Q01 phân loại NULL riêng; trim ASCII space để đếm empty; upper(trim)=REDACTED; mẫu số đúng family/file. Sau này đối chiếu raw flags, numeric NULL và Unknown trong ODS/Fact; không ép pay redacted thành 0.
- Expected: Mọi tỷ lệ dùng đúng số dòng; ba trạng thái rời nhau; raw và ảnh hưởng KPI giữ được; không tự điền lương.
- Actual: Đã so toàn bộ 804 file-field và 201 family-field với TV2, đồng thời 64 mục Dictionary. Chưa kiểm ETL/Unknown trong DB.
- Status: **PARTIAL**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/column_profile.csv; evidence/TV5_week1/run_20261129_week1_audit/column_quality_aggregated.csv`.
- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.

### Q10 — Data Mart thật

- Task / tiêu chí: **L5-09 / C07;C09**; owner TV5, phối hợp TV3.
- SQL / script / bước chạy: Trên DB QA: SELECT table_name FROM information_schema.tables WHERE table_schema='mart'; kiểm SQL DDL và SUM(headcount/accessions/separations) theo từng kỳ/agency ở hai Mart chính; so Fact đã aggregate riêng.
- Expected: Ít nhất workforce_monthly và personnel_flows_monthly có dữ liệu, đúng grain và tổng; không JOIN raw event facts.
- Actual: Chưa kiểm database trong lượt tuần 1.
- Status: **NOT_RUN**. Evidence: `sql/04_create_marts.sql; sql/tests/08_g3_full_baseline.sql`.
- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.

### Q11 — Mô hình vật lý / keys / hierarchy

- Task / tiêu chí: **L5-05;L5-09 / C06;C08;C09**; owner TV5, phối hợp TV3;TV4.
- SQL / script / bước chạy: So diagrams/09_dw_physical_overall.drawio với DDL; SELECT conrelid::regclass,contype,convalidated FROM pg_constraint WHERE connamespace IN (SELECT oid FROM pg_namespace WHERE nspname IN ('ods','dw','mart')); so grain, Unknown, role dates và catalog.
- Expected: Diagram, catalog, schema, Fact grain, PK/FK và Mart nhất quán; hierarchy chỉ có khi kiểm chứng; schema PROPOSED chưa tự thành approved.
- Actual: Chưa chạy kiểm model/database TV5 trong gói tuần 1.
- Status: **NOT_RUN**. Evidence: `docs/09_bus_matrix.md; docs/08_dimension_catalog.csv; sql/03_dw_ddl.sql`.
- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.

### Q12 — 3 dashboard / 10 SQL–DAX cases

- Task / tiêu chí: **L5-11 / C02;C10**; owner TV5, phối hợp TV1;TV4.
- SQL / script / bước chạy: Lập >=10 case: toàn kỳ từng tháng, agency thật, Unknown, occupation khi model hỗ trợ, thiếu prior month, prior=0, reset filter, drill, tooltip, đơn vị. Mỗi case ghi filter/value SQL/value DAX/delta/ảnh và story D1–D3.
- Expected: >=10 case khớp, BLANK/0 đúng nghĩa; 3 dashboard và 3 story; không đo chiều chưa có trong Mart.
- Actual: Chưa kiểm D1–D3 và slicer TV5.
- Status: **NOT_RUN**. Evidence: `reports/10_sql_dax_reconciliation.csv (sẽ tạo tuần 4)`.
- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.

### Q13 — Public model / anonymous / export

- Task / tiêu chí: **L5-03;L5-12 / C10**; owner TV5, phối hợp TV1;TV4.
- SQL / script / bước chạy: Khi sản phẩm hoàn tất: nhận URL public từ TV4; kiểm model chỉ chứa aggregate; mở cửa sổ ẩn danh/thiết bị không đăng nhập; kiểm truy cập, show data, export và tải file; lưu URL/thời gian/ảnh/expected/actual.
- Expected: Link anonymous hoạt động hoặc phương án khác được giảng viên chấp thuận; không raw/record-level/lương. Không suy FAIL từ đuôi email hay thiếu quyền admin của tài khoản khác.
- Actual: HOÃN THEO QUYẾT ĐỊNH NGƯỜI DÙNG. Không kiểm publish bây giờ; không phải blocker tuần 1 và không đánh dấu PASS.
- Status: **DEFERRED_BY_USER**. Evidence: `reports/qa_powerbi_publish.md; tests/publication_precheck.md`.
- Thời điểm kiểm: 2026-11-29. Nghiệm thu chính thức: **chờ TV1**.

### Q14 — Benchmark công bằng

- Task / tiêu chí: **L5-10 / C11**; owner TV5, phối hợp TV1;TV3.
- SQL / script / bước chạy: Dùng DB benchmark riêng: đối chiếu kết quả hai truy vấn tương đương trước; EXPLAIN (ANALYZE,BUFFERS,FORMAT JSON) cho mỗi biến thể; 1 warm-up + >=3 đo, ghi CPU/RAM/DB/cache/index/median; giữ cùng baseline/filter.
- Expected: Kết quả tương đương; >=3 mẫu/biến thể và median; không nhận kết quả tự kiểm TV3 thành test TV5.
- Actual: Chưa benchmark TV5 trong tuần 1.
- Status: **NOT_RUN**. Evidence: `sql/tests/09_benchmark.sql; reports/11_benchmark_results.csv (sẽ tạo tuần 4)`.
- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.

### Q15 — Hồ sơ / 5 chữ ký / backup

- Task / tiêu chí: **L5-15;L5-16 / C01;C02;C11**; owner TV5, phối hợp TV1.
- SQL / script / bước chạy: Kiểm manifest/hashes của báo cáo, slide, PBIX, SQL, ETL, dump và evidence C01–C11; render báo cáo đọc font/layout; xác nhận 3 phần, TNR12, phiếu 5 chữ ký thật; demo offline và lỗi mạng/DB/BI.
- Expected: Đúng phiên bản demo và nộp; đủ chữ ký thật; bản backup mở được; không tạo chữ ký hay ghi đã duyệt thay thành viên.
- Actual: Chưa nghiệm thu gói nộp cuối kỳ.
- Status: **NOT_RUN**. Evidence: `reports/11_release_checklist.md (sẽ tạo cuối dự án)`.
- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.

## Ghi nhận lỗi và điều kiện đóng

Sổ theo dõi cục bộ: [qa_issue_log.csv](../reports/qa_issue_log.csv). Mỗi phát hiện có owner, severity, expected/actual, bước tái hiện, hạn/điều kiện xử lý, evidence và retest. Không tạo/sửa issue GitHub hoặc gửi tin nhắn thay nhóm trong gói này.

Chỉ đóng lỗi sau khi owner trả sản phẩm và TV5 chạy lại đúng case. Trước nghiệm thu cổng, người xác nhận đối chiếu version, scope và expected/actual. Công bố public, chữ ký, phê duyệt giảng viên và kết quả tự kiểm của owner được ghi riêng, không dùng thay nhau.
