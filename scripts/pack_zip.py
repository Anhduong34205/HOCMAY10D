import os
import zipfile
import time

ROOT_DIR = "."
EXCLUDE_DIRS = {'.venv', '__pycache__', '.pytest_cache', 'test_screenshots', '.lovable'}
EXCLUDE_EXTS = {'.pyc', '.pyo', '.pyd'}

def should_exclude_file(filename):
    if any(filename.endswith(ext) for ext in EXCLUDE_EXTS):
        return True
    if filename.endswith('.zip'):
        return True
    return False

def pack(out_path, include_node_modules=False):
    t0 = time.time()
    total_files = 0
    total_uncompressed = 0

    print(f"Bắt đầu đóng gói: {out_path} (include_node_modules={include_node_modules})...")
    with zipfile.ZipFile(out_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for root, dirs, files in os.walk(ROOT_DIR):
            # Lọc bỏ thư mục không cần thiết
            dirs[:] = [
                d for d in dirs 
                if d not in EXCLUDE_DIRS 
                and not d.endswith('.egg-info')
                and (include_node_modules or d != 'node_modules')
            ]
            for f in files:
                if should_exclude_file(f):
                    continue
                full_path = os.path.join(root, f)
                rel_path = os.path.relpath(full_path, ROOT_DIR)
                z.write(full_path, arcname=rel_path)
                total_files += 1
                total_uncompressed += os.path.getsize(full_path)

    size_mb = os.path.getsize(out_path) / (1024 * 1024)
    duration = time.time() - t0
    print(f"Xong {out_path}: {total_files} tệp | {size_mb:.2f} MB (gốc {total_uncompressed/(1024*1024):.2f} MB) trong {duration:.2f}s")
    return size_mb

if __name__ == "__main__":
    # 1. Đóng gói bản gọn nhẹ (Clean Source)
    pack("vivacode-clean-src.zip", include_node_modules=False)

    # 2. Xóa bản test cũ nếu có
    if os.path.exists("vivacode_full_test.zip"):
        try:
            os.remove("vivacode_full_test.zip")
        except:
            pass

    # 3. Đóng gói bản đầy đủ kèm node_modules (Full Offline)
    pack("vivacode-full-offline.zip", include_node_modules=True)

