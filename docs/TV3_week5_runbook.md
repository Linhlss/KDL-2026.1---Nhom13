# Runbook TV3 tuần 5 — G5 03–07/2025

Trạng thái: **TV3 đã kiểm kỹ thuật, chờ nghiệm thu nhóm**. Người dùng xác nhận chưa chốt máy demo, chưa có link slide chung và kết quả TV5. Không dùng log TV3 thay kết quả người nhận/TV5.

## 1. Chọn đúng gói và phiên bản

- G5 tích hợp làm nền: `c569c4cbb9354f39b80d58043ff0ee97334bb583`, hồ sơ Power BI v18 tích hợp TV4 `f3dfe8140ae282d72e893c98432e3be1cd6a3117`.
- Thành phẩm TV3 tuần 5: [danh mục bàn giao](../handoff/TV3_WEEK5/README.md), [dữ kiện phát hành](../reports/week5/final_data.json), [manifest dựng sạch](../evidence/TV3_week5/run_20261213/replay_manifest.json).
- Mapping TV2 chốt `a51177452aac0db9ecc735723b681446aacaa49e`; không tự thay bằng mapping ở nhánh mới hơn.
- Dump mới chỉ có **3 Dimension + 5 Mart**. Schema-only có **23 bảng + 1 view + 1 function + 4 sequence**, không có dữ liệu. Muốn đủ Staging/ODS/Fact phải dựng từ Parquet.
- Lượt đã kiểm: PostgreSQL **18.7**, Python **3.12.16**, các phiên bản trong `requirements.txt`. Dùng PostgreSQL CLI cùng major 18 để đọc dump; chưa có bằng chứng tương thích máy demo khác phiên bản.

## 2. Chuẩn bị máy nhận

Clone đầy đủ lịch sử Git và mở nhánh `main` (bộ kiểm mapping cần commit TV2 trong lịch sử). Cài PostgreSQL và đưa `psql`, `pg_dump`, `pg_restore` vào PATH. Tài khoản local cần quyền tạo DB. Chuẩn bị dung lượng cho kho đầy đủ và DB benchmark clone; TV3 quan sát còn trên 150 GiB khi chạy, chưa đo dung lượng tối thiểu.

Mac/Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp configs/.env.example configs/.env
.venv/bin/python etl/fetch_baseline.py --raw-dir data/raw
```

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item configs/.env.example configs/.env
.\.venv\Scripts\python.exe etl/fetch_baseline.py --raw-dir data/raw
```

Kiểm bộ tệp đã phát hành bằng `python evidence/TV3_week5/verify_release.py --output .qa/TV3_week5_package_check.json`. Checksum văn bản dùng xuống dòng LF. Checksum của dump, tệp Office và ảnh dùng nguyên byte.

Sửa `configs/.env` trên máy nhận: `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`. Không commit hoặc gửi nội dung mật khẩu. `--database` của lệnh bên dưới ghi đè `PGDATABASE`; các script đọc config nhưng không in mật khẩu. Baseline nhận từ mirror TV2 theo inventory và phải khớp SHA đã chốt. Raw và thư mục output cần cùng filesystem hỗ trợ hard link vì P1 tạo cache riêng bằng hard link; trên Windows dùng ổ NTFS cùng volume. Windows chưa được TV3 chạy lại trong lượt này.

## 3. Một lệnh dựng sạch và kiểm trọn phần TV3

Chọn tên DB **chưa tồn tại**, bắt đầu `tv3_w5_`, tối đa 43 ký tự; output cũng chưa tồn tại. Không đổi tên DB sản xuất thành tên thử nghiệm. Ví dụ Mac/Linux:

```sh
.venv/bin/python -u evidence/TV3_week5/reproduce_week5.py --config configs/.env --raw-dir data/raw --database tv3_w5_recipient_01 --output .qa/TV3_week5_recipient_01 --operator "TEN_NGUOI_THUC_SU_CHAY"
```

PowerShell dùng cùng tham số, thay phần đầu bằng `.\.venv\Scripts\python.exe`. Script chạy bốn bước: baseline → July OPM thật → mapping → final checks. Nó tạo DB nguồn mới, DB aggregate `_agg`, DB benchmark `_bench` và DB tạm restore/fixture; không reset DB có sẵn.

Lượt này discover catalog OPM trực tiếp, chỉ apply đúng July nếu đủ ba họ và version hiện hành khớp. Nếu OPM thay version thì dừng để review, không sửa hash để ép PASS. Chạy có thể mất nhiều chục phút do COPY, rebuild và fingerprint toàn dữ liệu. Xem log đang chạy; không khởi động lượt thứ hai vào cùng DB/output.

Kết quả kỳ vọng:

| Kiểm | Kỳ vọng |
|---|---|
| `replay_manifest.json` | `PASS_TV3_CLEAN_REPLAY` trên máy người chạy |
| `final/technical_manifest.json` | `PASS_TECHNICAL_DELIVERY` |
| Nguồn / dòng qua tầng | 15 / 11.436.134 |
| July nạp thêm / lần lặp | 2.254.844 / 0 |
| Quality / kiểm nối | 190 / 55 PASS |
| J06 | 105 PASS; 15 DAX PENDING |
| May / P1 lặp | 18/18 phạm vi không đổi mỗi lượt |
| P1 fixture | 10/10 PASS; có rollback lỗi họ thứ hai |
| Restore | 8 bảng aggregate giống chính xác; schema đầy đủ giống cấu trúc |
| SQL reference | 332 ca; 329 PENDING_TV4 + 3 SQL_ONLY |
| v18 | 34 SQL khớp giá trị ghi sẵn; không phải DAX live |

KPI theo report/snapshot month:

| Kỳ | K01 | K06 | K07 |
|---|---:|---:|---:|
| 202503 | 2.289.192 | 4.862 | 22.061 |
| 202504 | 2.271.969 | 7.153 | 24.088 |
| 202505 | 2.255.056 | 8.813 | 26.415 |
| 202506 | 2.241.780 | 9.954 | 19.947 |
| 202507 | 2.224.444 | 7.760 | 22.640 |

Đây là chứng cứ người chạy tự tạo; chỉ điền vai trò TV5 nếu TV5 thực sự chạy. Sau khi thành công, giữ nguyên toàn bộ output, ghi tên máy/OS/phiên bản/commit và chia sẻ receipt đã bỏ đường dẫn/mật khẩu riêng. `collect_release.py` dành cho người phát hành, chỉ chọn metadata/log và aggregate, không chọn raw/config.

Phạm vi fingerprint: metadata định danh nguồn (không gồm timestamp audit thay đổi theo lượt), cặp `file_id/source_row_ordinal` của Staging/ODS, toàn bộ cột nghiệp vụ và khóa của Dim/Fact/Mart. Raw nguồn được kiểm SHA riêng; không diễn giải fingerprint lineage là hash mọi cột raw trong DB.

## 4. Restore aggregate cho Power BI

Kiểm SHA trước. Mac: `shasum -a 256 handoff/TV3_WEEK5/workforce_g5_aggregate.dump`. PowerShell: `Get-FileHash handoff/TV3_WEEK5/workforce_g5_aggregate.dump -Algorithm SHA256`. So với file `.sha256` và [handoff_check.json](../evidence/TV3_week5/run_20261213/handoff_check.json).

Nạp thông tin kết nối PostgreSQL local vào môi trường/pgpass của máy nhận. Các lệnh CLI dưới đây **không tự đọc configs/.env**. Không đưa mật khẩu vào dòng lệnh.

```sh
createdb workforce_g5_tv3_w5
pg_restore --no-owner --no-privileges --exit-on-error --dbname workforce_g5_tv3_w5 handoff/TV3_WEEK5/workforce_g5_aggregate.dump
psql -X -v ON_ERROR_STOP=1 -d workforce_g5_tv3_w5 -c "SELECT month_key,sum(headcount) FROM mart.workforce_monthly GROUP BY month_key ORDER BY month_key;"
```

`createdb` phải thành công; nếu báo DB đã tồn tại thì dừng và chọn DB mới, không chạy restore nối tiếp vào DB cũ. Dump mới chứa schema DW/Mart nên không cần bước CREATE SCHEMA thủ công. Gói v18 cũ là table-selected và có cách restore khác, không trộn hai quy trình.

Trong Power BI Desktop Windows, dùng bản sao của [PBIP G5 chính kết nối PostgreSQL](../bi/powerbi/g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip). Đổi nguồn PostgreSQL của bản sao sang DB vừa restore (nguồn hiện hành là `127.0.0.1:55413/workforce_g5_extensions`), nhập tài khoản cục bộ, chạy Refresh, ghi thời gian và ảnh kết quả. Hồ sơ DAX v18 trong gói là bằng chứng đối chiếu lịch sử. Lượt TV3 trên Mac chưa kiểm refresh Power BI Desktop. Đối chiếu bảng KPI ở trên, D1–D3 và D4; K10 July BLANK theo chính sách reference. Nếu model đang gắn DB khác, không nhận kết quả làm actual cho dump này.

## 5. Chạy DAX và thu actual đúng phiên bản

Query sẵn nằm ở [reports/week5/dax_queries](../reports/week5/dax_queries/). Hoặc phát sinh vào thư mục mới:

```sh
.venv/bin/python evidence/TV3_week5/dax_handoff.py build --output-dir .qa/dax_queries_new
```

Mở DAX Query View trên đúng model đã refresh. Chạy batch D1_D3 (220 ca) và K10 model-only (109 ca); dùng Copy results lưu UTF-8 TSV ba cột `case_id`, `dax_value`, `dax_is_blank`. Query đọc measure thật, không chứa giá trị SQL kỳ vọng. Ghi commit 40 ký tự của bản report thực dùng và người thao tác. Thu từng batch:

```sh
.venv/bin/python evidence/TV3_week5/dax_handoff.py collect --batch D1_D3 --grid .qa/d1_d3_actual.tsv --dump handoff/TV3_WEEK5/workforce_g5_aggregate.dump --operator "TEN_NGUOI_CHAY" --report-commit REPORT_SHA_40_KY_TU --evidence "DUONG_DAN_ANH_VA_LOG_REFRESH" --output-dir .qa/dax_actual_d1_d3
```

Thay `--batch K10` cho batch còn lại, dùng output mới. Công cụ từ chối dump SHA sai, ca thiếu/trùng, số không hợp lệ hoặc BLANK có số. Nó giữ raw TSV + SHA và xuất actual/comparison/receipt. Không tự gán `TV5` từ tên file hoặc các giá trị v18 có sẵn. D4 có [34 ca đối chiếu ghi sẵn](../reports/week5/sql_dax_final.csv); kiểm lại giao diện D4 theo [checklist G5](../handoff/G5_TECHNICAL/dashboard_checklist.csv), lưu lọc, measure, số liệu và ảnh thực tế.

## 6. Phục hồi khi có lỗi và chốt bàn giao

Nếu một bước FAIL: giữ output và manifest, xác định log bước hỏng; không đổi FAIL thành PASS hoặc xóa bằng chứng. DB đã tồn tại không được dùng lại cho một lệnh clean replay. Sửa nguyên nhân rồi dùng DB/output mới. `run_final_checks.py --resume-from` chỉ phục vụ đúng ca v18 đã được kiểm fingerprint và các bước trước PASS; không dùng để bỏ qua lỗi ingest/P1.

Để phục hồi kho đầy đủ đã có: tạo full backup bằng `pg_dump --format=custom --no-owner --no-privileges --file FULL_BACKUP_LOCAL.dump DB_NGUON`; giữ file ngoài Git, ghi SHA, restore sang DB mới và kiểm lại. Schema-only của gói không phục hồi được dữ liệu Fact. Không drop/overwrite DB đang dùng; sau nghiệm thu, chủ máy tự quyết định dọn DB thử.

TV5 cần tự chạy ít nhất 10 ca SQL–DAX, ghi benchmark riêng trên máy của TV5 và receipt có người chạy. TV4 xác nhận refresh/live model, TV1 chốt máy demo, ghép tám slide TV3 vào slide chung và quyết định freeze. Dùng [mẫu biên bản tiếp nhận](../handoff/TV3_WEEK5/recipient_acceptance_template.csv); các dòng còn trống giữ PENDING. Trạng thái kỹ thuật TV3 không tự đóng các issue #57/#58 hoặc thay xác nhận này.
