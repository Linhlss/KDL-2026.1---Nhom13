# Ma trận nghiệm thu C01–C11 — TV5

Cập nhật 2026-11-29T11:26:49.152048+07:00. **Ma trận được lập đầy đủ không có nghĩa 11 tiêu chí đã đạt.** Cxx là cách nhóm tổ chức minh chứng, không phải điểm do giảng viên chấm. Owner QA: TV5; người chốt: TV1 với các owner liên quan.

Nguồn: Đề cương V3 mục 3/15, phân công V3 mục 10, test plan Q01–Q15. Dữ liệu máy đọc đủ điều kiện/owner/evidence/gap: [qa_acceptance_matrix.csv](qa_acceptance_matrix.csv).

| Mã | Nội dung / owner sản phẩm | Test | Trạng thái hiện tại | Phần chưa đủ |
|---|---|---|---|---|
| C01 | Quy trình nghiệp vụ / TV1 | Q15 | NOT_RUN | Hồ sơ tồn tại; chưa kiểm đủ nội dung C01 trong gói QA nguồn tuần 1. |
| C02 | Requirement / TV1;TV4 | Q12;Q15 | NOT_RUN | Chưa nghiệm thu yêu cầu và dashboard thực tế. |
| C03 | Nguồn/quy mô/Dictionary / TV2 | Q01;Q02;Q03;Q09 | PARTIAL | Đã audit 12 file và nghĩa/đo 64 mục; codebook lịch sử và taxonomy/dataflow toàn bộ chưa nghiệm thu. |
| C04 | ERD nguồn/PK/FK / TV2;TV3 | Q04;Q05 | NOT_RUN | Chỉ kiểm nguồn không có employee_id; DB và mỗi quan hệ chờ QA tuần 2. |
| C05 | EDA / TV2 | Q03;Q09 | PARTIAL | DQ nguồn đã so độc lập; thống kê EDA/association chưa được TV5 kiểm lại. |
| C06 | Kiến trúc DW / TV3 | Q11 | NOT_RUN | Chưa đối chiếu toàn bộ sơ đồ với deployment đang chạy. |
| C07 | ETL / TV3 | Q02;Q06;Q07;Q08;Q09;Q10 | PARTIAL | Nguồn đã có số kỳ vọng độc lập; chưa chạy ETL TV5 trong tuần 1. |
| C08 | Dimension / TV4;TV3 | Q11 | NOT_RUN | Chưa nghiệm thu Dimension TV5. |
| C09 | Mô hình OLAP / TV4;TV3 | Q05;Q10;Q11 | NOT_RUN | Chưa kiểm mô hình/database TV5. |
| C10 | Dashboard/BI / TV4 | Q06;Q07;Q12;Q13 | NOT_RUN | Công bố hoãn theo người dùng; không phải FAIL tuần 1. BI/DAX vẫn chờ giai đoạn tương ứng. |
| C11 | Tổng kết/hiệu năng/hồ sơ / TV5 | Q14;Q15 | NOT_RUN | Test plan và sổ lỗi đã tạo; chưa benchmark hay nghiệm thu gói nộp cuối kỳ. |

## Điều kiện chuyển PASS

Mỗi tiêu chí cần test đã thực chạy đúng phạm vi, expected/actual, hash/kỳ/filter, evidence và reviewer. File hiện diện hoặc chủ task tự báo 100% không tự được tính nghiệm thu. Không ký thay TV1, không tự sửa kết quả owner.

L5-01 là **sản phẩm kế hoạch QA**, đã được TV1 nghiệm thu DONE/PASS ngày 29/11/2026 sau khi đủ 15 test và 11 tiêu chí. [Nguồn xác nhận](../evidence/TV5_week1/TV1_acceptance_20261129.md). C11 của toàn môn còn benchmark/lessons/release, nên không được đổi C11 thành PASS chỉ vì test plan đã xong.

Q13/L5-03 chuyển tới cuối dự án theo quyết định người dùng. Công bố chưa PASS; thay đổi lịch không làm ảnh hưởng việc bàn giao tuần 1.
