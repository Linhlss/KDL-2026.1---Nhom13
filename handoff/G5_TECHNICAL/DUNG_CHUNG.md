# Nhóm 13 · Mở bản Power BI D1–D3

Giải nén toàn bộ ZIP vào một thư mục và mở PowerShell tại đó. Giữ lại `demo_manifest.json`; trường `commit` ghi đúng phiên bản để cả nhóm kiểm chung.

Cần Power BI Desktop trên Windows, Python 3.12 và PostgreSQL 17 hoặc 18 trên `localhost:5432`. Thêm `psql` và `pg_restore` vào PATH. Dùng tài khoản PostgreSQL cục bộ có quyền tạo database ở lượt đầu. Có thể bỏ `--prompt-password` nếu máy đã dùng pgpass hoặc xác thực cục bộ.

```powershell
py .\handoff\G5_TECHNICAL\prepare_demo.py --user postgres --prompt-password --restore --output .\database-check.json
```

Lệnh kiểm đúng nội dung 7 bảng và checksum. Nếu máy có database khác cùng tên, dùng một cụm PostgreSQL thử nghiệm sạch trên cổng 5432. Lệnh bảo toàn dữ liệu của database có sẵn.

Mở `bi\powerbi\workforce_mvp_g3_d1\workforce_mvp_g3_d1.pbip`, chọn **Refresh** và nhập thông tin đăng nhập PostgreSQL của máy. Đo thời gian từ lúc bấm Refresh đến khi hoàn tất. D1–D3 dùng mốc refresh UTC ở chân trang. Để giữ gói gốc dùng chung, làm việc và lưu kết quả trong một bản sao nếu cần lưu Power BI sau khi thử.

## Kiểm kết quả trên cùng phiên bản

Sinh hai bộ truy vấn từ bảng SQL đã ghim.

```powershell
py .\handoff\G5_TECHNICAL\qa_dax.py build --output-dir .\qa
```

Trong **DAX Query View**, chạy `qa\D1_D3_176.dax`. Dùng nút **Copy** của lưới khi đủ 176 dòng, lưu UTF-8 thành `qa\D1_D3_actual.tsv`. Điền tên người trực tiếp chạy và giữ tệp TSV gốc.

```powershell
py .\handoff\G5_TECHNICAL\qa_dax.py collect --batch D1_D3 --grid .\qa\D1_D3_actual.tsv --operator "Tên người chạy" --evidence "qa/D1_D3_actual.tsv" --output .\qa\actuals.csv
py .\handoff\G5_TECHNICAL\qa_dax.py compare --batch D1_D3 --actuals .\qa\actuals.csv --output .\qa\expected_actual.csv
```

`K10_104_model_only.dax` dùng tương tự với `--batch K10`; K10 vẫn thuộc kiểm mô hình. Lưu ảnh D1–D3 và các bước trong [bảng kiểm giao diện](dashboard_checklist.csv) theo từng người chạy. Chạy truy vấn DAX và kiểm thao tác trên giao diện là hai lượt kiểm riêng.

## Mã nguồn ETL và kho dữ liệu

Gói chứa `Nhom13_G5.bundle` với cùng commit đã ghim. TV3/TV5 có thể clone ngay cả khi ngoại tuyến, rồi mở `handoff/G5_TECHNICAL/README.md` để dựng lại và kiểm kho. File Parquet lấy theo inventory từ nguồn của nhóm.

```powershell
git clone -c core.autocrlf=false .\Nhom13_G5.bundle .\Nhom13_G5
git -C .\Nhom13_G5 rev-parse HEAD
```
