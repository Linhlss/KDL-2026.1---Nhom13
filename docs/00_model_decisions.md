# Quyết định mô hình G2 được tổng hợp ngày 02/12/2026

**L1-10: REVIEW, chưa đủ căn cứ đóng phần thống nhất nhóm.** Codex tổng hợp theo yêu cầu người dùng. Đây là bản đối chiếu quyết định và lịch sử bàn giao, không phải biên bản một cuộc họp đã diễn ra hoặc chữ ký TV2–TV5.

| Nội dung cần chốt | Quyết định kỹ thuật hiện có | Căn cứ |
|---|---|---|
| Grain Fact | Một dòng nguồn = một dòng Fact; khóa truy vết `(file_id, source_row_ordinal)`; ba họ tổng hợp riêng | TV3: `TV3_g2_model_decisions.md`, DDL; TV4 đồng ý tại #32 |
| Grain Mart | Workforce và flows theo tháng × agency. G3 bổ sung flows category và DQ coverage riêng | DDL `04_create_marts.sql`, dump G3 `3b467c00…`; TV4 PR48 |
| Tháng | Employment mặc định snapshot; event mặc định report; effective là vai trò FK riêng, không ghi đè report | Mapping TV2, DDL TV3, xác nhận TV4 #32 |
| Bộ lọc Power BI | Dimension lọc một chiều tới Mart; agency_code ổn định xuyên kỳ; không nối Fact–Fact/Mart–Mart; category chỉ lọc Mart có category_key | Bus matrix, ảnh model TV4, gói G3 |
| Unknown và nhãn | Key 0 giữ trong tổng. Lookup READY hoặc REVIEW có kết luận TV2 được chấp nhận theo code; PARTIAL/REVIEWED_TV2 không thành VERIFIED | `g2_model.py`, audit TV2, fixture và kết quả database đã kiểm |
| SCD và chiều mở rộng | Month giữ lịch; Agency/Category snapshot theo kỳ, upsert nhãn trong cùng khóa tháng theo Type 1, chưa có SCD2. Hoãn nghề/địa điểm/pay plan–grade | Chính sách `08_dimension_policy.md`, code TV3 và bàn giao TV2 #63 |
| KPI | Dùng một KPI Dictionary. K08 là chênh lệch lượt event, K02 là chênh hai snapshot. K05 chưa bật, K09 ẩn, K10 chính thức có gate | KPI Dictionary, bus matrix và yêu cầu D1–D3 |
| Public | Hoãn tới khi dự án hoàn thiện. MVP dùng dữ liệu tổng hợp. Nhận L4-06 qua ảnh, không đòi PBIX để chốt MVP | Quyết định trực tiếp của người dùng đã ghi trong repo |

## Xác nhận đã tìm thấy và phần chưa có

- **TV2:** xác nhận cách đọc grain/time role tại [#32](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/32#issuecomment-7156099889); bàn giao audit và đề xuất hoãn chiều tại [#63](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/63#issuecomment-7336712053).
- **TV3:** DDL, code mô hình, gói G2/G3 và biên bản review trong repo mô tả quyết định thực thi. Đây là căn cứ kỹ thuật, không suy thành chữ ký nhận bản tổng hợp mới này.
- **TV4:** xác nhận grain, key 0, ba vai trò tháng và lọc agency_code tại [#32](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/32#issuecomment-7215375375); ảnh Windows/PBI và bảng SQL–DAX ở PR48.
- **TV5:** chưa tìm thấy xác nhận G2 đầy đủ trong các issue/PR, gói bàn giao và báo cáo đã rà. #37/#38/#39 vẫn mở; không dùng nghiệm thu tuần 1 làm xác nhận G2. Không thay đổi các task này.

[Dấu vết tìm kiếm và nhận xét gốc](../evidence/TV1_week2/final_review_20261202/g2_decision_search.json). Còn thiếu xác nhận thống nhất G2 đúng vai trò, đặc biệt phần QA TV5; giữ L1-10 REVIEW. Không tự gán ngày họp, người dự hoặc chữ ký.
