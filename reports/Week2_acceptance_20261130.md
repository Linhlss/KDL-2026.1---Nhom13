# Nghiệm thu các task tuần 2 ngày 30/11/2026

TV1 yêu cầu đưa các kết quả đã kiểm trên bản riêng lên repo. Người thực hiện và review: **Codex theo ủy quyền TV1**. Giữ người review được phân công ở cột J; không ghi thay chữ ký TV3/TV4/TV5.

**Kết quả: 30/92 task DONE/PASS; tuần 1: 20/21, tuần 2: 10/22.** Public Power BI vẫn hoãn. Các kết quả dưới đây dựa trên lượt kiểm đã thực hiện với baseline `ad9595c`, không phải một lần nạp lại raw toàn bộ trong phiên xuất bản.

## Các phần đã chốt

| Task | Sản phẩm | Tracker | Issue |
|---|---|---|---|
| L1-08 | [Định nghĩa KPI K01–K10 v1](../docs/02_kpi_dictionary.csv) | DONE/PASS | — |
| L2-06 | [Audit quan hệ trên bốn kỳ](../docs/04_relationship_audit.csv) | DONE/PASS | #16 |
| L2-08 | [ERD nguồn v1](../diagrams/04_relational_source_erd.drawio) | DONE/PASS | #18 (gộp) |
| L2-09 | [Source-to-target mapping v1](../docs/04_source_to_target_mapping.csv) | DONE/PASS | #18 (gộp) |
| L2-10 | [EDA và notebook](../notebooks/01_eda.ipynb) | DONE/PASS | #20 |
| L3-05 | [DDL Staging/ODS và metadata](../sql/00_raw_ref_ods_ddl.sql) | DONE/PASS | #25 |
| L3-06 | [J00/J01 nạp nguồn và log](../etl/g2_pipeline.py) | DONE/PASS | #26 |
| L3-07 | [DDL ba Fact, Dimension và Mart](../sql/03_dw_ddl.sql) | DONE/PASS | #28 |
| L3-08 | [MVP ba nguồn đến Mart và gói bàn giao](../handoff/TV3_G2/README.md) | DONE/PASS | #29 (còn xác nhận riêng) |
| L3-09 | [Bộ sơ đồ kiến trúc, ETL, DW vật lý](../diagrams/09_dw_physical_overall.drawio) | DONE/PASS | #30 |

## Trạng thái issue và điều kiện còn mở

- Đóng #16, #20, #25, #26, #28, #30 theo đúng phạm vi kỹ thuật đã nhận. #28 có grain/Unknown/time role do TV4 xác nhận ở #32, PK/FK có kiểm độc lập và bộ sơ đồ L3-09 đã đồng bộ.
- #18 giữ REVIEW: ERD L2-08 và mapping L2-09 đã đạt; còn xác nhận TV3/TV4 nhận **phiên bản mapping v1 mới**. Không ký nhận thay các thành viên.
- #29 giữ REVIEW: backend MVP L3-08 đã đạt và dump được restore/đối soát độc lập; issue có thêm điều kiện TV5 tự chạy KPI và nhận bàn giao. Chưa có bằng chứng cá nhân cho điều kiện đó; L5-06 vẫn TODO.
- #33 giữ REVIEW: L4-05 cần sửa mô tả tháng/lookup_state; L4-06 cần file PBIX đúng phiên bản để mở, refresh và kiểm slicer/DAX độc lập. Ảnh thật đã có và số ảnh khớp SQL, không kết luận TV4 chưa chạy.
- #17/#19/#27/#37–#39/#63/#64 và các task tuần sau giữ điều kiện nghiệm thu riêng. EDA được nhận không tự hoàn thành slide L2-11, quy tắc chất lượng khác hoặc QA của TV5.

## Bằng chứng theo task

<a id="l1-08"></a>

### L1-08 — Định nghĩa KPI K01–K10 v1

**DONE/PASS.** Chốt 10 KPI; K10 có eligibility, VERIFIED/COMPLETE, BLANK/0, đơn vị và SQL đối chiếu; K05/K09 chưa bật. Chín ca biên K10 và số nguồn/SQL đạt.

[Sản phẩm](../docs/02_kpi_dictionary.csv) · [Kết quả và log kiểm](../evidence/TV1_week2/completion_20261130/completion_checks.json)

<a id="l2-06"></a>

### L2-06 — Audit quan hệ trên bốn kỳ

**DONE/PASS.** Đọc lại 12 Parquet, kiểm metadata và SHA-256: 301.504.795 byte, 9.181.290 dòng. Tái tạo 140 dòng audit, so 3.780 ô và không có sai biệt. Truy vấn độc lập 104 phạm vi file/quan hệ khớp các số NULL/empty/REDACTED, distinct và code→label. Có script DuckDB tái chạy được; bộ kiểm reference/duplicate/orphan/K10, 24 ca lineage và ca J02 tám dòng đạt.

[Sản phẩm](../docs/04_relationship_audit.csv) · [Kết quả và log kiểm](../evidence/TV1_week2/review_20261130/review_results.json)

<a id="l2-08"></a>

### L2-08 — ERD nguồn v1

**DONE/PASS.** Trang ERD v1 dùng đúng tên ba bảng ODS của DDL main; source_file có PK file_id/UQ sha256, mỗi ODS dùng PK (file_id, source_row_ordinal) và FK file_id→source_file. Ba quan hệ file–ODS ghi cardinality 1:N. Nét đứt thể hiện lookup ứng viên PARTIAL, không trình bày như FK đã xác minh. Đã mở ảnh SVG render, đọc draw.io và đối chiếu ràng buộc trong PostgreSQL tạo từ DDL main.

[Sản phẩm](../diagrams/04_relational_source_erd.drawio) · [Kết quả và log kiểm](../evidence/TV1_week2/review_20261130/review_results.json)

<a id="l2-09"></a>

### L2-09 — Source-to-target mapping v1

**DONE/PASS.** Đồng bộ 228 dòng mapping và generator; sửa 32 dòng Dimension theo READY/benign REVIEW; đủ 50 cột DW, 127 SQL và 100 kiểm lookup đạt.

[Sản phẩm](../docs/04_source_to_target_mapping.csv) · [Kết quả và log kiểm](../evidence/TV1_week2/completion_20261130/completion_checks.json)

<a id="l2-10"></a>

### L2-10 — EDA và notebook

**DONE/PASS.** Chạy nguyên hai ô code của notebook trên bản sao cô lập với đủ 12 Parquet thật. Giữ output thực trong notebook bằng chứng. Sáu CSV báo cáo tái tạo khớp, ba SVG đã render; tính độc lập E và đóng góp χ² ở cả 242 ô của hai bảng chéo, đối chiếu trực tiếp ô VA × 0301 từ raw. Bảy chiều DQ, Pareto toàn agency, histogram, MoM và hạn chế suy luận có đủ.

[Sản phẩm](../notebooks/01_eda.ipynb) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)

<a id="l3-05"></a>

### L3-05 — DDL Staging/ODS và metadata

**DONE/PASS.** Bộ source/model/replay/coverage khởi tạo được DDL trong DB sạch và tự xóa DB thử. Đủ bảy schema, ba Staging/ODS, source_file, load_run và dq_issue. PK file_id/ordinal và FK được PostgreSQL xác thực; không có employee_id giả. Ca thiếu file/checksum/COPY lỗi ghi FAIL và giữ dữ liệu hợp lệ. Tách Staging raw và ODS typed/DQ được mô tả trong runbook.

[Sản phẩm](../sql/00_raw_ref_ods_ddl.sql) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)

<a id="l3-06"></a>

### L3-06 — J00/J01 nạp nguồn và log

**DONE/PASS.** Entrypoint g2_pipeline gộp các job thay cho các tên module dự kiến; không cần tạo script rỗng. Đọc ba file 04, SHA-256 khớp inventory và source_file active/LOADED. Source/Staging/ODS/Fact giữ 2.271.969, 7.153 và 24.088 dòng, PK và ordinal 1..N; so thêm 30 dòng đầu/cuối. Bộ kiểm xác nhận chạy lại không trùng, thiếu file/checksum/schema/version sai hoặc COPY lỗi có audit và rollback. Log thật có expected/actual/status theo job/file.

[Sản phẩm](../etl/g2_pipeline.py) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)

<a id="l3-07"></a>

### L3-07 — DDL ba Fact, Dimension và Mart

**DONE/PASS.** Nhận riêng phần DDL ba Fact, ba Dimension month/agency/action category và hai Mart nền (cùng hai Mart bổ sung hiện có). TV4 đã xác nhận grain một dòng nguồn, key 0 và ba vai trò tháng ở bình luận #32; phần hierarchy chưa có căn cứ không được thêm. Kiểm PK/FK, natural keys, lineage/time roles, Unknown, rerun và category/K10 bằng regression đạt; không nối Fact–Fact. L4-04 catalog/SCD, L4-05 logic và L3-09 bộ sơ đồ vẫn riêng.

[Sản phẩm](../sql/03_dw_ddl.sql) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)

<a id="l3-08"></a>

### L3-08 — MVP ba nguồn đến Mart và gói bàn giao

**DONE/PASS.** Đối chiếu raw với DB dự án ở transaction READ ONLY trên đủ 2.303.210 dòng tháng 04 qua các tầng; so PK/FK, count, pay states, mã có số 0 đầu và report/effective month. Restore độc lập đúng dump G2 837729… vào DB tạm đạt, SQL toàn kỳ/Unknown/AF khớp ảnh TV4. Có dump/hash, hướng dẫn Windows và truy vấn cho TV4. Đây là review đầu ra backend và bản restore, không phải lượt nạp raw mới hoặc nghiệm thu DAX/G2 toàn nhóm.

[Sản phẩm](../handoff/TV3_G2/README.md) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)

<a id="l3-09"></a>

### L3-09 — Bộ sơ đồ kiến trúc, ETL, DW vật lý

**DONE/PASS.** PNG 5200 × 5440 khớp draw.io G3 và SQL: 3 Fact, 3 Dimension, 4 Mart; 22 bảng, 50 cột DW/38 cột Mart, 21 PK/33 FK. Nhúng XML có SHA-256 trùng; không cắt bảng/chữ. Hai sơ đồ G2 giữ đúng phạm vi lịch sử.

[Sản phẩm](../diagrams/09_dw_physical_overall.drawio) · [Kết quả và log kiểm](../evidence/TV3_week2/L3_09_review_20261130/L3_09_acceptance.json)

<a id="l4-05"></a>

### L4-05 — Mô hình logic DW

**REVIEW/FAIL.** Đúng ba grain, khóa kỹ thuật, Dim dùng chung và không có cạnh Fact–Fact. Chưa nhận bản sơ đồ hiện hành vì mô tả effective_month là inactive/USERELATIONSHIP trong DW, trong khi FK PostgreSQL không có active/inactive và PBI hiện dùng Mart chưa chứa effective month. Hộp Fact event ghi lookup_state chung thay vì hai trường vật lý agency_lookup_state/category_lookup_state; cần sửa hoặc chú giải rõ. Không yêu cầu hoàn tất các chiều đã hoãn để sửa hai điểm này.

[Sản phẩm](../diagrams/09_dw_logical.drawio) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)

<a id="l4-06"></a>

### L4-06 — PBIX MVP và SQL–DAX

**REVIEW/FAIL.** Đã mở ảnh Power BI thật total/AF; số hiển thị khớp SQL độc lập sau restore cùng dump G2. DAX SUM được nêu trong hồ sơ. PR48 nói rõ PBIX giữ ngoài repo; workspace không có PBIX/PBIP/PBIT hoặc link tải trong PR/#33. Chưa thể mở file bàn giao, refresh/thay đổi-reset slicer và kiểm thực thi DAX độc lập. FAIL ở điều kiện bàn giao/nghiệm thu, không kết luận dashboard chưa từng chạy. TV4 gửi đúng PBIX kèm hash/phiên bản qua kênh riêng; public vẫn hoãn.

[Sản phẩm](../docs/11_mvp_k01_result.md) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)

## Cách đọc bằng chứng

[Kiểm ban đầu](../evidence/TV1_week2/review_20261130/README.md) → [hoàn thiện KPI/mapping](../evidence/TV1_week2/completion_20261130/README.md) → [kiểm các task tuần 2 còn lại](../evidence/TV1_week2/remaining_review_20261130/README.md) → [hoàn thiện sơ đồ L3-09](../evidence/TV3_week2/L3_09_review_20261130/README.md). Các log có dòng “repo giữ nguyên” mô tả trạng thái tại lượt kiểm riêng trước khi được TV1 cho phép xuất bản.

Đã phân biệt metadata/raw, database chỉ đọc, restore dump, dữ liệu thử và kiểm SQL; không dùng các bước đó để tuyên bố đã thực thi DAX. Các script bên trong bằng chứng là bản lưu của lượt chạy; lệnh triển khai hiện hành lấy từ runbook repo.

Số tháng 04/2025: headcount **2.271.969**, thay đổi tháng trước **−17.223**; Accessions **7.153**, Separations **24.088**, Event Difference **−16.935**. Hai chênh lệch là hai phép đo khác nhau.

Google Sheets và website đang xuất bản chưa được cập nhật trong lần đưa kết quả lên repo. Bản snapshot dashboard trong repo đọc tracker mới. Công bố Power BI vẫn hoãn.

## Đã đọc lại trên GitHub

Main đã nhận commit `a511774`; 138 blob đã cập nhật và workbook tải lại từ GitHub khớp hoàn toàn với bản đã kiểm. #16/#20/#25/#26/#28/#30 đã CLOSED với nhãn DONE; #18/#29/#33 vẫn OPEN/REVIEW. Các issue tuần 1 đã đóng được đồng bộ nhãn DONE. [Kết quả đọc lại](../evidence/TV1_week2/publication_20261130/github_readback.json) · [Trạng thái issue sau cập nhật](../evidence/TV1_week2/publication_20261130/github_issue_sync.json).
