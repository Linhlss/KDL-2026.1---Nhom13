# Biểu đồ tiến độ TV5

**Snapshot hiện tại ngày 30/11/2026:** toàn nhóm 30/92 task được nghiệm thu, tuần 1 20/21, tuần 2 10/22. [Biên bản tuần 2](../reports/Week2_acceptance_20261130.md). Phần TV5 giữ 2/17 task toàn kế hoạch (2/9 trong ba tuần đầu); việc người khác được nhận không cộng vào tiến độ TV5. Chạy thêm `python dashboard_tv5/update_team_progress.py` sau khi cập nhật tracker để làm mới tiến độ nhóm và SVG. Google Sheets/website đang xuất bản chưa thay đổi; public Power BI vẫn hoãn.

## Lịch sử các lần cập nhật

Sau review L1-01 ngày 30/11/2026: tracker nhóm **20/92 DONE**, tuần 1 **20/21 DONE**, còn L5-03 hoãn. Theo dõi thông báo/lịch chính thức #64 vẫn TODO; không suy tuần 1 được chốt thành C01–C11 hoặc public đã PASS. [Biên bản L1-01](../reports/L1_01_review_20261130.md). Snapshot repo cập nhật; Google Sheets và website đang xuất bản chưa đồng bộ trong phiên này.

Cập nhật nguồn tracker 30/11/2026: TV4 được chốt 3 task tuần 1, tổng nhóm 19/92 DONE, tuần 1 19/21. Review TV4 không tăng số task riêng của TV5; L5-03 vẫn hoãn public đến khi dự án hoàn thiện. [Biên bản](../reports/TV4_week1_review_20261130.md). Snapshot trong repo được cập nhật; website đang xuất bản và Google Sheets chưa đồng bộ trong phiên này.

Dashboard có mục **Kiểm tuần 1 của TV2 và TV3**: 9 đầu việc đều đã chốt trong phạm vi tuần 1. Hồ sơ TV5 ban đầu đạt 8/9; L2-02 được TV1/Codex kiểm bổ sung sau PR #62. Lọc TV2/TV3, mở bằng chứng từng task và tải CSV. Kết quả review được theo dõi riêng với 9 nhiệm vụ chính TV5; không tự cộng review vào phần trăm hoàn thành TV5.

Mở `dist/index.html` trong trình duyệt để xem bản chụp tiến độ, lọc tuần và đọc bằng chứng. Đây là biểu đồ tiến độ của nhóm; yêu cầu công bố báo cáo Power BI được theo dõi riêng.

L5-01/L5-02 đã được TV1 nghiệm thu DONE/PASS ngày 29/11/2026. L5-03 hoãn, không tính PASS. Theo ba task tuần 1: 2/3 = 66,7%; theo chín task tuần 1–3: 2/9 = 22,2%. Hai task hiện làm của tuần 1 đã đạt đủ; chế độ kiểm chứng kỹ thuật thể hiện riêng 2/2.

Nguồn: tracker tại thư mục gốc và [xác nhận TV1](../evidence/TV5_week1/TV1_acceptance_20261129.md). Không đổi trạng thái các việc tuần sau dựa trên audit nguồn.

Sau khi thay đổi tracker hoặc bằng chứng, chạy từ thư mục gốc:

```sh
python dashboard_tv5/update_review.py
python dashboard_tv5/update_upstream_review.py
python tests/verify_tv5_week1_package.py
python dashboard_tv5/update_review.py
python evidence/TV5_week1/update_manifest.py
```

Lượt refresh thứ hai cập nhật nội dung kiểm tra hồ sơ sau khi verifier ghi kết quả. Việc xác nhận nghiệm thu phải có nguồn trực tiếp và đúng task; chương trình không tự tạo xác nhận của thành viên.

Sau review PR #60/#61/#62 ngày 29/11: 9 task upstream DONE; L2-02 bổ sung Duty Stations đã kiểm đạt. L5-04/L5-05 ghi DOING do mới kiểm prototype/ERD, không tăng số task TV5 được nghiệm thu. [Quyết định](../reports/TV5_status_review_20261129.md).

Bản dữ liệu trong repo đã cập nhật sau review PR. Bản website đang xuất bản và Google Sheets chưa được ghi là đã đồng bộ trong phiên này. [Kết luận và phạm vi](../reports/PR_60_61_62_review_20261129.md).
