# Kịch bản trình bày TV3 — mục tiêu 4 phút

Dùng với [8 slide tuần 5](TV3_ETL_DW_week5.pptx). Đây là phân bổ thời gian để tập, chưa phải kết quả tổng duyệt. Chưa tính thời gian thao tác Power BI của TV4 hoặc chạy ETL trực tiếp. TV1 quyết định thời lượng cuối trong bài chung.

| Slide | Khoảng thời gian | Trọng tâm |
|---|---|---|
| 1 | 00:00–00:15 | Phạm vi TV3 |
| 2 | 00:15–00:45 | Kiến trúc, P1 |
| 3 | 00:45–01:15 | Grain và vai trò tháng |
| 4 | 01:15–01:40 | Dimension, Unknown, Mart |
| 5 | 01:40–02:20 | Chạy sạch, rerun và rollback |
| 6 | 02:20–02:55 | SQL–DAX và phiên bản |
| 7 | 02:55–03:30 | Benchmark thực đo |
| 8 | 03:30–04:00 | Bàn giao và việc cần nghiệm thu |

## Lời nói gợi ý

**Slide 1 — 15 giây.** Em phụ trách database, ETL, kho dữ liệu và Mart. Em trình bày cách nạp dữ liệu, giữ đúng grain và kiểm chứng kết quả. Những số đo sau đây là lượt TV3 tự chạy trên Mac, chưa phải nghiệm thu của TV5.

**Slide 2 — 30 giây.** Dữ liệu đi từ Parquet qua Staging, ODS, ba Fact và năm Mart trước khi phục vụ Power BI. Baseline có 12 file; P1 thêm đủ ba file July, nâng phạm vi lên 15 file của năm kỳ. J00 kiểm nguồn, sau đó COPY và chuẩn hóa kiểu. P1 kiểm catalog và nạp cả ba họ trong một giao dịch; đây là lệnh vận hành chủ động.

**Slide 3 — 30 giây.** Một dòng Fact tương ứng một dòng nguồn. Employment là snapshot, hai Fact còn lại là sự kiện. Report month và effective month được giữ riêng, nên 725 sự kiện khác kỳ vẫn nằm đúng trong tổng. Không có khóa người xuyên các file; vì vậy tổng dòng nhiều tháng không phải số nhân viên duy nhất và không nối các Fact theo cá nhân.

**Slide 4 — 25 giây.** Agency và Category có khóa nghiệp vụ theo tháng, dùng surrogate key để nối. Nhãn cập nhật Type 1 trong cùng khóa tháng, chưa có SCD2. Key 0 giữ Unknown trong tổng. Mỗi Fact được aggregate riêng trước khi ghép vào Mart để tránh nhân dòng. Lookup dẫn xuất vẫn giữ trạng thái PARTIAL.

**Slide 5 — 40 giây.** Lượt dựng sạch đạt 190 kiểm chất lượng và 55 kiểm nối. July nạp thêm 2.254.844 dòng; chạy P1 lần nữa thêm 0. Rerun May và lần lặp P1 giữ nguyên 18 phạm vi fingerprint: định danh nguồn, lineage và dữ liệu nghiệp vụ của mô hình. Mười ca fixture còn kiểm thiếu họ, sai schema, đổi checksum và lỗi ở file thứ hai: lỗi này phải rollback toàn bộ kỳ. Các ca DAX chưa chạy vẫn giữ PENDING.

**Slide 6 — 35 giây.** Tám bảng aggregate dựng mới khớp dữ liệu nghiệp vụ của snapshot v18; 34 giá trị trong hồ sơ v18 cũng khớp SQL. Đây là bằng chứng ghi sẵn, chưa phải lượt DAX mới hoặc QA TV5. Bộ SQL mới có 332 ca, gắn đúng dump SHA và bộ lọc. Khi nhận actual, cần kiểm phiên bản, đơn vị và phân biệt BLANK với 0; thiếu tháng trước phải trả BLANK.

**Slide 7 — 35 giây.** Benchmark chạy trên DB clone, mỗi biến thể một warm-up và ba lượt đo, báo median. K01 theo agency giảm từ 254,220 mili giây trên Fact xuống 0,050 trên Mart. Index Separations cải thiện rõ trong lượt này; Employment chỉ chênh nhẹ, chưa đủ để suy rộng. Các cặp query cho kết quả bằng nhau và index thử đã được gỡ. Refresh Power BI cần đo riêng trên máy demo.

**Slide 8 — 30 giây.** Gói có dump ba Dimension và năm Mart, schema đầy đủ, mã, log, checksum và lệnh dựng sạch. TV3 đã restore và đối chiếu chính xác. Người nhận còn cần tự chạy; TV4 xác nhận refresh và DAX live, TV5 tự QA và benchmark. Khi có máy demo và link slide chung, TV3 tiếp tục phối hợp tổng duyệt; TV1 chốt bản freeze.

## Tập và ghi kết quả thật

Dùng đồng hồ khi trình bày đủ tám slide; ghi thời gian bắt đầu/kết thúc, người trình bày, phiên bản deck và nhận xét TV1. Nếu vượt 5 phút, rút ví dụ trong lời nói, giữ các kết luận và giới hạn. Nếu có câu hỏi, dùng bảng bằng chứng trong [README](README.md), mở đúng file thay vì đọc toàn bộ log trên slide. Chỉ ghi đạt thời lượng sau khi có lượt tập thực tế.
