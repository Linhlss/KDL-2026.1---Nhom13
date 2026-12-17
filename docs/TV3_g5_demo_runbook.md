# TV3 G5 — dựng lại, restore và đối chiếu bản trình bày 45–69

Bản ngày 16/12/2026, nền `main` 00c4c6e. [Bộ 25 slide và trạng thái bàn giao](../handoff/TV3_G5_SLIDES/README.md). Máy demo, lượt Refresh Windows, kết quả người nhận/TV5 và freeze vẫn cần người phụ trách xác nhận.

## Chọn đúng phạm vi

| Mục đích | Gói / lệnh | Bằng chứng đã có |
|---|---|---|
| Dựng kho đầy đủ từ 12 baseline rồi nạp July | [Runbook TV3 tuần 5](TV3_week5_runbook.md), `reproduce_week5.py` | TV3 đã chạy sạch ngày 13/12; 15 file, 11.436.134 dòng |
| Restore model G5 N17 hiện hành | `handoff/G5_REPORT/workforce_g5_extensions.dump` | TV3 restore vào DB tạm ngày 16/12; 8 bảng nghiệp vụ khớp kho đã dựng |
| Restore aggregate TV3 tuần 5 | `handoff/TV3_WEEK5/workforce_g5_aggregate.dump` | 3 Dim + 5 Mart, có schema trong dump; đã restore kiểm |
| Chỉ dựng cấu trúc kho | `handoff/TV3_WEEK5/workforce_g5_schema.sql` | 23 bảng, 1 view, 1 function, 4 sequence; chưa có dữ liệu |

Hai dump aggregate có SHA khác nhau. Bản G5 dùng cho N17 là dump chọn bảng **không chứa CREATE SCHEMA**. Bản TV3 có schema sẵn. [Đối chiếu ngày 16/12](../reports/TV3_G5_20261216/technical_evidence.json) so mọi cột nghiệp vụ của 8 bảng theo khóa tự nhiên, bỏ surrogate agency/category khi so giữa hai gói. Trong từng gói, giữ nguyên khóa và FK đồng bộ.

## Chuẩn bị lần chạy trên máy demo

TV1/TV4/TV5 ghi máy/OS, CPU/RAM, PostgreSQL, Power BI Desktop, commit code/report, dump SHA và người thực sự chạy. Chọn một cấu hình PostgreSQL trên máy nhận rồi sửa kết nối model theo cấu hình đó. Cấu hình repository của bản N17 đang là `127.0.0.1:55413`, DB `workforce_g5_extensions`; lượt TV3 local dùng cổng 5432, không được ghi thành cùng một môi trường.

Để dựng toàn bộ nguồn, dùng Python và dependency đã khóa, config local không commit, PostgreSQL CLI trong PATH và DB/output chưa tồn tại:

```sh
.venv/bin/python -u evidence/TV3_week5/reproduce_week5.py --config configs/.env --raw-dir data/raw --database tv3_w5_demo_01 --output .qa/TV3_demo_01 --operator "TEN_NGUOI_THUC_SU_CHAY"
```

PowerShell thay `.venv/bin/python` bằng `.\.venv\Scripts\python.exe`. Raw và cache cùng volume hỗ trợ hard link. Lệnh từ chối DB/output đã có; giữ nguyên log FAIL rồi sửa nguyên nhân và dùng tên mới. Không đưa fixture vào DB demo. Phiên bản nguồn July thay đổi phải được review, không sửa checksum để ép nhận file.

## Restore G5 N17 đúng cách

Kiểm SHA trước: G5 hiện hành `0ec477644e93edbb857ed66bbac3eddb17d509d5769aa9a8c37dcca136b245bc`. Dùng PostgreSQL CLI tương thích dump, ưu tiên major 18 đã kiểm. Credential đọc từ môi trường/pgpass của máy nhận; các lệnh CLI dưới đây không tự đọc `configs/.env`.

Chạy **từng lệnh**, chỉ tiếp tục khi lệnh trước thành công. `createdb` báo DB đã tồn tại thì dừng, chọn DB mới và đổi tên kết nối Power BI tương ứng; không restore tiếp vào DB cũ.

```powershell
Get-FileHash handoff/G5_REPORT/workforce_g5_extensions.dump -Algorithm SHA256
createdb -h 127.0.0.1 -p 55413 -U postgres workforce_g5_extensions
psql -X -h 127.0.0.1 -p 55413 -U postgres -d workforce_g5_extensions -v ON_ERROR_STOP=1 -c "CREATE SCHEMA dw; CREATE SCHEMA mart;"
pg_restore -h 127.0.0.1 -p 55413 -U postgres --no-owner --no-privileges --exit-on-error -d workforce_g5_extensions handoff/G5_REPORT/workforce_g5_extensions.dump
psql -X -h 127.0.0.1 -p 55413 -U postgres -d workforce_g5_extensions -v ON_ERROR_STOP=1 -c "SELECT month_key,sum(headcount) FROM mart.workforce_monthly GROUP BY month_key ORDER BY month_key;"
```

Mac dùng `shasum -a 256` thay `Get-FileHash`; các lệnh PostgreSQL giữ nguyên, sửa host/port/user/DB theo máy nhận. Gói aggregate không chứa Staging/ODS/Fact nên không dùng để chứng minh đã chạy toàn bộ pipeline.

## Refresh và thao tác trên Power BI

Mở `bi/powerbi/g5/postgresql/Nhom13_G5_Ban_Chinh_N17.pbip` cùng các thư mục Report/SemanticModel trong đường dẫn ngắn trên Windows. Kiểm server và database ở Data source settings/Power Query, nhập credential local, Refresh và ghi thời gian thực đo cùng phiên bản Desktop. Bản offline dùng để xem dự phòng; không thay bằng chứng Refresh PostgreSQL.

| Ca trình diễn | Kỳ vọng |
|---|---|
| D1, T07 | K01 2.224.444, chênh −17.336 so T06 |
| D2, T07 | Accessions 7.760, Separations 22.640 |
| AF T04 | K01 170.447 |
| AA T04 | Số lượt bằng 0 khi đúng phạm vi ca tham chiếu |
| BO T05 thiếu kỳ trước | Phần so sánh BLANK, phân biệt với 0 |
| D4, report T07 và effective 07/2023 | 132 lượt; nguyên nhân lệch chưa được xác minh |
| P1 July lần đầu / lặp | 2.254.844 dòng thêm / 0, hai receipt riêng |

Lưu ảnh rõ trang, bộ lọc, số và report/dump version. Dùng công cụ [thu actual DAX](../evidence/TV3_week5/dax_handoff.py), giữ raw TSV và dump SHA. Hồ sơ 34 giá trị v18 được tái sử dụng riêng; 332 ca mới vẫn chờ actual tương ứng. TV5 tự chạy ít nhất 10 ca và ghi người chạy thật; không đổi kết quả TV3 thành QA độc lập.

## Benchmark và nghiệm thu

Dùng DB benchmark riêng, query cùng phiên bản, kiểm kết quả bằng nhau trước khi so thời gian. Mỗi biến thể một warm-up và ít nhất ba lượt đo, lưu từng actual, median, cache protocol, EXPLAIN và cấu hình. [Lượt TV3 13/12](../reports/TV3_week5_benchmark.md) là tham chiếu có phạm vi máy cụ thể; TV5 đo và ghi kết luận độc lập.

Hoàn tất tiếp nhận khi có: log dựng từ nguồn và rerun trên máy chọn; restore đúng phạm vi; Refresh và KPI trên cùng version; QA/benchmark TV5; phần TV3 đã ghép vào slide chung; hai lượt tập có thời gian thực tế. TV1 xác nhận freeze sau các bước đó. Mẫu ghi kết quả nằm trong [gói slide TV3](../handoff/TV3_G5_SLIDES/README.md).
