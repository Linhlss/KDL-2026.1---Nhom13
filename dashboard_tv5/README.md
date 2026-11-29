# Biểu đồ tiến độ TV5

Mở `dist/index.html` trong trình duyệt để xem bản chụp tiến độ, lọc tuần và đọc bằng chứng. Đây là biểu đồ tiến độ của nhóm; yêu cầu công bố báo cáo Power BI được theo dõi riêng.

L5-01/L5-02 đã được TV1 nghiệm thu DONE/PASS ngày 29/11/2026. L5-03 hoãn, không tính PASS. Theo ba task tuần 1: 2/3 = 66,7%; theo chín task tuần 1–3: 2/9 = 22,2%. Hai task hiện làm của tuần 1 đã đạt đủ; chế độ kiểm chứng kỹ thuật thể hiện riêng 2/2.

Nguồn: tracker tại thư mục gốc và [xác nhận TV1](../evidence/TV5_week1/TV1_acceptance_20261129.md). Không đổi trạng thái các việc tuần sau dựa trên audit nguồn.

Sau khi thay đổi tracker hoặc bằng chứng, chạy từ thư mục gốc:

```sh
python dashboard_tv5/update_review.py
python tests/verify_tv5_week1_package.py
python dashboard_tv5/update_review.py
python evidence/TV5_week1/update_manifest.py
```

Lượt refresh thứ hai cập nhật nội dung kiểm tra hồ sơ sau khi verifier ghi kết quả. Việc xác nhận nghiệm thu phải có nguồn trực tiếp và đúng task; chương trình không tự tạo xác nhận của thành viên.
