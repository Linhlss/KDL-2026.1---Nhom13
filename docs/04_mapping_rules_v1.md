# Quy tắc mapping v1 — L2-09

**Ngày:** 30/11/2026. Bản riêng hoàn thiện qua Codex theo yêu cầu TV1; đối chiếu ETL/DDL tại main `ad9595c965cf`. Dùng cùng [228 dòng mapping](04_source_to_target_mapping.csv), [generator đã cập nhật](../evidence/TV2_week2/source_mapping.py) và [KPI v1](02_kpi_dictionary.csv). Không ghi thay xác nhận cá nhân TV2/TV3/TV4/TV5; chưa cập nhật repo.

## 1. Nguồn đi đến đâu?

| Đầu vào | Đầu ra và điều kiện |
|---|---|
| File/hash/manifest | `raw_meta.source_file`; report_month do nhóm xác định từ kỳ file, không lấy tháng hiệu lực ghi đè |
| Mỗi dòng Parquet | Một dòng ODS và một dòng Fact, truy vết bằng `(file_id, source_row_ordinal)`; giữ các cột raw dạng text |
| Employment.snapshot_yyyymm | `fact_employment_snapshot.snapshot_month_key`; dùng cho K01–K05/K09 |
| Hai event.report_month | `fact_accessions/fact_separations.report_month_key`; mặc định K06–K08 |
| personnel_action_effective_date_yyyymm | Khóa tháng hiệu lực riêng; giữ cả tháng ngoài kỳ file, không loại hành động lệch kỳ |
| count | ODS count_value, Fact count_value; chỉ xuất khi mọi dòng hợp lệ bằng 1 trong baseline |
| Mã Agency/Category và lookup | Dimension và khóa Fact theo quy tắc dưới; giữ mã gốc, trạng thái lookup và key 0 cho dòng không tra được |
| Audit chính thức | K10 theo file/trường, độc lập với việc nhận nhãn vào Dimension |

Mapping bao phủ toàn bộ 50 cột vật lý của ba Fact và ba Dimension đang dùng. Các trường raw ngoài phạm vi mô hình này vẫn được giữ ở ODS theo DDL/loader; không gọi các chiều nghề/địa điểm/cấp bậc chưa triển khai là đã có. Không nối Fact–Fact và không tạo employee_id.

## 2. Quy tắc chọn một nhãn để nạp Dimension

Khóa quan sát là `(relation, report_month, code)`. **Đếm tất cả dòng theo khóa trước khi lọc trạng thái**; có nhiều dòng vẫn là mơ hồ, kể cả chỉ một dòng READY.

| Trường hợp | Được dùng nhãn? | Nhãn lưu | verification_status của Dim |
|---|---|---|---|
| Đúng một dòng READY, code và label không thiếu/rỗng | Có | `ref.derived_lookup.label` | PARTIAL |
| Đúng một dòng REVIEW, có kết quả review trong năm nhóm hợp lệ, nhãn đề xuất không thiếu/rỗng | Có | `ref.label_review.proposed_display_label` | REVIEWED_TV2 |
| HOLD_ORG_SCOPE, chưa review hoặc loại review khác năm nhóm dưới | Không | Dòng nguồn vào Unknown key 0 | Không tạo nhãn đã duyệt |
| Trùng khóa, code NULL/rỗng/REDACTED, label NULL/rỗng | Không | Dòng nguồn vào Unknown key 0 | Không tự bịa tên |

Năm kết quả review hợp lệ: `ABBREVIATION`, `FORMATTING`, `TEXT_VARIANT`, `DOCUMENTED_RENAME`, `APOSTROPHE_REPAIR`. Đây là cùng phạm vi nghiệp vụ với `BENIGN_REVIEW` của ETL đã tích hợp, không mở rộng sang trường hợp tổ chức chưa rõ.

Review nối đúng ba thành phần khóa. Provenance vẫn từ `ref.derived_lookup.provenance` ở cả hai nhánh được nhận. Với Category, đổi relation thành đúng family Accessions/Separations và giữ UNIQUE `(month_key, family, category_code)`; Agency giữ UNIQUE `(month_key, agency_code)`.

`btrim`/so REDACTED không phân biệt hoa thường chỉ dùng để **phân loại thiếu**. Tra khóa vẫn so mã nguyên văn: `001` khác ` 001 `; không bỏ số 0 đầu hay tự sửa mã. Một nhãn chữ `REDACTED` không tự tạo nhãn hiển thị hợp lệ cho code đã bị che; code bị che luôn thuộc trạng thái riêng.

## 3. Fact và trường hợp không tra được

| Raw code / kết quả lookup | lookup_state của Fact | Khóa Dim |
|---|---|---|
| NULL | NULL | 0 |
| Rỗng hoặc chỉ khoảng trắng | EMPTY | 0 |
| REDACTED, kể cả khác hoa/thường/khoảng trắng | REDACTED | 0 |
| Có mã nhưng không đủ điều kiện lookup | UNKNOWN | 0 |
| Nhánh READY hoặc benign REVIEW được nhận | MATCHED_DERIVED | Khóa tra được |

Không tạo trạng thái Fact mới cho REVIEWED_TV2; thông tin review nằm ở Dimension. Mọi dòng nguồn, count_value và ordinal vẫn được giữ. Không xóa dòng vì nhãn thiếu và không làm nhân dòng bằng JOIN lookup trùng.

## 4. K10 tách khỏi quy tắc nhãn

Nguồn K10 chính thức đi từ audit của TV2, khóa bằng family/report_month/file/hash/lookup_field. Mẫu số là số dòng có mã PRESENT; tử số chỉ khớp duy nhất tham chiếu chính thức đúng kỳ. `VERIFIED + COMPLETE + eligible>0` mới được công bố tỷ lệ; các trường hợp khác để BLANK. Chi tiết mẫu số, bộ lọc và đơn vị ở [KPI v1](02_kpi_draft_notes.md#3-k10-mẫu-số-và-tử-số-phải-đọc-được).

`REVIEWED_TV2` cho phép dùng nhãn đã duyệt trong phân tích, **không đồng nghĩa** tham chiếu chính thức VERIFIED và không thay `official_matched_rows` bằng `dw_matched_rows`. Trong baseline kiểm trước đó, 28 dòng Agency có nhãn REVIEWED_TV2 nhưng K10 vẫn chỉ có hai phép VERIFIED/COMPLETE tháng 03.

## 5. Kiểm và tái tạo

- Generator và CSV phải cho kết quả giống nhau từng ô. Giữ nguyên 228 dòng và các đích hiện có; các dòng status PARTIAL phản ánh giới hạn danh mục nghiệp vụ, không phải task chưa review.
- Các truy vấn validation_sql phải lập kế hoạch trên DDL main, bao phủ 50/50 cột DW và không trỏ tới cột/bảng giả.
- Bộ kiểm riêng dùng dữ liệu thử trong PostgreSQL tạm: đủ năm benign class, HOLD, unreviewed, duplicate trước lọc, nhãn NULL/rỗng, giữ raw code/số 0 đầu, không mất/nhân dòng, chạy lại giữ khóa/tổng, phân biệt report/effective month và các biên K10.
- Số tháng 04 đọc từ raw và Mart phải giữ: 2.271.969 nhân sự, 7.153/24.088 lượt. Những kiểm này không thay nghiệm thu DAX, PBIX hay việc xác nhận nhận bàn giao của từng thành viên.

Generator và dictionary đầu vào đã được đưa lên repo. Chạy `python evidence/TV2_week2/source_mapping.py` từ checkout để tái tạo CSV; kết quả kiểm và các ca biên nằm trong [hồ sơ nghiệm thu](../reports/Week2_acceptance_20261130.md#l2-09).
