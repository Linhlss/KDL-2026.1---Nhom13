# Bàn giao tuần 1 — TV5

**TV1 đã xác nhận L5-01 và L5-02 đạt DONE/PASS ngày 29/11/2026.** Nguồn: [tin nhắn xác nhận trực tiếp](../evidence/TV5_week1/TV1_acceptance_20261129.md). L5-03 giữ hoãn công bố.

| Task | Sản phẩm và bằng chứng | Trạng thái | Người xác nhận |
|---|---|---|---|
| L5-01 | Test plan Q01–Q15, matrix C01–C11, sổ phát hiện có owner/bước/expected/actual/evidence | DONE / PASS | TV1 |
| L5-02 | Audit 12 Parquet, 9.181.290 dòng; 6.848 phép đo khớp; review 64 mục Dictionary trong phạm vi tuần 1 | DONE / PASS | TV1 |
| L5-03 | Hồ sơ hoãn và checklist công bố cuối dự án | DEFERRED_BY_USER, chưa test/PASS | Chưa nghiệm thu công bố |

## Tài liệu chính

- [Xác nhận nghiệm thu TV1](../evidence/TV5_week1/TV1_acceptance_20261129.md), [review kỹ thuật](TV5_week1_technical_review.md).
- [Test plan](../tests/test_plan.md), [15 test cases](../tests/test_cases_q01_q15.csv), [ma trận tiêu chí](11_criteria_readiness.md), [sổ phát hiện](qa_issue_log.csv).
- [Audit nguồn độc lập](qa_tv2_profiling_review.md), [inventory](03_inventory_crosscheck.csv), [review nghĩa trường](qa_dictionary_semantics_review.csv).
- [Hồ sơ công bố hoãn](qa_powerbi_publish.md), [checklist công bố](../tests/publication_precheck.md), [evidence index](../evidence/TV5_week1/README.md).

## Tiến độ sau xác nhận

Hai việc hiện làm của tuần 1 đã nghiệm thu đủ. Theo ba task gốc: **2/3 = 66,7% đã nghiệm thu và 1 hoãn**. Trong chín task tuần 1–3: **2/9 = 22,2%**. Tracker toàn bộ kế hoạch TV5 có 17 task, nên tổng quan toàn dự án hiển thị **2/17 = 11,8%** (định dạng ô hiện làm tròn 12%). Không đổi mẫu số hoặc tự tính task hoãn là PASS.

Nghiệm thu L5-02 chỉ bao gồm audit nguồn/định nghĩa tuần 1. Miền mã lịch sử vẫn PARTIAL; DB/ETL, PK/FK, SQL–DAX, benchmark và công bố chưa được nghiệm thu qua xác nhận này. Các kịch bản tương ứng giữ NOT_RUN/PARTIAL/DEFERRED.

## Bước tiếp theo

TV5 bắt đầu L5-04/L5-05: replay trên DB QA riêng và kiểm quan hệ nguồn. Tiếp theo L5-06 kiểm MVP cùng filter với TV4. TV2 nhận phát hiện QA-W1-002 để bổ sung căn cứ miền mã lịch sử.

## Bổ sung sau review toàn bộ ngày 29/11/2026

[Hồ sơ chốt mới](TV5_status_review_20261129.md) ghi 8/9 đầu việc TV2/TV3 đạt qua kiểm của TV5. L5-04/L5-05 đã kiểm một phần prototype/ERD nên chuyển DOING; chưa nghiệm thu full pipeline hoặc từng FK nghiệp vụ. Hai việc DONE và phần trăm nghiệm thu TV5 giữ nguyên.
