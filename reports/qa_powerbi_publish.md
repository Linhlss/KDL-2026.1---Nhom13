# TV5 — Ghi nhận phạm vi kiểm công bố Power BI

Ngày: **2026-11-29**. Task: **L5-03**, liên quan **Q13/L5-12**. Owner: TV5 phối hợp TV4. Reviewer chính thức: TV1.

## Quyết định hiện hành

**DEFERRED_BY_USER — chuyển công bố công khai đến sau khi nhóm hoàn tất toàn bộ sản phẩm.** Đây là quyết định trực tiếp của người dùng trong cuộc hội thoại ngày 29/11/2026: “hãy bỏ qua việc publish công khai của TV4 ... làm xong hết mới cần phải public”. Quyết định này ưu tiên hơn lịch kiểm publish tuần 1 trong kế hoạch cũ.

Vì vậy, không cần giải quyết quyền tenant hoặc URL public để đóng gói hồ sơ QA nguồn tuần 1. **Không ghi FAIL/BLOCKED cho tuần 1 và không ghi PASS cho công bố.** Yêu cầu môn học về công bố cuối kỳ vẫn giữ; đây là đổi thời điểm, không phải xin miễn công bố hoặc xác nhận giảng viên chấp thuận phương án thay thế.

## Kết quả đã có và giới hạn

| Nguồn | Điều có thể xác nhận | Điều chưa thể suy ra |
|---|---|---|
| Tài liệu/ảnh TV4 cũ | TV4 ghi từng gặp thông báo quản trị viên phải bật tạo mã nhúng | Không kết luận mọi tài khoản trường đều bị chặn; không xác nhận trạng thái tenant hiện tại |
| Kiểm tài khoản trên Chrome trong hội thoại | Tài khoản đang đăng nhập chỉ thấy Support trong OneLake Govern Configurations, không có Tenant settings | Không đồng nghĩa tài khoản đó không được Publish to web; không phải test anonymous hoặc test tài khoản TV4 |
| Hồ sơ tuần 1 TV5 lần này | Đã lưu quyết định hoãn và checklist phải chạy cuối dự án | Chưa tạo URL mới, chưa kiểm anonymous/export/model public thực tế |

Không tái dùng ảnh cũ làm bằng chứng chạy mới. Không gán chữ ký cá nhân hoặc gọi dashboard tiến độ riêng tư là Power BI public.

## Kế hoạch khi sản phẩm hoàn tất

Thực hiện PUB-01…PUB-06 trong [publication_precheck.md](../tests/publication_precheck.md). TV4 chuẩn bị bản model aggregate và URL; TV5 kiểm độc lập anonymous/export; TV1 chốt nghiệm thu. Nếu lần thử sau vẫn bị chặn, khi đó mới ghi FAIL có ảnh/lệnh/thời gian thực và đề xuất admin hoặc phương án được giảng viên chấp thuận.

**Trạng thái L5-03 hiện tại:** chưa thực hiện public test, hoãn theo người dùng; không phải việc còn thiếu phải xử lý trong gói tuần 1 này.
