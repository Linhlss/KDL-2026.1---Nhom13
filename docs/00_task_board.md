# Bảng công việc và bàn giao Nhóm 13

**Bản hiện hành sau review gộp TV1/TV2/TV4 ngày 02/12/2026.** [Biên bản 02/12](../reports/Week2_batch_review_20261202.md). L2-07/#17 và L4-06 DONE/PASS; L4-06 được nhận theo ảnh MVP. Nội dung báo cáo được nhận theo slide. Phần TV5 giữ nguyên. Kết luận 30/11 tiếp tục dùng cho các task không đổi. [Kết luận và bằng chứng tuần 2](../reports/Week2_acceptance_20261130.md). [Phạm vi và quyết định](00_scope_decisions.md), [biên bản L1-01](../reports/L1_01_review_20261130.md). Lịch sử trước đó giữ nguyên nội dung tại [bản lưu board](history/00_task_board_before_L1_01_20261130.md), không dùng trạng thái cũ làm tiến độ hiện tại.

## 1. Tuần 1 đã được chốt đến đâu?

| Thành viên | Task tuần 1 đã nhận | Kết quả | Bằng chứng chính |
|---|---|---|---|
| TV1 | L1-01…L1-06 | 6 DONE | [Review phạm vi/board](../reports/L1_01_review_20261130.md), #2–#6 và các sản phẩm TV1 được dẫn trong phạm vi |
| TV2 | L2-01…L2-05 | 5 DONE | [Review nguồn tuần 1](../reports/TV5_upstream_week1_review.md), [bổ sung Duty Stations](../reports/PR_60_61_62_review_20261129.md) |
| TV3 | L3-01…L3-04 | 4 DONE | [Chốt review tuần 1](../reports/TV5_status_review_20261129.md); không suy ra full G2/G3 đã nghiệm thu |
| TV4 | L4-01…L4-03 | 3 DONE | [Review thiết kế/khả thi/bus matrix](../reports/TV4_week1_review_20261130.md); #12/#31/#32 đã đóng |
| TV5 | L5-01…L5-02 | 2 DONE | [TV1 nghiệm thu](../evidence/TV5_week1/TV1_acceptance_20261129.md) |
| TV5 | L5-03 | TODO lưu trong template, **HOÃN** | [#36](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/36); chưa kiểm/PASS public |

**20/21 task tuần 1 DONE (95,2%)**; 20 task hiện thực hiện đã được nhận, 1 task public chủ động hoãn. Giữ mẫu số gốc 21, không đổi thành “21/21 hoàn thành”. L1-01 nhận phạm vi/board; thông tin hành chính chưa xác minh vẫn mở tại #64.

## 2. Toàn nhóm hiện tại

| Thành viên | DONE | REVIEW | DOING | TODO |
|---|---:|---:|---:|---:|
| TV1 | 7 | 0 | 4 | 12 |
| TV2 | 10 | 2 | 3 | 3 |
| TV3 | 9 | 7 | 1 | 1 |
| TV4 | 4 | 2 | 3 | 7 |
| TV5 | 2 | 0 | 2 | 13 |
| Tổng | **32** | **11** | **13** | **36** |

Tổng 92 task; **32/92 DONE (34,8%)** là tỷ lệ task đã nghiệm thu, không phải ước lượng khối lượng công sức. Trạng thái và công thức gốc trong [tracker](../Progress_Tracker_DW_BI_Nhom13_5_5_tuan.xlsx) là chuẩn; giữ N tự báo, J reviewer phân công và ID task. Google Sheets/website đang xuất bản chưa được ghi là đã đồng bộ nếu phiên chưa có kết nối.

Tuần 2: **12/22 DONE/PASS**. Nhận thêm L2-07 theo phạm vi provenance/ref và L4-06 theo ảnh MVP ngày 02/12. Các task đã nhận ngày 30/11 gồm L1-08, L2-06/L2-08/L2-09/L2-10 và L3-05–L3-09. [Đối chiếu issue với ID tracker](00_issue_tracker_crosswalk.csv) phân biệt task đơn với issue gộp. #18 và #29 còn xác nhận nhận bàn giao; #33 chỉ còn sửa sơ đồ logic L4-05; L4-06 đã nhận theo ảnh, không chờ PBIX. Không tự nghiệm thu L5-04/L5-05/L5-06.

![Task đã nghiệm thu theo thành viên](../diagrams/00_progress_20261202.svg)

## Kết quả review gộp 02/12

[Chi tiết tám task](../reports/Week2_batch_review_20261202.md): L2-07 DONE/PASS và #17 đóng. L1-07/L1-11 chưa xác minh đủ khối slide TV1; không yêu cầu báo cáo dọc riêng. L1-10 chờ chốt G2. L2-11 còn giải thích Pearson/output notebook. L4-04 còn catalog/SCD tại #63. L4-06 DONE/PASS theo ảnh model/total/AF; #33 chỉ còn sửa sơ đồ L4-05. Không sửa task TV5 hoặc chốt thay QA độc lập.

## 3. Luồng đang có và bàn giao tiếp

| Luồng | Đã có | Việc tiếp theo / người nhận |
|---|---|---|
| TV1 đặt câu hỏi | Phạm vi, KPI v1, mapping nghiệp vụ, năm vai trò và lịch 39 ngày tương đối | Giữ quyết định nhất quán; nhận thông báo học kỳ/hạn nộp tại #64; không tự điền ngày |
| TV2 hiểu nguồn | 12 file, dictionary, ERD/taxonomy, audit; bản lưu tham chiếu đã bổ sung | Hỗ trợ TV3/TV4/TV5 về mã, kỳ đo, nhóm thiếu/REDACTED; miền mã lịch sử còn PARTIAL không tự VERIFIED |
| TV3 xử lý và lưu trữ | Pipeline đủ 12 file/3 Fact/4 Mart; dump/schema/runbook và số SQL | Hỗ trợ [#52](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/52), [#54](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/54), [#55](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/55), [#56](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/56); độc lập QA và Windows end-to-end chưa xong |
| TV4 trình bày | Thiết kế D1–D3/bus matrix nháp đã nhận; có MVP/ảnh Windows; đầu vào category đã nhận | L4-04 [#63](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/63) DOING; hoàn thiện D1–D3 và bảng SQL–DAX; PR48 vẫn review riêng |
| TV5 kiểm từ đầu | Test plan/audit nguồn DONE; kiểm prototype/ERD một phần | Tiếp tục [#37](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/37), [#38](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/38), [#39](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/39), benchmark và nghiệm thu đúng scope; public chưa làm |

Không coi “đã có code/log” là nghiệm thu độc lập mọi tầng. QA trả lỗi về đúng TV2/TV3/TV4 kèm version, kỳ, filter, expected/actual và bằng chứng. Reviewer phản hồi trong 24 giờ sau khi nhận đủ sản phẩm.

## 4. Những việc được giữ mở có chủ đích

| Việc | Owner | Trạng thái và điều kiện chốt |
|---|---|---|
| Thông báo học kỳ, hạn/kênh nộp, lịch trình bày và khởi động thực tế | TV1, TV5 review đối chiếu | [#64](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/64) TODO/NEED_CONFIRMATION; giá trị phải có nguồn và ngày nhận. Chuyển từ #1/#3, **chưa hoàn thành** |
| Catalog/SCD/chiều chưa kiểm L4-04 | TV4 phối hợp TV2/TV3 | #63 DOING; tách khỏi #32, không mất việc khi đóng phần tuần 1 |
| DAX K10, đối soát SQL–DAX, benchmark độc lập, Windows replay đầy đủ | TV3/TV4/TV5 | #52/#54–#56/#37–#39 vẫn theo điều kiện nhận riêng |
| Công bố công khai | TV4 làm, TV5 kiểm, TV1 chốt | **Hoãn đến khi dự án hoàn thiện**, #36 mở; không phải public đã PASS hoặc được thầy miễn |
| Tự phát hiện/nạp kỳ mới | TV2/TV3/TV4/TV5, TV1 chốt | P1 đã chọn nhưng chưa triển khai tự phát hiện từ nguồn; không gọi tải inventory baseline là chức năng này |

## 5. Cách tính hoàn thành và lịch

DONE phải có sản phẩm, bằng chứng, Q=PASS và người xác nhận đúng phạm vi; mức tự báo 100% không tự tạo nghiệm thu. Giữ nguyên 39 ngày, TV1–TV5 và baseline 12 file. [Phạm vi](00_scope_decisions.md#6-lộ-trình-39-ngày-và-khung-trình-bày-dự-kiến) có khung tập trình bày 40 phút, chưa đặt ngày lịch.

Không tự chốt toàn bộ G1/G2/G3 hoặc C01–C11 từ số task DONE. Ngưỡng 100 MB và chấp thuận ERD đã có xác nhận TV1, không hỏi lại khi phương án không đổi. Nguồn 20252 chỉ là bộ tham khảo đã review; việc áp dụng thông báo học kỳ hiện hành nằm ở #64.

<a id="issue-tuần-2--đường-tới-g2-tạo-18112026"></a>

## 6. Tra cứu lịch sử và ID

[Board trước lần review L1-01](history/00_task_board_before_L1_01_20261130.md) giữ các giao việc/mốc lịch cũ để truy vết. [Kế hoạch G2](../Ke_hoach_thuc_thi_TV2_TV3_phoi_hop_TV4_TV5_Nhom13.md), [đối chiếu ID](00_task_id_crosswalk.csv) và [nhật ký thứ tự việc từ 18/11](00_next_steps_by_member.md) dùng làm tài liệu lịch sử; trạng thái hiện tại lấy từ tracker và các issue có kết luận mới nhất.
