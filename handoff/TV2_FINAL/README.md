# Bàn giao C03–C05 của TV2

Gửi TV1 để ghép phần nguồn, ERD và EDA vào bài bảo vệ. Bộ bàn giao dùng các sản phẩm đã được nghiệm thu trên `main`, đối chiếu tại commit `27d94e7`. [Bộ PowerPoint 9 slide](../../reports/TV2_l2_16_C03_C05.pptx) · [Biên bản nghiệm thu](../../reports/PR66_review_20261202.md)

| Mục | Nội dung đưa vào bài | Tài liệu và nguồn trích dẫn |
| --- | --- | --- |
| C03 · Nguồn dữ liệu | 12 Parquet OPM/EHRI tháng 03–06/2025. Employment v4 có 9.057.997 bản ghi snapshot, Accessions v5 có 30.782 lượt và Separations v5 có 92.511 lượt. Tổng 9.181.290 bản ghi qua bốn kỳ. | [Inventory và checksum](../../docs/03_source_inventory.csv) · [Taxonomy](../../docs/03_taxonomy.md) · [Luồng công bố](../../diagrams/03_opm_source_flow.drawio) · [Từ điển trường](../../docs/03_data_dictionary.csv) · [Nguồn OPM và danh mục tham chiếu](../../data/reference/README.md) |
| C04 · ERD và mapping | ERD mô hình hóa lại nguồn công bố. Khóa kỹ thuật `(file_id, source_row_ordinal)` truy một dòng từ ODS sang Fact. Employment dùng tháng snapshot. Accessions/Separations dùng tháng báo cáo theo file cho K06/K07 và lưu riêng tháng hiệu lực. | [ERD nguồn v1](../../diagrams/04_relational_source_erd.drawio) · [Quy tắc mapping v1](../../docs/04_mapping_rules_v1.md) · [Audit quan hệ](../../docs/04_relationship_audit.csv) · [Manifest codebook](../../data/reference/verified_codebook_manifest.csv) |
| C05 · Chất lượng và EDA | Trong Employment 04/2025, 24/120 Agency chiếm 97,89% số bản ghi. Bảng chéo Agency × mã nghề có 2.271.969 dòng đủ điều kiện và Cramér’s V = 0,247801. Hai họ sự kiện có 593 lượt lệch kỳ được giữ trong dữ liệu. | [Nội dung EDA và ba tình huống demo](../../reports/TV2_l2_15_nguon_erd_eda.md) · [Notebook đã chạy](../../notebooks/01_eda.ipynb) · [Ví dụ công thức](../../reports/05_categorical_method_example.md) · [Bảng trước–sau ETL](../../reports/TV2_l2_13_etl_quality.md) |

## Công thức và lưu ý khi trình bày

- **Bảng chéo.** Tần số kỳ vọng `Eij = tổng hàng i × tổng cột j / N`. Tính `χ² = Σ (Oij − Eij)² / Eij` và `V = √[χ² / (N × min(r − 1, c − 1))]`, với `r` hàng và `c` cột. Ví dụ Agency × mã nghề dùng 10 nhóm lớn nhất trên mỗi trục và gom các mã còn lại vào Other. Bảng 11 × 11 có 0 ô kỳ vọng dưới 5. [Bảng chéo](../../reports/05_crosstab_agency_occupation.csv) · [Ví dụ tính tay và giải thích Pearson](../../reports/05_categorical_method_example.md)
- **Tháng và đơn vị.** K01 là số bản ghi của một snapshot. K06/K07 là số lượt theo tháng báo cáo. Dữ liệu thiếu mã nhân viên để nối lịch sử cá nhân. Bốn kỳ hỗ trợ mô tả biến động ngắn hạn, còn kết luận về mùa vụ hoặc nguyên nhân cần thêm dữ liệu. [Từ điển KPI](../../docs/02_kpi_dictionary.csv) · [Đối soát nguồn–Mart](../../reports/TV2_l2_14_source_mart.md)
- **Codebook.** Tách số khớp lookup vận hành khỏi độ phủ danh mục chính thức. K10 chỉ hiển thị khi danh mục đủ theo kỳ, audit đạt `VERIFIED/COMPLETE` và mẫu số lớn hơn 0. Các miền lịch sử thiếu bằng chứng tiếp tục ghi `PARTIAL`. [Phụ lục nguồn](../../reports/TV2_l2_16_appendix_nguon.md) · [Quyết định phạm vi Dimension](../../docs/08_dimension_policy.md)

## Hỏi–đáp khi bảo vệ G5

### 1. Nhóm đã xác minh codebook đến đâu? (slide 5)

> Dạ, nhóm kiểm mã theo từng trường và kỳ để biết danh mục OPM có đầy đủ và còn hiệu lực hay không. Tháng 03/2025, mã Agency Subelement đạt kiểm tra ở hai file Employment và Separations. Với mã Agency cấp cao, mã nghề và Duty Station, phạm vi lịch sử 03–06/2025 vẫn ở mức PARTIAL. Nhóm giữ bản ghi và mã gốc. Nếu mã có mặt nhưng không tra được một nhãn đủ điều kiện, bản ghi vào nhóm Unknown trong kho dữ liệu. Báo cáo chất lượng vẫn đếm riêng mã NULL, rỗng và REDACTED.

**Nếu thầy hỏi vì sao đã tra được nhãn mà K10 vẫn trống**, giải thích rằng K10 dùng số dòng khớp đúng một khóa tham chiếu chính thức còn hiệu lực chia cho số dòng đủ điều kiện trong từng file và trường kiểm. Mọi thành phần của khóa phải có giá trị, còn ký tự sau khi bỏ khoảng trắng đầu cuối và khác `REDACTED`. Chỉ công bố tỷ lệ khi audit đạt `VERIFIED`, danh mục đủ phạm vi `COMPLETE` và mẫu số lớn hơn 0. Ví dụ tháng 04/2025, K10 chính thức để trống. [Audit từng file](../../docs/04_relationship_audit.csv) · [Quy tắc lookup](../../docs/04_mapping_rules_v1.md) · [Định nghĩa K10](../../docs/02_kpi_dictionary.csv)

### 2. Cramér’s V = 0,247801 tính thế nào và nói được gì? (slide 8–9)

> Dạ, nhóm dùng 2.271.969 bản ghi Employment tháng 04/2025. Mỗi trục giữ 10 nhóm phổ biến nhất và gom các nhóm còn lại vào Other, tạo bảng 11 × 11. Nhóm dùng tổng hàng và tổng cột để tính số kỳ vọng khi hai biến độc lập. Nhóm tính χ² từ chênh lệch giữa số quan sát và số kỳ vọng ở 121 ô. Sau đó nhóm tính Cramér’s V = 0,247801 để mô tả mức liên hệ giữa cơ quan và mã nghề trong snapshot này. Giá trị V phụ thuộc vào cách gom nhóm.

**Nếu thầy yêu cầu tính một ô**, chỉ ô `VA × 0301` trên slide 9. Quan sát là **9.765**. Số kỳ vọng là `471.620 × 109.661 / 2.271.969 ≈ 22.763,656`. Đóng góp của ô là `(9.765 − 22.763,656)² / 22.763,656 ≈ 7.422,580`. Cộng 121 ô được `χ² ≈ 1.395.108,203`, rồi tính `V = √[χ² / (2.271.969 × 10)]`. Có **0/121 ô** có số kỳ vọng dưới 5.

**Nếu thầy hỏi vì sao dùng Cramér’s V**, giải thích mã Agency và mã nghề là nhãn phân loại. Việc đổi các số gán cho nhãn có thể làm Pearson thay đổi dù cách phân nhóm vẫn giữ nguyên. [Notebook EDA](../../notebooks/01_eda.ipynb) · [Bảng chéo và ví dụ tính](../../reports/05_categorical_method_example.md)

### 3. Vì sao bốn kỳ chưa đủ kết luận mùa vụ? (slide 7)

> Dạ, dữ liệu chỉ có bốn snapshot liên tiếp từ tháng 03 đến 06/2025, tương ứng ba lần so sánh với tháng liền trước. Số bản ghi Employment giảm qua ba lần so sánh, từ 2.289.192 tháng 03 xuống 2.241.780 tháng 06. Nhóm dùng số liệu này để mô tả biến động ngắn hạn. Muốn biết mức giảm có lặp lại theo mùa, cần quan sát cùng các tháng qua nhiều năm với cùng định nghĩa chỉ số và phạm vi dữ liệu.

**Nếu thầy hỏi tại sao số lượt vào/ra có thể lệch với biến động headcount**, giải thích K01 đếm bản ghi trong một snapshot Employment. K06 và K07 đếm lượt Accessions và Separations theo tháng báo cáo của file. Nhóm giữ riêng tháng hiệu lực và giữ đủ **593 lượt lệch kỳ** để giải thích chênh lệch bộ lọc. [Bảng số theo tháng](../../reports/05_monthly_records.csv) · [Đối soát nguồn–Mart](../../reports/TV2_l2_14_source_mart.md)

Khi tập với TV1, trả lời mỗi câu chính trong khoảng 30–45 giây. TV1 có thể chọn một câu hỏi phụ để TV2 giải thích ngay trên slide tương ứng.

## Mapping v1 gửi TV3 và TV4

Dùng bản tại commit `a511774`, đã được nghiệm thu ở #18. CSV, quy tắc mapping và ERD tại commit này trùng nội dung với các tệp tương ứng trên `main` tại `27d94e7`. [CSV mapping v1](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/a51177452aac0db9ecc735723b681446aacaa49e/docs/04_source_to_target_mapping.csv) · [Quy tắc mapping](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/a51177452aac0db9ecc735723b681446aacaa49e/docs/04_mapping_rules_v1.md) · [ERD v1](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/a51177452aac0db9ecc735723b681446aacaa49e/diagrams/04_relational_source_erd.drawio)

| Người nhận | Nội dung xác nhận trên issue #18 |
| --- | --- |
| TV3 | Đã nhận mapping v1 tại `a511774` và đối chiếu tên bảng, tên cột với DDL đang dùng. Ghi chỗ lệch nếu có. |
| TV4 | Đã nhận cùng commit và đối chiếu vai trò tháng, KPI và bộ lọc với dashboard. Ghi chỗ lệch nếu có. |

TV1 dùng gói này để ghép bài. TV3 và TV4 ghi xác nhận của mình tại [issue #18](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/18). Lượt chạy K01 trực tiếp trên bản Power BI dùng để bảo vệ thuộc [L2-18, PR #69](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/69). Theo dõi bàn giao chung tại [checklist #73](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/73).
