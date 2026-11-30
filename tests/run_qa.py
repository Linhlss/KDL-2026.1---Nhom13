# tests/run_qa.py
import subprocess
import csv
import sys
import os
from datetime import datetime

# Tạo thư mục chứa log theo thời gian (tránh ghi đè)
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
log_dir = f".qa/TV5_Run_{timestamp}"
os.makedirs(log_dir, exist_ok=True)

# Đường dẫn file config của bạn
config_file = "configs/.env.qa.local"

# Danh sách các script cần chạy
scripts = [
    "tests/g2_source_checks.py",
    "tests/g2_model_checks.py",
    "tests/g2_replay_checks.py"
]

# Mở file CSV để ghi tổng hợp kết quả
csv_file = os.path.join(log_dir, "qa_summary.csv")
with open(csv_file, mode='w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(["Script", "Status", "Exit_Code", "Log_File"])

    print(f"--- BẮT ĐẦU CHẠY QA TỰ ĐỘNG ---")
    print(f"Log sẽ được lưu tại: {log_dir}\n")

    for script in scripts:
        print(f"Đang chạy: {script} ...")
        log_file = os.path.join(log_dir, os.path.basename(script) + ".log")
        
        # Chạy script (giả sử script dùng --config)
        with open(log_file, "w", encoding="utf-8") as log:
            result = subprocess.run(
                [sys.executable, script, "--config", config_file],
                stdout=log,
                stderr=subprocess.STDOUT
            )
        
        # Đánh giá kết quả
        if result.returncode == 0:
            status = "PASS"
            print(f" -> KẾT QUẢ: PASS")
        else:
            status = "FAIL"
            print(f" -> KẾT QUẢ: FAIL (Xem log để biết chi tiết)")
            
        # Ghi vào file tổng hợp
        writer.writerow([script, status, result.returncode, log_file])

print(f"\n--- HOÀN THÀNH ---")
print(f"Xem file tổng kết tại: {csv_file}")
