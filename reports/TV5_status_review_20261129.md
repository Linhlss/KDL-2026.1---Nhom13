# Xác minh công việc TV5 và chốt issue — 29/11/2026

> **Cập nhật sau bản ghi này:** [review PR #60/#61/#62](PR_60_61_62_review_20261129.md) đã kiểm đạt Duty Stations bổ sung, chốt L2-02/#8 DONE/PASS và nhận phần backend/review ETL. Những kết quả 8/9 và thiếu Duty Stations bên dưới là lịch sử trước PR #62; được giữ để truy vết, không phải trạng thái hiện tại.

Codex rà soát và chốt trong phạm vi được TV1 yêu cầu trực tiếp. Hai task L5-01/L5-02 đã có xác nhận TV1 trước đó; không tạo chữ ký của thành viên khác. [Quyết định và nguồn ủy quyền](../evidence/TV5_week1/final_review_20261129/decision.json).

## Những gì TV5 đã làm

| Phần việc | Kết quả và bằng chứng | Trạng thái cuối |
|---|---|---|
| L5-01: kế hoạch và ma trận nghiệm thu | Đủ Q01–Q15, C01–C11, expected/actual/evidence, owner và sổ lỗi. [Test plan](../tests/test_plan.md), [xác nhận TV1](../evidence/TV5_week1/TV1_acceptance_20261129.md). | DONE / PASS, đóng #34 |
| L5-02: kiểm nguồn và Dictionary | Đủ 12 file, 9.181.290 dòng, 301.504.795 byte; 6.848 phép đo khớp; 64 mục Dictionary, tách NULL/rỗng/REDACTED. [Audit](qa_tv2_profiling_review.md), [review kỹ thuật](TV5_week1_technical_review.md). | DONE / PASS, đóng #35 |
| Review tuần 1 của TV2 và TV3 | 9 đầu việc, 8 PASS và L2-02 FAIL. Quét nguồn độc lập; 32 kiểm PostgreSQL, đối soát 5.348.476 ô; kiểm rerun/checksum/rollback; xem bằng chứng Windows. [Báo cáo](TV5_upstream_week1_review.md). | Chốt 8 task upstream đạt trong phạm vi tuần 1; không cộng thành 8 task chính TV5 |
| L5-04: kiểm DB/pipeline | Đã kiểm prototype độc lập: Accessions 7.153, Employment mẫu 50.000, Separations 24.088 và hành vi chạy lại/xử lý lỗi. Chưa kiểm toàn bộ Staging → ODS → Fact → Mart tháng 04. | DOING, #37 mở |
| L5-05: PK/FK | Đã kiểm thiết kế ERD, grain/khóa kỹ thuật và thống kê khóa mẫu. Chưa có audit độc lập đầy đủ từng quan hệ, HU**, độ phủ, số dòng trước/sau JOIN ở pipeline hiện tại. | DOING, #38 mở |
| L5-03: công bố | Có checklist và hồ sơ hoãn. Chưa kiểm URL Power BI công khai/ẩn danh/export. | Hoãn, chưa PASS, #36 mở |
| L5-06…L5-17 | Chưa có bằng chứng TV5 hoàn tất MVP SQL–DAX, full 12-file pipeline, rerun full, 10 KPI, benchmark độc lập, public QA, regression, lessons learned, gói cuối và tổng duyệt. | TODO; #39 còn mở |

## Kiểm chứng lại ở lượt chốt

- Kiểm hồ sơ tuần 1: **131/131 PASS**. Đây là kiểm tính nhất quán và nguồn gốc bằng chứng, không phải 131 test toàn hệ thống đã thực thi.
- Đối chiếu lại hash 20 đầu vào được bảo vệ: không đổi. Kiểm lại tài liệu nguồn: **26/27 điều kiện PASS**; một điều kiện FAIL đúng là thiếu bản lưu Duty Stations của TV2.
- Kết quả DB đã lưu: **32/32 PASS**, đúng phạm vi prototype. Không gọi kết quả này là kiểm toàn bộ G2/G3; không tuyên bố vừa kiểm lại Windows.

## Issue đủ điều kiện đóng sau review

| Issue | Task | Phạm vi được chấp nhận |
|---|---|---|
| #7 | L2-01 | Inventory, checksum và schema 12 file |
| #9 | L2-03 | Dictionary và đo chất lượng trường cốt lõi |
| #10 | L2-04 | ERD thiết kế nguồn; quan hệ chưa xác minh giữ PARTIAL |
| #11 | L2-05 | Taxonomy và dòng dữ liệu nguồn |
| #21 | L3-01 | Môi trường/cấu hình mẫu, replay QA PostgreSQL 17.12 |
| #22 | L3-02 | Prototype và phần Separations tháng 04; Employment chỉ kiểm mẫu |
| #23 | L3-03 | Kiến trúc, cách bàn giao và bằng chứng TV4 kết nối Windows |
| #24 | L3-04 | Phản biện ERD và khóa ứng viên, không nghiệm thu business FK full |
| #34 | L5-01 | Kế hoạch kiểm thử tuần 1 |
| #35 | L5-02 | Audit nguồn/Dictionary tuần 1 |

**#8 / L2-02 giữ DOING / FAIL:** TV2 cần lưu export/bản chụp Duty Stations và provenance gồm URL, ngày lấy, đường dẫn, SHA-256, phạm vi/kỳ áp dụng. TV5 kiểm lại sau khi bổ sung. R03 vẫn mở; R01 đã được thầy chấp thuận theo TV1.

**Đã xác minh phản hồi GitHub:** cả 10 issue trong bảng đã CLOSED; #8/#36/#37/#38/#39 vẫn OPEN với kết luận cập nhật. [Bản ghi phản hồi đồng bộ](../evidence/TV5_week1/final_review_20261129/github_issue_sync.json).

## Tiến độ và bước tiếp

TV5 vẫn có **2/17 task được nghiệm thu**, **2 task DOING**, **13 task TODO (gồm L5-03 hoãn)**. Trong phạm vi tuần 1–3: 2/9 nghiệm thu. Không đổi mẫu số hoặc tính việc hoãn là PASS.

TV5 tiếp tục #37 kiểm đủ ba file tháng 04 từ nguồn tới Mart; #38 xuất audit từng quan hệ; sau đó #39 đối soát SQL–DAX cùng phiên bản PBIX/filter với TV4. Giữ riêng số tự kiểm của TV3/TV4 và kết quả QA độc lập.
