# Nghiệm thu ba task tuần 1 của TV4 — 30/11/2026

**Nguồn ủy quyền:** TV1 yêu cầu trong hội thoại: “Review nốt 3 task tuần 1 của TV4… cái nào đạt thì đóng issue và cập nhật tracker… public vẫn hoãn đến khi hoàn thiện dự án.” **Người kiểm:** Codex theo yêu cầu TV1. Không tạo xác nhận cá nhân mới của TV2/TV3/TV5.

Đối chiếu main `858b8acdbe8000dec51a61787ac5969636d9f2d5`, sản phẩm TV4 đã merge từ các tuần trước, và phản hồi TV2/TV4 ở #32. Bản TV4 tuần 3 `3af3ec6` được đọc làm ngữ cảnh, không merge PR #48 trong lần này. Không chạy Power BI mới hoặc tạo link public.

## Kết luận theo task

| Task | Kết quả | Sản phẩm và lý do nhận |
|---|---|---|
| **L4-01 / #12** | **DONE/PASS thử khả năng công bố** | Có báo cáo thử số tổng hợp; ảnh Desktop báo Publishing Success và ảnh Service chặn tạo embed code; tài liệu đã nêu lựa chọn xử lý. Điều kiện task cho phép ảnh lỗi kèm phương án. Đã ghi rõ public chưa được nghiệm thu và hoãn theo TV1 |
| **L4-02 / #31** | **DONE/PASS thiết kế D1–D3 sau chỉnh sửa** | Đủ persona, câu hỏi, KPI, kỳ đo, filter, bố cục, tương tác, DAX/SQL dự kiến và câu chuyện. Đã chỉnh nhầm kỳ D2, nhóm thiếu kỳ, phạm vi chiều chưa bật và ba SVG dùng để triển khai. Không nhận đây là ba dashboard đã hoàn thiện |
| **L4-03 / phần tuần 1 của #32** | **DONE/PASS nhóm Dimension và bus matrix nháp** | Ba Fact giữ grain và khóa truy vết; 11 liên kết Fact–Dimension và 8 liên kết Dimension–Mart khớp DDL. Mặc định snapshot/report đúng vai trò, Unknown và trạng thái nhãn còn giới hạn được giữ. Đã sửa K09 và phạm vi Mart. Catalog/SCD tuần 2 chưa được nghiệm thu |

**Phần còn lại của issue gộp #32 được chuyển sang [#63 — L4-04](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/63).** L4-04 vẫn DOING; không biến đóng issue tuần 1 thành hoàn tất L4-04 hoặc L4-05. Các điều kiện xác nhận catalog/SCD/chiều chưa kiểm của TV2–TV3 tiếp tục tại #63.

## Bằng chứng đã mở kiểm

- [`published_to_service.png`](../evidence/TV4_week1/published_to_service.png) thực tế là ảnh **Desktop** có báo cáo `test_publish` và hộp thoại **Publishing to Power BI: Success**. Tên file không phải chứng minh ảnh chụp giao diện Service; tài liệu đã sửa mô tả cho đúng.
- [`publish_blocked.png`](../evidence/TV4_week1/publish_blocked.png) là ảnh **Service**, báo cáo `test_publish` và thông báo cần quản trị viên bật tạo mã nhúng. Chứng minh kết quả bị chặn trong lần thử cũ; không suy ra trạng thái hiện tại của mọi tài khoản/tenant.
- Ba PNG wireframe gốc do TV4 nộp được mở kiểm, giữ nguyên byte để truy vết. Ba bản SVG mới [D1](../diagrams/10_wireframe_D1.svg), [D2](../diagrams/10_wireframe_D2.svg), [D3](../diagrams/10_wireframe_D3.svg) được tạo từ bố cục/ý nghĩa đã có, render và kiểm từng ảnh: chữ đọc được, không bị cắt.
- [`docs/10_dashboard_specs.md`](../docs/10_dashboard_specs.md), [`docs/09_bus_matrix.md`](../docs/09_bus_matrix.md), [Dimension groups](../diagrams/08_dimension_groups.drawio) được đối chiếu [DDL DW](../sql/03_dw_ddl.sql) và [DDL Mart](../sql/04_create_marts.sql). Không đổi ETL, SQL thực thi hoặc schema.
- Số dòng/baseline dẫn từ [bản dump đã được kiểm restore](../evidence/PR_review_606162/artifact_results.json): Dim 9/521/53, Mart 510/361/1.697/104. Lượt này không ghi là đã restore/nạp lại toàn pipeline.

## Những điểm phát hiện và đã chỉnh khi review

| Trước chỉnh | Bản được chốt |
|---|---|
| Chân PNG D2 ghi “mỗi điểm là snapshot” | SVG D2 ghi tháng báo cáo, **lượt hành động**, K08 khác K02. PNG gốc giữ làm lịch sử, không dùng làm hướng dẫn hiện hành |
| PNG D1/D3 cho thấy nghề/cấp bậc/địa điểm và K09 như có thể bật ngay | Bố cục hiện tại chỉ Month/Agency và category cho D2. Nghề/địa điểm/cấp bậc, heatmap và K09 ghi rõ đang chờ |
| Bus matrix viết K09 từ Employment “hoặc hai Fact sự kiện” | K09 **chỉ hai snapshot Employment**; chưa bật trước khi xử lý nhóm vắng kỳ/Unknown và đối soát tổng |
| SQL minh họa D3 tự COALESCE headcount thiếu thành 0 | Giữ NULL/BLANK và cột trạng thái thiếu kỳ; chỉ COALESCE mã để ghép hai phía |
| Mẫu tìm tháng trước có thể nhảy qua tháng lịch thiếu | Đặc tả yêu cầu đúng tháng lịch liền trước; thiếu kỳ đó trả BLANK. Đo DAX thật vẫn thuộc task tiếp theo |
| Mô tả cũ chỉ có 2 Mart, category chưa dùng được, Unknown 9,1% | Bus matrix/spec ghi đúng 4 Mart, 8 quan hệ; category Mart đã có. Baseline dump mới Unknown = 0; quy tắc vẫn giữ key 0 khi phát sinh |
| K10 lẫn độ tra mã trong DW với coverage chính thức | Tách VERIFIED/COMPLETE, eligible 0 hoặc chưa xác minh trả BLANK; dw_* riêng, không chịu lọc agency/category |
| Tài liệu có checklist ảnh `desktop_report.png` chưa tồn tại và mô tả sai ảnh Service | Mô tả đúng hai ảnh thực có; Desktop đã thể hiện ngay trong ảnh Success, không bịa thêm ảnh |
| Trạng thái R02 đòi giải quyết tài khoản ngay | Chốt thử khả năng ở L4-01; **hoãn public và kiểm ẩn danh tới khi hoàn thiện dự án** |

Các chỉnh sửa này thuộc tài liệu/thiết kế do Codex thực hiện trong lượt review theo yêu cầu TV1. Không trình bày như TV4 đã tự sửa toàn bộ trước review. Sản phẩm gốc và ảnh gốc vẫn có trong Git history/repo.

## Kết quả kiểm và tracker

[43 điều kiện](../evidence/TV4_week1/review_20261130/review_checks.json) bao gồm đối chiếu DDL/khóa, ảnh gốc giữ nguyên, các giới hạn nghiệp vụ, liên kết và kiểm hình trực quan. Không phải 43 ca chạy Power BI/SQL–DAX; không có nghiệm thu runtime mới trong lượt này.

Ba dòng L4-01…03 chuyển REVIEW → DONE, Q=PASS, người chốt **TV1 — Codex review theo yêu cầu 30/11/2026**. Giữ cột N tự báo, J phân công và mọi công thức. L4-04 giữ DOING với link #63; L5-03 giữ TODO/hoãn và chưa PASS.

Sau cập nhật: **19 DONE, 23 REVIEW, 14 DOING, 36 TODO** trên 92 task. Tuần 1 **19/21 DONE (90,5%)**; còn L1-01 REVIEW và L5-03 hoãn. TV4 đạt đủ **3/3 task tuần 1**, không phải hoàn tất toàn bộ phần Power BI.

Tracker trong repo và snapshot dữ liệu biểu đồ được đồng bộ theo [biên nhận](../evidence/TV4_week1/review_20261130/tracker_sync.json). Google Sheets và website đang xuất bản không được ghi là đã đồng bộ khi phiên này chưa có kết nối; bản file Excel có đường dẫn tải ổn định được bàn giao riêng.

## Public vẫn hoãn

L5-03 / [#36](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/36), Q13 và kiểm công bố cuối kỳ **chưa PASS**. Việc chốt L4-01 không có nghĩa người ngoài đã xem được báo cáo. Khi dự án hoàn thiện, TV4 chuẩn bị model tổng hợp và phương án publish; TV5 kiểm ẩn danh/model/export theo [checklist](../tests/publication_precheck.md), TV1 mới chốt kết quả công bố. Không thay đổi quyền truy cập, tạo tài khoản hoặc tạo mã nhúng trong lần review này.
