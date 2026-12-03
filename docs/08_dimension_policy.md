# Chính sách Dimension và SCD cho bản DW hiện tại

Ngày đối chiếu: 02/12/2026. Nguồn: DDL/ETL main, dump G3 `3b467c00…`, góp ý TV2 và TV4 tại #32, audit TV2 tại #63. Codex bổ sung tài liệu và kiểm kỹ thuật theo yêu cầu người dùng; không tạo chữ ký cá nhân TV2/TV3/TV4.

| Dimension | Phạm vi hiện tại | Khóa và chính sách thay đổi |
|---|---|---|
| Month | Triển khai | `month_key` YYYYMM, Unknown 0. Vai trò snapshot/report/effective dùng FK riêng. Không áp dụng SCD cho thuộc tính lịch |
| Agency | Triển khai theo tháng báo cáo | UNIQUE `(month_key, agency_code)`, surrogate `agency_key`. `g2_model.py` upsert label/provenance/status trong cùng khóa: Type 1 trong kỳ. Các tháng là snapshot riêng, không có valid_from/valid_to/is_current hoặc SCD2. So nhiều kỳ bằng agency_code |
| Action Category | Triển khai theo tháng và family | UNIQUE `(month_key, family, category_code)`. Upsert label/provenance/status trong cùng khóa: Type 1 trong kỳ. Giữ family khi lọc/so sánh. Chưa có SCD2 |
| Occupation | Hoãn | Mã group/series giữ ở ODS. Thiếu danh mục đúng kỳ và kiểm quan hệ series–group; chưa bật hierarchy/K05/slicer nghề |
| Duty Station | Hoãn | Mã/nhãn giữ ở ODS. Employment có 46,00% mã REDACTED. Danh mục lấy 29/11 chưa xác minh hiệu lực 03–06/2025; chưa bật bản đồ/heatmap/slicer/K05 theo địa điểm |
| Pay Plan + Grade | Hoãn | Dùng cặp `(pay_plan_code, grade)` khi mô tả. Pay Plan PARTIAL; Grade đơn lẻ UNSUPPORTED, chưa có FK Grade hoặc heatmap/K05 theo cặp |

## Nhãn, Unknown và bản nguồn thay đổi

Lookup được chọn khi duy nhất theo `(relation, report_month, code)` và có nhãn READY hoặc REVIEW thuộc nhóm kết luận được chấp nhận trong `BENIGN_REVIEW`. READY gán trạng thái DW PARTIAL; nhãn REVIEW có kết luận TV2 gán REVIEWED_TV2. HOLD_ORG_SCOPE, khóa trùng, thiếu/rỗng/REDACTED hoặc không khớp dùng key 0, giữ mã và lookup_state gốc trong Fact.

PARTIAL/REVIEWED_TV2 mô tả nguồn nhãn được dùng cho DW, không xác nhận danh mục chính thức đầy đủ. K10 chính thức tiếp tục cần VERIFIED/COMPLETE và mẫu số > 0. Baseline G3 có Agency/Category Unknown = 0, còn dòng key 0 kỹ thuật vẫn tồn tại; đây là số đo của dump cụ thể.

Rerun cùng file/version/hash hợp lệ ghi SKIPPED. Nếu hash thay hoặc có phiên bản nguồn mới cho cùng họ/tháng, pipeline yêu cầu kiểm lại trước khi nạp. Khi chủ động xây lại mô hình của tháng, nhãn trong cùng khóa bị cập nhật theo Type 1; lịch sử nhãn trong tháng chưa được lưu trong Dimension. Git, manifest và audit giữ dấu vết bản đầu vào, không thay thế SCD2. Nhu cầu lưu lịch sử nhãn trong kỳ là mở rộng sau, chưa triển khai.

## Đối chiếu đã dùng để nhận catalog

- TV2 đã đo 80 phạm vi và đề xuất hoãn ba chiều: [bàn giao có sẵn từ PR67](08_tv2_dimension_audit_handoff.md), [nhận xét gốc #63](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/63#issuecomment-7336712053).
- Code TV3 thể hiện hai `ON CONFLICT ... DO UPDATE` cho Agency/Category, PK/FK và kiểu theo [DDL](../sql/03_dw_ddl.sql), [ETL](../etl/g2_model.py).
- TV4 đã đồng ý grain, Unknown, time role và hoãn chiều khi chưa có audit tại [#32](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/32#issuecomment-7215375375).
- Codex kiểm lại catalog, tên nguồn/cột, khóa và sơ đồ trên bản hiện tại. [Biên bản và kết quả](../reports/Week2_final_review_20261202.md). Đây là nghiệm thu tài liệu mô hình trong phạm vi L4-04/L4-05, không phải QA độc lập TV5 hoặc nghiệm thu full G3.
