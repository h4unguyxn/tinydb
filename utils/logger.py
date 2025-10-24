import os
from datetime import datetime

# Đường dẫn file log
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "system.log")

def _write_log(level, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] [{level}] {message}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_line)

def log_info(message):
    print(f"[INFO] {message}")
    _write_log("INFO", message)

def log_error(message):
    print(f"[ERROR] {message}")
    _write_log("ERROR", message)
