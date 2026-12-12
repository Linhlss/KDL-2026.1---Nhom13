# Bàn giao G5 để chuẩn bị báo cáo · Nhóm 13

**Bản G5 hiện hành dùng giao diện v18 của TV4 trên D1–D3.** Bản ghép có thêm nút D4 và giữ hai bảng chi tiết phía dưới trên mỗi trang D1–D3. Các kỳ dữ liệu là 03–07/2025. [Nguồn giao diện TV4](https://github.com/Linhlss/KDL-2026.1---Nhom13/commit/f3dfe8140ae282d72e893c98432e3be1cd6a3117) · [Biên bản rà v18](evidence-v18/review-v18.md)

| Cần dùng | Tài liệu |
| --- | --- |
| Mở bản để demo trên Windows | [PBIX v18 có sẵn dữ liệu](Nhom13_G5_V18.pbix) |
| Chỉnh dự án Power BI | [PBIP v18 ngoại tuyến](G5-v18-PowerBI-offline.zip) · [PBIP v18 kết nối PostgreSQL và dump tổng hợp](G5-v18-PostgreSQL.zip) |
| Lấy ảnh để ghép slide | [PDF D1–D4](evidence-v18/G5-D1-D4.pdf) · [D1](evidence-v18/D1-tong-quan.png) · [D2](evidence-v18/D2-luong-nhan-su.png) · [D3](evidence-v18/D3-thay-doi.png) · [D4](evidence-v18/D4-lech-ky.png) |
| Đối chiếu tiến độ và minh chứng trước khi ghép v18 | [HTML tiến độ G5 ngày 11/12](Tien_do_Nhom13_G5.html) · [Ảnh xuất từ `14ff2db`](evidence-14ff2db/G5-D1-D4.pdf) · [Biên bản rà v16](checks-1244a93/review-v16.md) |
| Kiểm checksum và chạy lại | [SHA-256](SHA256SUMS.txt) · [Runbook mở rộng G5](../../docs/12_g5_mo_rong.md) · [Runbook kho dữ liệu](../../docs/07_runbook.md) |

Tệp PBIX có thể mở trực tiếp bằng Power BI Desktop trên Windows. Nếu cần chỉnh mã nguồn báo cáo, giải nén gói PBIP ngoại tuyến, rồi mở `PowerBI/Nhom13_G5_V18.pbip` bằng Power BI Desktop trên Windows. Gói này dùng dữ liệu của tám bảng tổng hợp và chiều, đã chốt đến tháng 07/2025. Để cập nhật từ kho dữ liệu, dùng gói PostgreSQL và làm theo runbook mở rộng.

## Nội dung đưa vào phần mở rộng

- **P1 · Cập nhật kỳ từ OPM.** Phiên chạy dùng API để tìm kỳ, tải ba Parquet của 07/2025, kiểm dữ liệu rồi nạp thêm **2.254.844 bản ghi**. Lần chạy lại thêm **0 dòng**. Hai ca dữ liệu sai đã bị từ chối. Pipeline tự thực hiện các bước sau khi người dùng chạy lệnh. [Ảnh P1](evidence-14ff2db/P1-nap-thang-07.png) · [Biên nhận](evidence-14ff2db/P1-bien-nhan.json) · [Chạy lại](evidence-14ff2db/p1-rerun-comparison.json) · [Ca đầu vào lỗi](evidence-14ff2db/p1-rejected-inputs.json)
- **P2 · Đối chiếu kỳ báo cáo và kỳ hiệu lực.** D4 có **725/153.693 lượt lệch kỳ (0,47%)** trong 03–07/2025. Riêng kỳ báo cáo 07/2025 có **132 lượt** mang kỳ hiệu lực 07/2023. Dùng ví dụ này để giải thích việc chọn kỳ theo câu hỏi nghiệp vụ. Nguyên nhân chênh lệch chưa được xác minh. **13 ca D4 đều khớp** trong bộ 34 ca SQL–DAX trên bản v18. [Ảnh D4](evidence-v18/D4-lech-ky.png) · [Bảng theo kỳ](evidence-14ff2db/P2-doi-chieu-ky.csv) · [Chi tiết nhóm lệch](evidence-14ff2db/P2-nhom-lech-ky.csv) · [Đối soát SQL–DAX](evidence-v18/DAX-SQL-v18.json)

Hai kết quả có thể trình bày để thầy xét mục điểm bổ sung. Điểm do thầy quyết định. Ca tổng duyệt cần nối được lần nạp kỳ 07, Refresh bản Power BI kết nối PostgreSQL và thao tác truy ra 132 lượt lệch kỳ trong D4.

## Ai tự thêm phần nào vào slide chung?

| Thành viên | Phần cần chuẩn bị |
| --- | --- |
| **TV1** | Đăng link slide chung ở checklist, tự thêm phần bài toán và yêu cầu, thống nhất thuật ngữ và số liệu, rà thứ tự và chốt bản nộp. |
| **TV2** | Tự thêm C03–C05 về nguồn, ERD/mapping và EDA. Bổ sung ví dụ quy mô một kỳ, trường đích OLAP trên ERD và histogram lương kèm phạm vi, cỡ mẫu. [PR #74](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/74) |
| **TV3** | Tự thêm kiến trúc, ETL, mô hình kho, benchmark kỹ thuật và phần nạp P1. Ghi máy, phiên bản và lượt đo tương ứng với số dùng trên slide. [PR #72](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/72) |
| **TV4** | Tự thêm câu chuyện D1–D3 và giải thích D4. Dùng bản G5 v18 ở trên khi lấy ảnh và số liệu để ghép slide. [PR #71](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/71) |
| **TV5** | Tự thêm phần QA, benchmark độc lập và bài học dựa trên kết quả mình đã chạy. Ghi ca, phiên bản, kết quả thực tế và ảnh hoặc log tại các mục QA. [Nghiệm thu Power BI #70](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/70) |

Sau khi thêm phần của mình, mỗi thành viên ghi **số slide hoặc link tới phần đã ghép** ở [checklist #73](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/73).
