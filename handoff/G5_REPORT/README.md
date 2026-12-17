# Bàn giao G5 để chuẩn bị báo cáo · Nhóm 13

**[Mở bản web G5 công khai](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/)** · Link chính để chia sẻ.

**Bản chính Power BI G5** có D1–D4, Chi tiết cơ quan và các trang tra cứu. Dữ liệu bao gồm các kỳ 03–07/2025. D1 có đường quy mô cuối tháng và cột chênh lệch so với tháng trước. Chọn một mốc hoặc một cột để lọc trang. Bản đồ có dữ liệu theo bang đến tháng 06/2025.

| Cần dùng | Tệp |
| --- | --- |
| Xem báo cáo hoặc lấy ảnh mới | [Dashboard tương tác](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/) · [Ảnh và PDF](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/ban-anh.html) |
| Mở hoặc chỉnh G5 trên Windows | [PBIP ngoại tuyến](../../bi/powerbi/g5/offline/Nhom13_G5_Ban_Chinh_N17.pbip) |
| Làm mới từ PostgreSQL | [PBIP kết nối PostgreSQL](../../bi/powerbi/g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip) |
| Khôi phục dữ liệu cho bản kết nối PostgreSQL | [Dump G5](workforce_g5_extensions.dump) · [Checksum](SHA256SUMS.txt) |

Clone hoặc giải nén toàn bộ repo vào thư mục có đường dẫn ngắn, rồi mở tệp PBIP trong Power BI Desktop trên Windows. Bản ngoại tuyến có dữ liệu tổng hợp trong mô hình. Chọn **Refresh** nếu lần mở đầu cần nạp lại mô hình.

Bản PostgreSQL dùng database `workforce_g5_extensions` tại `127.0.0.1:55413`. Tải [dump G5](workforce_g5_extensions.dump) và khôi phục vào một database mới trên PostgreSQL chạy ở cổng 55413. Chọn **Refresh** trong Power BI Desktop và nhập tài khoản PostgreSQL cục bộ.

```powershell
createdb -h 127.0.0.1 -p 55413 -U postgres workforce_g5_extensions
psql -X -h 127.0.0.1 -p 55413 -U postgres -d workforce_g5_extensions -v ON_ERROR_STOP=1 -c "CREATE SCHEMA dw; CREATE SCHEMA mart;"
pg_restore -h 127.0.0.1 -p 55413 -U postgres --no-owner --no-privileges --exit-on-error -d workforce_g5_extensions workforce_g5_extensions.dump
```

Chạy từng lệnh và chỉ tiếp tục khi lệnh trước thành công. Dump chọn bảng này cần schema `dw` và `mart` có sẵn. Nếu DB đã tồn tại, dừng và chọn tên DB mới thay vì restore nối tiếp vào bản đang dùng. Xem [runbook mở rộng G5](../../docs/12_g5_mo_rong.md), [runbook kho dữ liệu](../../docs/07_runbook.md) và [hướng dẫn demo TV3/N17](../../docs/TV3_g5_demo_runbook.md).

## Nội dung đưa vào phần mở rộng

- **P1 · Cập nhật kỳ từ OPM.** Phiên chạy dùng API để tìm kỳ, tải ba Parquet của 07/2025, kiểm dữ liệu rồi nạp thêm **2.254.844 bản ghi**. Lần chạy lại thêm **0 dòng**. Hai ca dữ liệu sai đã bị từ chối. Pipeline tự thực hiện các bước sau khi người dùng chạy lệnh. [Ảnh P1](evidence-14ff2db/P1-nap-thang-07.png) · [Biên nhận](evidence-14ff2db/P1-bien-nhan.json) · [Chạy lại](evidence-14ff2db/p1-rerun-comparison.json) · [Ca đầu vào lỗi](evidence-14ff2db/p1-rejected-inputs.json)
- **P2 · Đối chiếu kỳ báo cáo và kỳ hiệu lực.** D4 có **725/153.693 lượt lệch kỳ (0,47%)** trong 03–07/2025. Riêng kỳ báo cáo 07/2025 có **132 lượt** mang kỳ hiệu lực 07/2023. Dùng ví dụ này để giải thích việc chọn kỳ theo câu hỏi nghiệp vụ. Nguyên nhân chênh lệch chưa được xác minh. **13 ca D4 đều khớp** trong bộ 34 ca SQL–DAX trên bản v18. [Trang D4 hiện hành](https://g5-dwbi-nhom13-cap-nhat.beamymidge12.chatgpt.site/#d4) · [Bảng theo kỳ](evidence-14ff2db/P2-doi-chieu-ky.csv) · [Chi tiết nhóm lệch](evidence-14ff2db/P2-nhom-lech-ky.csv) · [Đối soát SQL–DAX](evidence-v18/DAX-SQL-v18.json)

Hai kết quả có thể trình bày để thầy xét mục điểm bổ sung. Điểm do thầy quyết định. Ca tổng duyệt cần nối được lần nạp kỳ 07, Refresh bản Power BI kết nối PostgreSQL và thao tác truy ra 132 lượt lệch kỳ trong D4.

## Ai tự thêm phần nào vào slide chung?

| Thành viên | Phần cần chuẩn bị |
| --- | --- |
| **TV1** | Đăng link slide chung ở checklist, tự thêm phần bài toán và yêu cầu, thống nhất thuật ngữ và số liệu, rà thứ tự và chốt bản nộp. |
| **TV2** | Tự thêm C03–C05 về nguồn, ERD/mapping và EDA. Bổ sung ví dụ quy mô một kỳ, trường đích OLAP trên ERD và histogram lương kèm phạm vi, cỡ mẫu. [PR #74](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/74) |
| **TV3** | Tự thêm kiến trúc, ETL, mô hình kho, benchmark kỹ thuật và phần nạp P1. Ghi máy, phiên bản và lượt đo tương ứng với số dùng trên slide. [PR #72](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/72) |
| **TV4** | Tự thêm câu chuyện D1–D3 và giải thích D4. Dùng bản chính G5 ở trên khi lấy ảnh và số liệu để ghép slide. [PR #71](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/71) |
| **TV5** | Tự thêm phần QA, benchmark độc lập và bài học dựa trên kết quả mình đã chạy. Ghi ca, phiên bản, kết quả thực tế và ảnh hoặc log tại các mục QA. [Nghiệm thu Power BI #70](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/70) |

Sau khi thêm phần của mình, mỗi thành viên ghi **số slide hoặc link tới phần đã ghép** ở [checklist #73](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/73).
