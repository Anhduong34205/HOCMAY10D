import os
import zipfile
import time

ROOT_DIR = "."
OUT_ZIP = "vivacode-learn-chat.zip"

EXCLUDE_DIRS = {'__pycache__', '.pytest_cache', 'test_screenshots', '.lovable'}
EXCLUDE_EXTS = {'.pyc', '.pyo', '.pyd'}

def should_exclude(filename):
    if any(filename.endswith(ext) for ext in EXCLUDE_EXTS):
        return True
    if filename.endswith('.zip'):
        return True
    return False

def pack():
    t0 = time.time()
    total_files = 0
    total_uncompressed = 0

    if os.path.exists(OUT_ZIP):
        try:
            os.remove(OUT_ZIP)
        except:
            pass

    print(f"Đang nén toàn bộ dự án vào '{OUT_ZIP}' (bao gồm cả node_modules và .venv)...")
    
    with zipfile.ZipFile(OUT_ZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for root, dirs, files in os.walk(ROOT_DIR):
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS and not d.endswith('.egg-info')]
            for f in files:
                if should_exclude(f):
                    continue
                full_path = os.path.join(root, f)
                rel_path = os.path.relpath(full_path, ROOT_DIR)
                z.write(full_path, arcname=rel_path)
                total_files += 1
                total_uncompressed += os.path.getsize(full_path)
                if total_files % 3000 == 0:
                    print(f"  -> Đã nén {total_files} tệp...")

    size_mb = os.path.getsize(OUT_ZIP) / (1024 * 1024)
    duration = time.time() - t0
    print(f"\n========================================================")
    print(f"HOÀN TẤT ĐÓNG GÓI TOÀN BỘ DỰ ÁN!")
    print(f"Tệp tạo thành: {OUT_ZIP}")
    print(f"Tổng số tệp: {total_files} files")
    print(f"Dung lượng nén: {size_mb:.2f} MB (Dung lượng gốc: {total_uncompressed / (1024 * 1024):.2f} MB)")
    print(f"Thời gian nén: {duration:.2f} giây")
    print(f"========================================================")

if __name__ == "__main__":
    pack()

