# Từ điển KPI v1 — nghĩa nghiệp vụ và quy tắc sử dụng

**Phiên bản:** v1, 30/11/2026. Bản riêng được hoàn thiện và kiểm qua Codex theo yêu cầu TV1, đối chiếu main `ad9595c965cf`. Tên file và hai header `definition_draft`, `filter_rule_draft` được giữ để tương thích; nội dung của bản v1 là định nghĩa hiện hành trong gói riêng này. Không ghi thay xác nhận cá nhân của TV4.

Đọc [bảng K01–K10](02_kpi_dictionary.csv). Đây là sản phẩm L1-08 về **nghĩa KPI**. Việc nghiệm thu DAX, PBIX, mô hình cuối và ba dashboard chạy thật thuộc các task riêng. Repo chưa được thay đổi.

## 1. Một dòng dữ liệu và thời gian đo

- Một dòng Employment là một bản ghi trong một snapshot; không có khóa nhân viên để nối lịch sử cá nhân. K01 đếm trong **một kỳ**, biểu đồ nhiều kỳ tính từng kỳ riêng.
- Đối chiếu trực tiếp 12 Parquet trước đó cho thấy 9.181.290 dòng đều có `count="1"`. ODS giữ cột gốc, ép sang `count_value`; ETL chặn xuất Fact nếu còn dòng có count_value khác 1 hoặc không hợp lệ. Tổng số dòng và SUM(count_value) phải khớp.
- `snapshot_yyyymm` là cột raw của Employment. `personnel_action_effective_date_yyyymm` là cột raw của hai họ hành động.
- `report_month` do nhóm lấy từ tên file/manifest, không phải cột raw. Giữ report, snapshot và effective month thành ba vai trò riêng.
- D1/D3 mặc định tháng snapshot; D2 mặc định tháng báo cáo. Tháng hiệu lực ngoài bốn kỳ vẫn được giữ trong DW. Mart đang dùng cho Power BI chưa có bộ lọc tháng hiệu lực.

## 2. Công thức, bộ lọc và dữ liệu thiếu

| KPI | Quy tắc đã chốt | Trạng thái sử dụng |
|---|---|---|
| K01 | SUM(headcount) trong đúng một snapshot. Card không chọn đúng một tháng hoặc kỳ không có nguồn: BLANK | Có SQL, chờ review BI riêng |
| K02/K03 | Hiệu hai tháng **lịch liền nhau**, cùng agency_code và phạm vi nền; K03 chia headcount kỳ trước. Không nối hai tháng bằng agency_key riêng tháng | Có SQL; thiếu kỳ trước hoặc mẫu số 0: BLANK |
| K04 | HC cơ quan / HC mọi cơ quan; mẫu số bỏ lọc mã/nhãn/khóa cơ quan, giữ snapshot và các lọc nền khác; giữ Unknown | Có SQL |
| K05 | Tỷ trọng theo đúng chiều nhóm; giữ Unknown và không đổi sang tỷ trọng cơ quan | Chưa bật: chưa có các Dim/Mart nghề, địa điểm, pay plan + grade đã chốt |
| K06/K07 | Đếm lượt theo report_month. Nếu lọc category phải dùng category Mart, đúng family; category không tự lọc được flows Mart không có category_key | Có SQL; thiếu file nguồn: BLANK. Nguồn có và phạm vi lọc được xác minh nhưng không có lượt: 0 |
| K08 | K06 − K07 cùng kỳ/phạm vi, tổng hợp từng nguồn trước khi lấy hiệu | Không phải thay đổi headcount; một nguồn chưa có thì BLANK |
| K09 | Đóng góp = HC nhóm kỳ này − kỳ trước, chỉ từ Employment | Tạm ẩn đến khi xử lý nhóm vắng kỳ/Unknown và đối soát tổng đóng góp bằng K02 |
| K10 | Khớp duy nhất tham chiếu chính thức / eligible; chỉ hiện khi VERIFIED + COMPLETE + eligible > 0 | Backend có; không dùng tỷ lệ lookup DW để thay |

K05/K09 đã có định nghĩa nhưng chưa được coi là tính năng triển khai. Chưa bật hai KPI này không ngăn chốt tài liệu L1-08. Các slicer chưa có chiều phục vụ không được thêm vào giao diện như tính năng đã chạy.

## 3. K10: mẫu số và tử số phải đọc được

Ví dụ một phép kiểm là **file Employment tháng 03 × agency_subelement_code**, không phải gộp mọi trường hay mọi file thành một tỷ lệ.

1. **Mẫu số `eligible_rows`:** số dòng raw có toàn bộ thành phần khóa khác NULL, bỏ khoảng trắng hai đầu không rỗng và không phải REDACTED khi so không phân biệt hoa thường. Giữ số NULL/empty/REDACTED riêng. Không sửa giá trị mã gốc trước khi tra.
2. **Tử số `official_matched_rows`:** trong các dòng mẫu số, số dòng khớp đúng **một** khóa tham chiếu chính thức áp dụng đúng thời kỳ. Phải có provenance, phạm vi, ngày hiệu lực và kiểm khóa trùng của tham chiếu.
3. **Điều kiện công bố:** `lookup_status=VERIFIED`, `reference_coverage=COMPLETE`, mẫu số > 0. PARTIAL vẫn có thể lưu số matched khi reference COMPLETE, nhưng tỷ lệ công bố vẫn để trống.
4. **Đơn vị:** SQL/DAX K10 là tỷ lệ 0..1 và định dạng %. `audit.fk_lookup_coverage.coverage_pct` và `mart.dq_coverage_monthly.official_coverage_pct` lưu 0..100; chia 100 nếu dùng trực tiếp cho measure dạng tỷ lệ, tránh nhân phần trăm hai lần.
5. **Không có kết quả:** eligible=0, PARTIAL/UNSUPPORTED hoặc SAMPLE/NOT_CHECKED → BLANK. File inactive, chưa LOADED hoặc hash không khớp không hiện trong view. Tử số thật bằng 0 và đủ điều kiện công bố → 0%, khác với BLANK.
6. **Bộ lọc:** chỉ month/family/lookup_field; Mart này không có khóa agency/category. Không lấy trung bình tỷ lệ các trường, không cộng các mẫu số của nhiều phép kiểm rồi gọi là tỷ lệ của một phép kiểm.

Nguồn kiểm: `docs/04_relationship_audit.csv` → `audit.lookup_coverage_snapshot` → `audit.fk_lookup_coverage` → `mart.dq_coverage_monthly`; SQL chuẩn là block `K10_COVERAGE` trong `sql/08_dashboard_reference.sql` của commit gốc.

`dw_matched_rows`, `dw_unknown_rows`, `dw_null_rows`, `dw_empty_rows`, `dw_redacted_rows` là số vận hành lookup DW. Một nhãn `REVIEWED_TV2` được nhận vào Dimension **không tự nâng** quan hệ tham chiếu thành VERIFIED hoặc làm K10 thành 100%. Xem [quy tắc mapping v1](04_mapping_rules_v1.md).

## 4. Ví dụ đối soát và giới hạn nghiệm thu

| Phép đo | Kết quả có bằng chứng nguồn/SQL |
|---|---:|
| K01 tháng 03/2025 | 2.289.192 |
| K01 tháng 04/2025 | 2.271.969 |
| K02 tháng 04 | −17.223 người |
| K03 tháng 04 | khoảng −0,7524% |
| K06 / K07 tháng 04 | 7.153 / 24.088 lượt |
| K08 tháng 04 | −16.935 lượt |
| K10 tháng 04 | BLANK ở mọi trường |

Toàn baseline có 104 phép kiểm theo file/trường trong Mart K10; chỉ 2 phép VERIFIED/COMPLETE, đều tháng 03. Đây là số đo của baseline và phiên bản kiểm hiện tại, không phải hằng số của KPI. Việc BI có hiển thị đúng còn phải nghiệm thu riêng.

Nguồn và bộ kiểm, SHA-256 của bản riêng được ghi trong biên bản kiểm kèm tracker. Giữ giới hạn bốn tháng, không suy lịch sử từng nhân viên, nguyên nhân biến động, mùa vụ hoặc dự báo. Public vẫn hoãn theo quyết định TV1.
