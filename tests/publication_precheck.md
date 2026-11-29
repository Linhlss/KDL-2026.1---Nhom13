# Precheck công bố Power BI — thực hiện cuối dự án

**Trạng thái: DEFERRED_BY_USER, 2026-11-29.** Người dùng quyết định bỏ qua việc công bố công khai của TV4 ở giai đoạn hiện tại; chỉ public khi hoàn tất toàn bộ. Không coi việc này là lỗi hoặc blocker tuần 1.

## Phân biệt chứng cứ

1. `docs/10_publish_feasibility.md` và `evidence/TV4_week1/` là hồ sơ cũ do TV4 tạo. Ảnh lỗi nói quản trị viên chưa cho tạo mã nhúng tại lần thử đó; không suy rằng mọi tài khoản trường đều bị chặn.
2. Lần kiểm trình duyệt trong cuộc hội thoại chỉ xác nhận tài khoản đang đăng nhập không có quyền quản trị Tenant settings. Đó không phải kết quả thử Publish to web của TV4 hoặc bằng chứng quyền publish hiện tại của mọi tài khoản.
3. Gói tuần 1 không xuất bản lại Power BI, không thay quyền tenant, không dùng website dashboard tiến độ thay yêu cầu Power BI public.

## Danh sách kiểm khi nhóm quyết định công bố

| ID | Bước | Expected | Actual hiện tại |
|---|---|---|---|
| PUB-01 | TV4 gửi version/hash PBIX và danh sách bảng/cột của public semantic model | Chỉ aggregate được phép; không raw/ODS/Fact mức bản ghi, lương hoặc dữ liệu riêng tư | DEFERRED |
| PUB-02 | Kiểm tenant/account cho phép tạo mã nhúng mới; nếu cần admin cấp đúng nhóm | Có quyền thực tế; không dựa vào đuôi email | DEFERRED |
| PUB-03 | TV4 tạo URL Publish to web cho đúng bản đã audit | URL public dùng được, đúng báo cáo | DEFERRED |
| PUB-04 | TV5 mở URL ở cửa sổ ẩn danh/thiết bị chưa đăng nhập | Báo cáo tải được, không yêu cầu login | DEFERRED |
| PUB-05 | Kiểm show data, export, download và dữ liệu model | Không lộ bảng/cột chi tiết không được phép; không coi ẩn visual là bảo vệ model | DEFERRED |
| PUB-06 | Lưu URL, thời gian, version, expected/actual, ảnh và kết luận | Có hồ sơ độc lập đủ để TV1 review | DEFERRED |

Khi chạy PUB-04, người thực hiện tự mở chế độ ẩn danh bằng UI và kiểm thực tế. Không ghi PASS chỉ vì URL mở được trong trình duyệt đã đăng nhập. Không chế tạo screenshot hoặc gán lại ngày cho ảnh cũ.

Nguồn hướng dẫn: [Microsoft Publish to web](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-publish-to-web), [Tenant export and sharing](https://learn.microsoft.com/en-us/fabric/admin/service-admin-portal-export-sharing#publish-to-web). Chỉ dùng các bước này lúc tới giai đoạn công bố, không yêu cầu mở quyền bây giờ.
