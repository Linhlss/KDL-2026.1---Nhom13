# TV5 kiểm các đầu việc tuần 1 của TV2 và TV3

**Chốt 29/11/2026:** Codex xác minh và nghiệm thu 8 task PASS trong phạm vi tuần 1 theo yêu cầu trực tiếp TV1. L2-02 giữ DOING/FAIL. [Quyết định](../evidence/TV5_week1/final_review_20261129/decision.json), [bảng chốt issue](TV5_status_review_20261129.md). Các mô tả quy trình trước chốt bên dưới là lịch sử kiểm kỹ thuật; trạng thái cuối theo CSV/quyết định và tracker đã đồng bộ.

**Ngày kiểm: 29/11/2026. Kết quả: 8/9 task ĐẠT QA, 1/9 CHƯA ĐẠT (L2-02).**
Người thực hiện: TV5 — Codex kiểm theo yêu cầu người dùng. Không ghi thay xác nhận cá nhân của TV1, TV2, TV3 hay TV4.

## Cách đọc kết quả

- ĐẠT là đủ điều kiện kiểm của TV5 trong phạm vi đầu việc tuần 1. Không phải toàn bộ tiêu chí C03/C04/C06/C07 đã đạt.
- Tracker: cập nhật Q=PASS/FAIL, R ghi rõ kiểm bằng Codex; việc đạt giữ REVIEW chờ TV1 chốt DONE. Việc thiếu đầu ra giữ DOING/FAIL. Cột N tự báo và cột J phân công được giữ nguyên.
- L2-04/L3-04 được kiểm phối hợp theo kế hoạch thực thi; không thay quyết định của reviewer chính đã phân công trong tracker.
- Công bố công khai tiếp tục hoãn theo người dùng, không phải nguyên nhân chưa đạt trong đợt kiểm này.

## Kết quả theo đầu việc

| Task | Owner | Kết quả TV5 | Kết luận / việc tiếp |
|---|---|---|---|
| L2-01 | TV2 | ĐẠT | Đủ 12 file, 9.181.290 dòng. SHA-256, schema và số đo khớp; hai file prototype TV3 thuộc baseline. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |
| L2-02 | TV2 | CHƯA ĐẠT | Đã có định nghĩa FWD và ZIP EHRI Current/Past. Duty Stations mới có URL/NEED_VERIFY, chưa tìm thấy bản gốc/bản chụp và provenance của dữ liệu đã tải. TV2 lưu bản export/bản chụp Duty Stations và cập nhật manifest: URL, ngày lấy, file, SHA-256, phạm vi áp dụng; TV5 kiểm lại. |
| L2-03 | TV2 | ĐẠT | 64/64 mục khớp dữ liệu. Đã kiểm lại 61 locator định nghĩa FWD và 3 hợp đồng report_month; NULL/rỗng/REDACTED được tách riêng. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |
| L2-04 | TV2 | ĐẠT | ERD có PK (file_id, source_row_ordinal), lineage file 1:N, ba grain riêng; ba quan hệ lookup nét đứt/PARTIAL, không nối cá nhân xuyên họ. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |
| L2-05 | TV2 | ĐẠT | Đủ năm nhánh; các ví dụ 0301/GS/AC/SC tồn tại. Số 43 Accessions lệch tháng và 24.088 Separations khớp nguồn tháng 04. Sơ đồ tách ranh giới bàn giao. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |
| L3-01 | TV3 | ĐẠT | Cài đúng requirements, pip check đạt. Chạy SQL tạo đủ 7 schema hai lần trong cụm QA riêng; cấu hình mẫu dùng placeholder. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |
| L3-02 | TV3 | ĐẠT | Nạp 7.153 Accessions, 50.000 Employment và 24.088 Separations. Đối soát 5.348.476 ô, 0 lệch. Rerun, chặn checksum sai và rollback sau COPY đều đạt. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |
| L3-03 | TV3 | ĐẠT | Có kiến trúc và gói chuyển DB. Bằng chứng TV4 tuần 2 xác nhận Windows workforce_g2_tv4 tại localhost:5432, hash dump khớp, 5 bảng và SELECT 3 KPI đúng. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |
| L3-04 | TV3 | ĐẠT | Bản G2 ngày 21/11 đã có đầu vào TV2 và trạng thái từng quan hệ. Hai bộ thống kê khóa mẫu đã được TV5 tính lại khớp. DDL không áp FK nghiệp vụ ref chưa xác minh. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |

## Bằng chứng đã chạy

- Nguồn: quét lại độc lập đủ 12 Parquet, 9.181.290 dòng; 6.848/6.848 phép đối chiếu PASS, không sửa raw. [Kết quả](../evidence/TV5_week1/upstream_review_20261129/source_replay/summary.json).
- Dictionary: 64 mục đối chiếu dữ liệu, 61 định nghĩa tại đúng locator trong FWD và 3 metadata report_month. [Locator](../evidence/TV5_week1/upstream_review_20261129/definition_locator_checks.csv).
- PostgreSQL: môi trường QA riêng PostgreSQL 17.12 Homebrew/Python 3.12.14, cài đúng requirements; 32/32 kiểm tra đạt. Nạp ba nguồn tháng 04 với Employment giới hạn 50.000 dòng. 5.348.476 ô nguồn–DB khớp, giữ NULL/rỗng/REDACTED/mã số 0 đầu. Chạy lại không tăng dòng; checksum sai bị từ chối; lỗi cố ý sau COPY dữ liệu thật rollback về đúng trạng thái đã commit. [Kết quả](../evidence/TV5_week1/upstream_review_20261129/database_replay.json).
- Kết nối Windows: đã xem ba ảnh TV4 trong evidence/TV4_week2, kiểm SHA-256 dump đúng 837729db8c478d0cd8a08fa7aebb0b1154f67fbfeeeff7e31483ab0a48b3bcfa. 5 bảng có 3/123/14/114/88 dòng; K01/K06/K07 là 2.271.969/7.153/24.088. [Hồ sơ TV4](../docs/11_mvp_k01_result.md).
- Luồng nguồn đối chiếu trang chính thức [OPM Data Sources](https://data.opm.gov/resources/data-sources), truy cập 29/11/2026. [Duty Stations](https://data.opm.gov/data-standards/duty-stations) có chức năng Export; chưa thấy bản lưu đã tải trong gói reference TV2. Đây là yêu cầu lưu bản gốc của task, không phải lỗi dữ liệu nguồn.

## Phần chưa đạt và người xử lý

**L2-02 — TV2:** lưu bản export/bản chụp Duty Stations; ghi URL, ngày lấy, đường dẫn, SHA-256 và kỳ áp dụng/giới hạn trong reference_manifest.csv. TV5 kiểm lại tính toàn vẹn và phạm vi. Không coi danh sách hiện tại là bộ mã lịch sử đã VERIFIED.
**Giới hạn đã biết QA-W1-002 vẫn mở:** các miền mã lịch sử chưa đầy đủ. Việc này tiếp tục ảnh hưởng nghiệm thu quan hệ/coverage/hierarchy ở tuần 2, không làm mất kết quả inventory hoặc định nghĩa đã kiểm.

## Chi tiết phạm vi và tiêu chuẩn

### L2-01 — Inventory và checksum 12 Parquet

- Tiêu chuẩn: Đủ 12 file, đúng phiên bản, rows/columns/bytes/schema/hash; prototype TV3 cùng baseline.
- Kết quả: **ĐẠT**. Đủ 12 file, 9.181.290 dòng. SHA-256, schema và số đo khớp; hai file prototype TV3 thuộc baseline.
- Phạm vi: Không xác nhận độ đầy đủ của bảng mã lịch sử hoặc pipeline DB.
- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.
- Sản phẩm: `docs/03_source_inventory.csv`, `data/manifest/sha256.txt`
- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/source_replay/summary.json`, `reports/TV5_upstream_week1_review.md`

### L2-02 — Tài liệu OPM và bản gốc có provenance

- Tiêu chuẩn: Có FWD Dictionary, nguồn EHRI Current/Past và Duty Stations đã lưu bản gốc/bản chụp; có URL, ngày lấy, phạm vi và giới hạn.
- Kết quả: **CHƯA ĐẠT**. Đã có định nghĩa FWD và ZIP EHRI Current/Past. Duty Stations mới có URL/NEED_VERIFY, chưa tìm thấy bản gốc/bản chụp và provenance của dữ liệu đã tải.
- Phạm vi: Thiếu bản chụp là thiếu đầu ra lưu trữ của task. Các miền mã lịch sử PARTIAL là giới hạn riêng, không tự coi bảng mã hiện tại đúng kỳ 03–06/2025.
- Tiếp theo: TV2 lưu bản export/bản chụp Duty Stations và cập nhật manifest: URL, ngày lấy, file, SHA-256, phạm vi áp dụng; TV5 kiểm lại.
- Sản phẩm: `data/reference/README.md`, `data/reference/reference_manifest.csv`
- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv`, `reports/TV5_upstream_week1_review.md`

### L2-03 — Data Dictionary và nghĩa trường

- Tiêu chuẩn: 64 mục dataset–field: ví dụ thực, dtype, mẫu số, missing/REDACTED và định nghĩa; report_month được nhận diện là metadata dẫn xuất.
- Kết quả: **ĐẠT**. 64/64 mục khớp dữ liệu. Đã kiểm lại 61 locator định nghĩa FWD và 3 hợp đồng report_month; NULL/rỗng/REDACTED được tách riêng.
- Phạm vi: Đạt định nghĩa và đo chất lượng; không nâng business FK hoặc miền mã lịch sử lên VERIFIED.
- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.
- Sản phẩm: `docs/03_data_dictionary.csv`
- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/definition_locator_checks.csv`, `evidence/TV5_week1/upstream_review_20261129/source_replay/dictionary_data_review.csv`, `reports/TV5_upstream_week1_review.md`

### L2-04 — ERD nguồn v0/v1 và PK/FK dự kiến

- Tiêu chuẩn: source_file + ba bảng record, PK kỹ thuật và grain tách biệt; lookup chưa xác minh phải PARTIAL/nét đứt; không có employee_id giả.
- Kết quả: **ĐẠT**. ERD có PK (file_id, source_row_ordinal), lineage file 1:N, ba grain riêng; ba quan hệ lookup nét đứt/PARTIAL, không nối cá nhân xuyên họ.
- Phạm vi: Review phối hợp theo kế hoạch thực thi. Reviewer chính trong tracker vẫn TV1; đây là PASS thiết kế tuần 1, không phải PASS toàn bộ C04 hoặc FK DB.
- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.
- Sản phẩm: `diagrams/04_relational_source_erd.drawio`, `docs/04_source_model_handoff.md`
- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv`, `reports/TV5_upstream_week1_review.md`

### L2-05 — Taxonomy và luồng dữ liệu nguồn

- Tiêu chuẩn: Đủ năm nhánh, ví dụ truy được về file/tháng thật; phân biệt quy trình OPM với pipeline nhóm và nhãn dữ liệu trên mũi tên.
- Kết quả: **ĐẠT**. Đủ năm nhánh; các ví dụ 0301/GS/AC/SC tồn tại. Số 43 Accessions lệch tháng và 24.088 Separations khớp nguồn tháng 04. Sơ đồ tách ranh giới bàn giao.
- Phạm vi: Không nghiệm thu EDA chuyên sâu hoặc mô hình DW từ kết quả này.
- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.
- Sản phẩm: `docs/03_taxonomy.md`, `diagrams/03_opm_source_flow.drawio`
- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv`, `reports/TV5_upstream_week1_review.md`

### L3-01 — Môi trường PostgreSQL và cấu hình mẫu

- Tiêu chuẩn: Dependencies cài được, cấu hình mẫu không chứa mật khẩu; kết nối được và tạo đủ bảy schema, chạy lại an toàn.
- Kết quả: **ĐẠT**. Cài đúng requirements, pip check đạt. Chạy SQL tạo đủ 7 schema hai lần trong cụm QA riêng; cấu hình mẫu dùng placeholder.
- Phạm vi: Kiểm trực tiếp trên macOS/PostgreSQL 17.12. Không tuyên bố vừa cài lại trên Windows hay tái tạo chính xác máy TV3.
- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.
- Sản phẩm: `docs/06_environment_setup.md`, `configs/.env.example`, `sql/01_create_schemas.sql`, `requirements.txt`
- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/database_replay.json`, `evidence/TV5_week1/upstream_review_20261129/environment_dependencies.txt`, `reports/TV5_upstream_week1_review.md`

### L3-02 — Prototype ingest, đối soát và chạy lại

- Tiêu chuẩn: Nạp dữ liệu thật đúng hash, row count, ordinal, kiểu text; chạy lại không tăng dòng; lỗi phải giữ trạng thái đã commit.
- Kết quả: **ĐẠT**. Nạp 7.153 Accessions, 50.000 Employment và 24.088 Separations. Đối soát 5.348.476 ô, 0 lệch. Rerun, chặn checksum sai và rollback sau COPY đều đạt.
- Phạm vi: Employment chỉ kiểm 50.000 dòng đầu. Không dùng kết quả mẫu để nhận toàn kỳ hoặc toàn bộ pipeline.
- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.
- Sản phẩm: `etl/prototype_ingest.py`, `reports/TV3_week1_prototype_results.md`
- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/database_replay.json`, `evidence/TV5_week1/upstream_review_20261129/prototype_load_log.csv`, `reports/TV5_upstream_week1_review.md`

### L3-03 — Kiến trúc và phương án TV4 kết nối

- Tiêu chuẩn: Có file storage/ETL/DB/BI, địa chỉ vận hành và xác nhận TV4 restore/kết nối/SELECT hoặc bằng chứng lỗi.
- Kết quả: **ĐẠT**. Có kiến trúc và gói chuyển DB. Bằng chứng TV4 tuần 2 xác nhận Windows workforce_g2_tv4 tại localhost:5432, hash dump khớp, 5 bảng và SELECT 3 KPI đúng.
- Phạm vi: Đã mở và xem ba ảnh Windows, đối chiếu hash dump hiện có. Đây là review bằng chứng đã bàn giao, không phải TV5 vừa điều khiển Windows, và không nghiệm thu SQL–DAX.
- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.
- Sản phẩm: `diagrams/06_architecture_components.drawio`, `docs/06_environment_setup.md`, `handoff/TV3_G2/README.md`
- Bằng chứng: `docs/11_mvp_k01_result.md`, `evidence/TV4_week2/01_checksum_restore.png`, `evidence/TV4_week2/02_row_counts.png`, `evidence/TV4_week2/03_sql_kpi.png`, `reports/TV5_upstream_week1_review.md`

### L3-04 — Phản biện PK/FK và ERD TV2

- Tiêu chuẩn: Biên bản theo từng quan hệ, phiên bản đầu vào rõ, phân biệt khóa kỹ thuật với business lookup; không áp FK chưa xác minh.
- Kết quả: **ĐẠT**. Bản G2 ngày 21/11 đã có đầu vào TV2 và trạng thái từng quan hệ. Hai bộ thống kê khóa mẫu đã được TV5 tính lại khớp. DDL không áp FK nghiệp vụ ref chưa xác minh.
- Phạm vi: Reviewer phối hợp theo kế hoạch thực thi, không đổi cột phân công J. Không nâng PARTIAL/UNSUPPORTED hay tự nhận toàn bộ C04.
- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.
- Sản phẩm: `docs/TV3_week1_erd_review.md`, `docs/04_relationship_audit.csv`
- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/database_replay_checks.csv`, `evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv`, `reports/TV5_upstream_week1_review.md`

## Tái lập

`tests/tv5_upstream_week1_review.py source` chạy source scan trong shadow workspace. `database --config <QA config>` cần cụm PostgreSQL riêng có database workforce_dw. Không dùng configs/.env hay database vận hành của nhóm cho replay.
Sau chạy, `tests/build_tv5_upstream_week1_report.py` tổng hợp kết quả và chặn nếu có lỗi khác chưa xử lý. `--reuse-source-replay` chỉ kiểm lại tài liệu bằng source replay mới của chính đợt này, không tự tạo kết quả source PASS.
