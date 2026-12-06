# TV3 hỗ trợ model/SQL–DAX của TV4 — tuần 4

**Nguồn đã kiểm:** [PR #71](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/71), commit `74f05a31c1a8853cd57356c4a56ac255b75bba6a`. Đây là review mã TMDL/PBIP, không phải một lượt chạy DAX hoặc nghiệm thu giao diện Power BI. [Phạm vi KPI](../docs/02_kpi_dictionary.csv) và [quyết định mô hình](../docs/00_model_decisions.md) là căn cứ.

## Quan hệ và đầu vào

Tám quan hệ trong `relationships.tmdl` khớp gói 3 Dimension + 4 Mart: Month → bốn Mart; Agency → workforce/flows/category; Category → flows category. Không có quan hệ Fact–Fact hoặc Mart–Mart. Cấu hình import trỏ tới PostgreSQL `workforce_g3b_tv4`; chỉ cần nhận đúng dump/version, không đổi key hoặc grain ở backend.

[Biên bản máy đọc được](../handoff/TV3_FINAL/tv4_model_review.json) ghi SHA nguồn, tám cặp cột và hash patch. `git apply --check` PASS trên bản sao đúng ba tệp nguồn của PR71.

## Ba ca biên cần TV4 sửa và chạy lại

| Measure hiện tại | Vấn đề thấy từ mã | Bản sửa đã chuẩn bị |
| --- | --- | --- |
| `Prev Month Key` | Chọn MAX kỳ nhỏ hơn kỳ đang xét, có thể nhảy qua tháng lịch bị thiếu. Ví dụ dữ liệu chỉ có 03 và 05: sẽ lấy 03 làm kỳ trước của 05. | Tính chính xác tháng lịch trước bằng DATE/EDATE. `K01 Prev` trả BLANK nếu không có dữ liệu tháng đó. |
| `K08 Event Difference` | Điều kiện dùng `&&`: khi chỉ một nguồn BLANK, phép trừ có thể coi nguồn đó là 0. | Đổi sang `||`: thiếu một nguồn trả BLANK; hai nguồn có số thì lấy hiệu. |
| `K10 Official Coverage` | Chỉ chặn theo Month và cộng eligible/matched của các dòng VERIFIED/COMPLETE. Có thể gộp nhiều family/trường thành một tỷ lệ không đúng grain K10. | Yêu cầu đúng một Month, family và lookup_field; đúng VERIFIED/COMPLETE và eligible > 0. Chưa chọn phạm vi thì BLANK. |

Các tình huống trên là nhận xét từ mã, không được điền vào cột DAX actual như kết quả đã thực chạy. Dữ liệu bốn tháng liên tiếp hiện tại không tự kiểm được tình huống thiếu tháng ở giữa.

## Cách áp dụng và xác minh

Trên nhánh chứa đúng phiên bản PR71, TV4 xem rồi áp dụng [patch](../handoff/TV3_FINAL/tv4_dax_boundary_fixes.patch):

```sh
git apply --check handoff/TV3_FINAL/tv4_dax_boundary_fixes.patch
git apply handoff/TV3_FINAL/tv4_dax_boundary_fixes.patch
```

Nếu TV4 đã sửa tiếp, đối chiếu ba measure trước, không ép patch vào một phiên bản khác. Patch giữ nguyên bảng, lineageTag, format và grain; không yêu cầu đổi schema DB. TV4 cần tạo filter family/lookup_field cho phép đọc K10 đúng một phép kiểm.

TV4 chạy lại các ca đã có cùng bộ lọc, thêm ba ca biên trên và xuất giá trị DAX thật. Đối chiếu K03/K04/K10 theo đơn vị/độ làm tròn khai báo. TV5 chạy kiểm độc lập tại #39/#70; phần tooltip/drill-through/nhãn đang ghi chưa làm trong PR71 vẫn theo TV4.

## Bằng chứng MVP cũ

Đã đọc ảnh TV4 tại commit `a9f1b78791196ef1f5ad56cc05ce8c43fbced3ec` và chép **30 giá trị** có filter nhìn thấy: AF bốn tháng, tổng 03/04 và hai nhóm category tháng 04. [Đối chiếu](week4/historical_tv4_mvp/comparison.csv) khớp SQL; [manifest](week4/historical_tv4_mvp/manifest.json) giữ URL/hash ảnh và phương pháp đọc. K10 không được chép thành actual từng family/trường vì ảnh không thấy hai bộ lọc này. Bảng 283 ca cho bản mới vẫn giữ trạng thái PENDING tương ứng.
