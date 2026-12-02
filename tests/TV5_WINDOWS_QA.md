# TV5: lấy bản mới và chạy QA trên Windows

## 1. Việc cần làm ngay

TV5 lấy bản `main` mới, chạy kiểm trên Windows của mình rồi gửi **CSV, log và thông tin môi trường** cho TV1 review. Chưa cần viết thêm công cụ để bắt đầu lượt này.

Bộ chạy được thêm từ commit [`1ac6477`](https://github.com/Linhlss/KDL-2026.1---Nhom13/commit/1ac647728377a2a1522ade01cb81fb409deb30d5). Bản `main` nhận sau đó có thể có commit mới hơn; hãy ghi đúng HEAD thực tế, không yêu cầu HEAD phải bằng `1ac6477`.

**Phạm vi lượt này:** 11 kiểm hợp đồng của runner và ba nhóm regression G2 (`source`, `model`, `replay`) bằng dữ liệu thử tổng hợp. Chưa cần Parquet thật hoặc PBIX để chạy lượt này. Kết quả đã lưu trên macOS là đầu vào đối chiếu; không phải bằng chứng TV5 đã chạy Windows. [README bộ chạy](README.md) giải thích các trạng thái và mã thoát.

Các lệnh dưới chạy trong **cùng một cửa sổ PowerShell**, theo thứ tự. Nếu bước nào lỗi thì dừng và gửi lại bước/lỗi đó; không tiếp tục để lấy một kết quả PASS chưa đủ điều kiện.

## 2. Lấy code và chuẩn bị Python

### 2.1. Tạo bản clone QA riêng

Bản clone mới giữ nguyên thư mục và nhánh TV5 đang làm. Cần Git có sẵn trên Windows; nếu chưa có, nhờ TV3 hỗ trợ trước.

```powershell
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "Chưa tìm thấy Git; nhờ TV3 hỗ trợ cài trước."
}

$QaCheckout = Join-Path $env:USERPROFILE ("KDL-Nhom13-TV5-QA-" + (Get-Date -Format "yyyyMMdd-HHmmss"))
if (Test-Path $QaCheckout) { throw "Thư mục QA đã tồn tại; chưa chạy clone." }

git clone --branch main --single-branch https://github.com/Linhlss/KDL-2026.1---Nhom13.git $QaCheckout
if ($LASTEXITCODE -ne 0) { throw "Clone thất bại; gửi lại lỗi." }

Set-Location $QaCheckout
git rev-parse HEAD
git merge-base --is-ancestor 1ac647728377a2a1522ade01cb81fb409deb30d5 HEAD
if ($LASTEXITCODE -ne 0) { throw "Bản clone chưa chứa commit runner đã kiểm; gửi lại commit hiện tại." }
```

Lệnh `merge-base` thành công không in nội dung; điều kiện ở dưới sẽ báo lỗi nếu thiếu commit cần thiết. Các bước tiếp theo giữ trên `main` vừa clone.

### 2.2. Chuẩn bị môi trường Python riêng

```powershell
if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw "Chưa tìm thấy Python Launcher; nhờ TV3 hỗ trợ Python 3.12."
}

py -3.12 --version
if ($LASTEXITCODE -ne 0) { throw "Cần Python 3.12." }

py -3.12 -m venv .venv
if ($LASTEXITCODE -ne 0) { throw "Tạo môi trường Python thất bại." }

$Python = (Resolve-Path ".\.venv\Scripts\python.exe").Path
& $Python -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw "Cài thư viện thất bại; gửi lỗi cài đặt." }

& $Python -m pip check
if ($LASTEXITCODE -ne 0) { throw "Thư viện đang có lỗi phụ thuộc." }
```

Gọi trực tiếp Python trong `.venv` nên không cần activate hoặc thay execution policy. Không bật `-O`, `-OO` hoặc `PYTHONOPTIMIZE` vì các phép kiểm có dùng `assert`.

## 3. Xác nhận PostgreSQL QA và điền cấu hình

TV3 hỗ trợ TV5 xác nhận: server đang chạy, host, port, user, mật khẩu, quyền kết nối database `postgres` và quyền tạo database tạm. Đừng tự đoán các giá trị này.

```powershell
if (-not (Test-Path "configs/.env.qa.local")) {
    Copy-Item "configs/.env.example" "configs/.env.qa.local"
}

Start-Process notepad.exe -ArgumentList "configs/.env.qa.local" -Wait
```

Điền đúng thông tin TV3 cung cấp rồi lưu file:

```dotenv
PGHOST=127.0.0.1
PGPORT=5432
PGUSER=ten_user_QA
PGPASSWORD=mat_khau_cua_user_QA
```

`127.0.0.1:5432` áp dụng khi server QA chạy trên máy TV5 ở cổng mặc định. Nếu TV3 cung cấp địa chỉ/cổng khác thì dùng thông tin đó. Mật khẩu để trống chỉ khi server thực sự cho phép user đó kết nối không cần mật khẩu.

Trong pgAdmin, kết nối **đúng server và user trong file cấu hình** để kiểm hoặc nhờ TV3 kiểm giúp:

```sql
SELECT current_user AS qa_user, version() AS server_version;
SELECT rolcreatedb, rolsuper FROM pg_roles WHERE rolname = current_user;
```

Ít nhất một trong hai quyền `rolcreatedb` hoặc `rolsuper` phải đúng. Nếu chưa đủ quyền, gửi TV3 xử lý trước. Ghi lại phiên bản PostgreSQL server từ kết quả này; phiên bản ứng dụng pgAdmin không thay cho phiên bản server.

Ba nhóm regression tự tạo rồi xóa database tên `tv3_g2_check_*`. **Chỉ điền `PGDATABASE` hoặc tạo sẵn một database QA chưa đủ để chạy ba nhóm này.** Lượt này không cần tạo database để nạp Parquet thật.

Không gửi file `.env.qa.local`, mật khẩu hoặc ảnh có mật khẩu vào gói bằng chứng. File cấu hình và `.qa/` đã được Git bỏ qua.

## 4. Chạy kiểm và đọc kết quả

### 4.1. Tạo nơi lưu bằng chứng

Giữ nguyên cửa sổ PowerShell đang dùng:

```powershell
$Evidence = Join-Path $QaCheckout (".qa\TV5_Windows_" + (Get-Date -Format "yyyyMMdd-HHmmss"))
New-Item -ItemType Directory -Path $Evidence -ErrorAction Stop | Out-Null

git rev-parse HEAD | Set-Content -Encoding UTF8 (Join-Path $Evidence "commit.txt")
& $Python --version 2>&1 |
    Set-Content -Encoding UTF8 (Join-Path $Evidence "python-version.txt")
[System.Environment]::OSVersion.VersionString |
    Set-Content -Encoding UTF8 (Join-Path $Evidence "windows-version.txt")
```

### 4.2. Kiểm chính bộ chạy

```powershell
& $Python -m unittest discover -s tests -p test_run_qa.py -v 2>&1 |
    Tee-Object -FilePath (Join-Path $Evidence "runner-tests.txt")

$UnitExitCode = $LASTEXITCODE
$UnitExitCode | Set-Content (Join-Path $Evidence "runner-tests-exit.txt")

if ($UnitExitCode -ne 0) {
    throw "Kiểm bộ chạy chưa đạt; gửi log trước khi chạy tiếp."
}
```

Với bản runner `1ac6477`, kết quả mong đợi là **11 tests, OK, mã thoát 0**. Đây là kiểm chính chương trình điều phối, chưa phải ba nhóm regression PostgreSQL.

### 4.3. Chạy đủ ba nhóm regression

```powershell
& $Python tests/run_qa.py --output-root $Evidence 2>&1 |
    Tee-Object -FilePath (Join-Path $Evidence "qa-console.txt")

$QaExitCode = $LASTEXITCODE
$QaExitCode | Set-Content (Join-Path $Evidence "qa-exit.txt")

Write-Host "Ma thoat QA: $QaExitCode"
Write-Host "Thu muc bang chung: $Evidence"
```

Không thêm `--checks` ở lượt xác nhận đầu tiên: cần chạy đủ `source`, `model`, `replay`. `$LASTEXITCODE` được lưu ngay sau mỗi lệnh Python để không nhầm với mã thoát của lệnh khác.

`--output-root $Evidence` đặt thư mục của lượt chạy ngay trong gói bằng chứng riêng, thay vì phải tìm lượt mới nhất giữa nhiều thư mục QA. Mở File Explorer:

```powershell
Invoke-Item $Evidence
```

Bên trong có thư mục `TV5_Run_...` chứa `qa_summary.csv` cùng `source.log`, `model.log`, `replay.log` của các nhóm đã chạy. Nếu preflight không đạt thì CSV ghi NOT_RUN và không tạo log cho các nhóm chưa chạy.

| Kết quả thực tế | Kết luận đúng phạm vi |
|---|---|
| Ba dòng source/model/replay đều PASS, mã thoát tổng 0 | Ba nhóm regression bằng dữ liệu thử đạt trên Windows của TV5 |
| FAIL hoặc ERROR, mã thoát tổng 1 | Mở log tương ứng; phân biệt lỗi môi trường và lỗi phép kiểm |
| NOT_RUN, mã thoát 2 | Chưa thực thi được; xem config, thư viện hoặc thông báo preflight |
| RUNNING hoặc INTERRUPTED | Lượt chưa kết thúc; chưa được nghiệm thu |

Không đổi expected, xóa phép kiểm hoặc chép CSV của người khác để chuyển kết quả sang PASS. Không lấy một ảnh cuối màn hình thay cho CSV và log.

## 5. Gửi lại bằng chứng và việc tiếp theo

### Gói cần gửi TV1

Chụp một ảnh terminal lúc kết thúc. Ghi thêm phiên bản PostgreSQL server và kết quả kiểm quyền vào tin nhắn, hoặc gửi ảnh kết quả truy vấn không có mật khẩu.

Nén đúng thư mục bằng chứng đã tạo:

```powershell
$EvidenceZip = "$Evidence.zip"
Compress-Archive -Path (Join-Path $Evidence "*") -DestinationPath $EvidenceZip -ErrorAction Stop
Write-Host "Gui file nay cho TV1: $EvidenceZip"
```

ZIP chứa:

- `commit.txt`, thông tin Windows/Python;
- `runner-tests.txt` và mã thoát của kiểm runner;
- `qa-console.txt` và mã thoát QA tổng;
- thư mục lượt chạy với `qa_summary.csv` và các log đã tạo.

Đường dẫn bằng chứng được tạo mới dưới `.qa/`, không chứa config hoặc raw. Không nén toàn bộ repo, `.venv` hoặc thư mục `configs`.

Mẫu tin nhắn gửi TV1:

```text
Em đã chạy QA trên Windows.

Commit:
Windows / Python / PostgreSQL server:
Kiểm quyền kết nối postgres và tạo database tạm:
Kiểm runner: .../11 đạt; mã thoát:
source:
model:
replay:
Mã thoát QA tổng:
File ZIP bằng chứng:
Ảnh terminal:

Nếu có lỗi:
- Bước đang chạy:
- Thông báo lỗi:
- Log tương ứng:
```

Nếu có lỗi thì vẫn gửi bằng chứng hiện có, không cần tự sửa hết mới báo. Nếu dừng trước khi chạy regression, chỉ gửi phần đã có và nói rõ các nhóm còn NOT_RUN; đừng tạo log hoặc actual thay cho lượt chưa chạy.

### Sau khi lượt Windows này đạt

1. TV1 review ZIP và ghi nhận đúng phạm vi: **runner và ba nhóm regression bằng dữ liệu thử trên Windows**.
2. TV5 tiếp tục L5-04/L5-05: dùng Parquet thật đã có hoặc nhận từ TV2, so hash/phiên bản, kiểm pipeline G2 tháng 04 và PK/FK độc lập. [Quy trình replay dữ liệu thật](../handoff/TV3_G2/TV5_REPLAY.md) dùng bản `main` hiện hành và lưu bằng chứng riêng.
3. Khi TV4 bàn giao đúng PBIX, TV5 làm L5-06 để kiểm SQL–DAX, refresh và bộ lọc trên cùng dữ liệu/phiên bản.

Kết quả lượt này **không tự hoàn tất L5-04/L5-05/L5-06**, không nghiệm thu nạp đủ 12 file, business FK toàn nguồn, Power BI hoặc công bố. Public tiếp tục hoãn đến khi dự án hoàn thiện.

Tài liệu này hướng dẫn thao tác; chưa phải biên bản TV5 đã chạy Windows. Kết quả macOS đã kiểm nằm ở [hồ sơ runner](evidence/run_qa_20261130/README.md).
