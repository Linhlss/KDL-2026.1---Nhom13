# Bàn giao G5 để chuẩn bị báo cáo · Nhóm 13

**Có thể bắt đầu ghép slide.** Dùng ảnh và số liệu từ G5 `14ff2db` khi viết phần kết quả. Bản mới nhất tích hợp giao diện v16 là `1244a93`, có đủ D1–D4 và hai luồng mở rộng. Bản này đã được kiểm cấu trúc và có kết quả SQL kỳ vọng cho 12 ca. Refresh, đối soát DAX và ảnh xuất từ chính v16 còn chờ xác nhận. [Biên bản rà v16](checks-1244a93/review-v16.md)

| Cần dùng | Tài liệu |
| --- | --- |
| Xem tiến độ và minh chứng trên máy bất kỳ | [Mở tệp HTML](Tien_do_Nhom13_G5.html) trên GitHub, bấm nút tải xuống rồi mở bằng trình duyệt. HTML có ảnh và bảng số nhúng sẵn. |
| Xem và lấy ảnh cho slide | [PDF D1–D4](evidence-14ff2db/G5-D1-D4.pdf) · [D1](evidence-14ff2db/D1-tong-quan.png) · [D2](evidence-14ff2db/D2-luong-nhan-su.png) · [D3](evidence-14ff2db/D3-thay-doi.png) · [D4](evidence-14ff2db/P2-D4-doi-chieu-ky.png) |
| Mở G5 v16 để kiểm hoặc chỉnh giao diện | [PBIP v16 ngoại tuyến](G5-v16-PowerBI-offline.zip) · [PBIP v16 kết nối PostgreSQL và dump tổng hợp](G5-v16-PostgreSQL.zip) |
| Mở đúng bản Power BI đã có ảnh và kết quả đối soát | [PBIP `14ff2db` ngoại tuyến](G5-14ff2db-PowerBI-offline.zip) |
| Kiểm checksum và chạy lại | [SHA-256](SHA256SUMS.txt) · [Runbook mở rộng G5](../../docs/12_g5_mo_rong.md) · [Runbook kho dữ liệu](../../docs/07_runbook.md) |

Giải nén gói PBIP ngoại tuyến, rồi mở tệp `.pbip` trong thư mục `PowerBI` bằng Power BI Desktop trên Windows. Hai gói ngoại tuyến dùng ảnh chụp dữ liệu của tám bảng tổng hợp và chiều, đủ các kỳ 03–07/2025. Để kiểm kết nối và Refresh từ PostgreSQL, dùng gói PostgreSQL và làm theo runbook mở rộng.

## Nội dung đưa vào phần mở rộng

- **P1 · Cập nhật kỳ từ OPM.** Phiên chạy dùng API để tìm kỳ, tải ba Parquet của 07/2025, kiểm dữ liệu rồi nạp thêm **2.254.844 bản ghi**. Lần chạy lại thêm **0 dòng**. Hai ca dữ liệu sai đã bị từ chối. Pipeline tự thực hiện các bước sau khi người dùng chạy lệnh. [Ảnh P1](evidence-14ff2db/P1-nap-thang-07.png) · [Biên nhận](evidence-14ff2db/P1-bien-nhan.json) · [Chạy lại](evidence-14ff2db/p1-rerun-comparison.json) · [Ca đầu vào lỗi](evidence-14ff2db/p1-rejected-inputs.json)
- **P2 · Đối chiếu kỳ báo cáo và kỳ hiệu lực.** D4 có **725/153.693 lượt lệch kỳ (0,47%)** trong 03–07/2025. Riêng kỳ báo cáo 07/2025 có **132 lượt** mang kỳ hiệu lực 07/2023. Dùng ví dụ này để giải thích việc chọn kỳ theo câu hỏi nghiệp vụ. Nguyên nhân chênh lệch chưa được xác minh. **13/13 ca SQL–DAX khớp** trên G5 `14ff2db` với dữ liệu tổng hợp nhúng. [Ảnh D4](evidence-14ff2db/P2-D4-doi-chieu-ky.png) · [Bảng theo kỳ](evidence-14ff2db/P2-doi-chieu-ky.csv) · [Chi tiết nhóm lệch](evidence-14ff2db/P2-nhom-lech-ky.csv) · [Đối soát SQL–DAX](evidence-14ff2db/p2-dax-check.json)

Hai kết quả có thể trình bày để thầy xét mục điểm bổ sung. Điểm do thầy quyết định. Ca tổng duyệt cần nối được lần nạp kỳ 07, Refresh bản Power BI kết nối PostgreSQL và thao tác truy ra 132 lượt lệch kỳ trong D4.

## Ai tự thêm phần nào vào slide chung?

| Thành viên | Phần cần chuẩn bị |
| --- | --- |
| **TV1** | Đăng link slide chung ở checklist, tự thêm phần bài toán và yêu cầu, thống nhất thuật ngữ và số liệu, rà thứ tự và chốt bản nộp. |
| **TV2** | Tự thêm C03–C05 về nguồn, ERD/mapping và EDA. Bổ sung ví dụ quy mô một kỳ, trường đích OLAP trên ERD và histogram lương kèm phạm vi, cỡ mẫu. [PR #74](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/74) |
| **TV3** | Tự thêm kiến trúc, ETL, mô hình kho, benchmark kỹ thuật và phần nạp P1. Ghi máy, phiên bản và lượt đo tương ứng với số dùng trên slide. [PR #72](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/72) |
| **TV4** | Tự thêm câu chuyện D1–D3 và giải thích D4. Dùng ảnh đã kiểm ở trên để ghép trước. Sau khi kiểm v16, ghi commit, kết quả Refresh và thay bằng ảnh đúng phiên bản demo. [PR #71](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/71) |
| **TV5** | Tự thêm phần QA, benchmark độc lập và bài học dựa trên kết quả mình đã chạy. Ghi ca, phiên bản, kết quả thực tế và ảnh hoặc log tại các mục QA. [Nghiệm thu Power BI #70](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/70) |

Sau khi thêm phần của mình, mỗi thành viên ghi **số slide hoặc link tới phần đã ghép** ở [checklist #73](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/73).
