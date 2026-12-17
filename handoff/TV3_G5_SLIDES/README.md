# TV3 — C06–C07 và P1, slide 45–69

Bản slide sửa ngày **17/12/2026** theo [review TV1 tại PR #76](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/76#issuecomment-7800348527), giữ dải 45–69 của [dàn ý 110 slide](../G5_SLIDES/Ke_hoach_110_slide.md) ở `main` **00c4c6e**. [Bảng phản hồi từng slide](review_response_20261217.md) ghi thay đổi và mục còn chờ. Báo cáo chung chưa freeze và các bước tiếp nhận trong bảng dưới vẫn chờ người phụ trách.

## Xem sản phẩm

| Tệp | Mục đích |
|---|---|
| [PowerPoint 25 trang](TV3_G5_C06_C07_P1_45_69.pptx) | Bảng, chữ và sơ đồ có thể chỉnh sửa; có Notes và Sources từng trang |
| [PDF 25 trang](TV3_G5_C06_C07_P1_45_69.pdf) | Xem nhanh nội dung và bố cục |
| [Word C06–C07](TV3_C06_C07_G5_20261216.docx) | Phần kỹ thuật để ghép báo cáo; giữ cấu trúc bản cũ, cập nhật bằng chứng G5 |
| [Kịch bản mục tiêu 8 phút](speaker_script_8min.md) | 7 trang chính 45, 48, 50, 55, 59, 63, 66; tổng 480 giây |
| [Ma trận bao phủ 25 trang](slide_coverage.csv) | Ghép từng yêu cầu dàn ý với nội dung và nguồn đã làm |
| [Câu hỏi và trả lời kỹ thuật](faq.md) | Grain, lineage, timing, rollback và giới hạn số đo |
| [Runbook demo/restore](../../docs/TV3_g5_demo_runbook.md) | Dựng từ nguồn, restore đúng dump, Refresh và lưu actual |
| [Bằng chứng kỹ thuật mới](../../reports/TV3_G5_20261216/technical_evidence.json) | Mẫu dòng thật, đối soát tháng 04 và restore dump G5 ngày 16/12 |
| [Biểu tiếp nhận](recipient_acceptance.csv) · [Hai lượt tập](rehearsal_actuals.csv) | Mẫu chưa điền actual; giữ PENDING/NOT_RUN tới khi người thực sự chạy xác nhận |
| [Manifest](release_manifest.json) · [SHA-256](SHA256SUMS) | Phiên bản nguồn và checksum của gói |

Deck dùng **mẫu A xanh navy, Arial, 16:9**. Lần sửa này nhập đúng bản PPTX `7de9272` mà TV1 đã review, giữ 25 trang và các master/layout, sửa nội dung theo từng góp ý. Không thêm bìa ngoài dải 45–69. Số ở đầu trang là số trong bài chung; số trang nội bộ PowerPoint là 1–25. Dấu ★ nhận diện 7 trang nói chính; 18 trang còn lại để tham khảo. Thời lượng 480 giây là kế hoạch, chưa phải kết quả diễn tập. Nếu thao tác nằm trong cùng 8 phút, TV1 có thể chọn phương án 7 phút 15 giây nói và 45 giây thao tác, sau đó đo lại khi tập.

## Căn cứ và phạm vi đã kiểm

Ngày 16/12 TV3 đọc lại kho đã dựng sạch ngày 13/12 và restore dump `handoff/G5_REPORT/workforce_g5_extensions.dump` vào DB tạm. Cả **8 bảng khớp mọi cột nghiệp vụ theo khóa tự nhiên**; khi so giữa gói thì bỏ surrogate agency/category. Hai dump có checksum khác nhau, trong từng gói giữ khóa/FK đồng bộ. Dump G5 chọn bảng không có `CREATE SCHEMA`, nên hướng dẫn đã bổ sung tạo `dw` và `mart` trước restore. Đây là kiểm dữ liệu PostgreSQL trên Mac TV3, chưa thay cho Refresh/DAX trên Windows.

Nguồn gồm 15 file, 11.436.134 dòng qua năm kỳ 03–07/2025. July thêm 2.254.844 bản ghi ba họ; headcount July là 2.224.444. Mẫu lineage và số trước–sau ở các trang 48, 53, 61–63 được truy vấn thật ngày 16/12. Mã ETL/DDL không thay đổi trong đợt biên soạn này; lịch sử chạy sạch, rerun, kiểm chất lượng và fixture được dẫn đúng [hồ sơ 13/12](../../evidence/TV3_week5/run_20261213/).

Benchmark **13/12/2026 trên máy TV3**: Apple M3 Pro, 11 logical CPU, 18 GiB RAM, macOS 27.0, PostgreSQL 18.7. Một warm-up và ba lượt đo/biến thể, median, không reset cache. K01 Fact/Mart 254.220/0.050 ms; Separations trước/sau index 6.309/1.085 ms; Employment 218.453/215.270 ms. Index thử nghiệm đã gỡ. Không gắn các số này thành benchmark TV5 hoặc thời gian Refresh.

34 giá trị DAX v18 là hồ sơ cũ được tái sử dụng, có giới hạn nguồn/người thao tác; **332 ca SQL mới gồm 329 PENDING_TV4 và 3 SQL_ONLY**. Không dùng đối chiếu cũ để xác nhận actual DAX mới.

## Những việc cần người phụ trách hoàn tất

| Việc | Người phối hợp | Trạng thái |
|---|---|---|
| Chốt máy demo, cấu hình, đường dẫn và cổng kết nối | TV1/nhóm | PENDING |
| Restore/dựng đầy đủ trên máy nhận, rerun và lưu log | Người nhận/TV4/TV5, TV3 hỗ trợ | PENDING |
| Refresh N17 trên Windows và thu actual SQL–DAX cùng version | TV4, TV3 đối chiếu | PENDING |
| QA và benchmark do TV5 tự chạy | TV5 | PENDING |
| Ghép TV3 vào file slide chung, lưu link và kiểm lại liên kết | TV3/TV1 | PENDING — chưa có link chung |
| Tập hai lượt thật, ghi actual và sửa thời lượng | TV3/nhóm | NOT_RUN |
| Xác nhận bản cuối và freeze | TV1 | PENDING |

Các trang 68–69 giữ ghi chú đỏ cho bước chưa xác nhận. Chỉ cập nhật sau khi có bằng chứng tương ứng. Không đổi nhãn issue REVIEW/TODO thay người nghiệm thu.

## Ghép vào bài chung

TV1 dùng Keep Source Formatting khi chèn 25 trang này sau trang 44, kiểm số 45–69, font Arial và Notes. Thay các ghi chú chờ ở 68–69 bằng cấu hình/ảnh/log thật sau nghiệm thu. Không thêm bìa phụ làm lệch số của TV4 bắt đầu 70. Báo cáo Word ghép vào C06–C07; đối chiếu version và liên kết sau ghép. Lưu file chung và SHA/commit trong `recipient_acceptance.csv`.

## Chạy lại kiểm gói

```sh
python3 evidence/TV3_g5_slides/build_content.py
python3 evidence/TV3_g5_slides/build_handoff.py
python3 evidence/TV3_g5_slides/verify_delivery.py
```

Hai lệnh đầu tái tạo nguồn nội dung, kịch bản và **reset biểu actual về mẫu trống**; chỉ dùng trước khi biểu đã có kết quả. Kiểm gói dùng `pypdf` và `lxml` trong runtime Python; chạy `--write-manifest` khi chủ động tạo phiên bản mới, mặc định chỉ kiểm và không ghi đè checksum. Builder PPTX cần Artifact Tool, biến `RUNTIME_NODE_MODULES`, `PRESENTATIONS_SKILL_DIR`, `RUNTIME_PYTHON`; dùng `BUILD_REVISION` mới cho mỗi lần finalization. Builder lấy bản gốc bằng `git show 7de9272:...` khi chưa có bản lưu private. PDF xuất từ PPTX đã kiểm bằng LibreOffice. Nguồn: [build_content.py](../../evidence/TV3_g5_slides/build_content.py), [build_slides.mjs](../../evidence/TV3_g5_slides/build_slides.mjs), [build_report.py](../../evidence/TV3_g5_slides/build_report.py). Raw, config và credential không nằm trong gói.
