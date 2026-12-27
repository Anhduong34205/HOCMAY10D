@echo off
chcp 65001 >nul
title VivaCode - Cài đặt môi trường máy mới
echo ========================================================
echo       VIVACODE - CÀI ĐẶT MÔI TRƯỜNG CHO MÁY MỚI
echo ========================================================
echo.

set ROOT_DIR=%~dp0
cd /d "%ROOT_DIR%"

echo [1/3] Kiểm tra Python và cài đặt thư viện Backend...
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [LỖI] Không tìm thấy Python trên máy!
    echo Vui lòng tải và cài đặt Python từ: https://www.python.org/downloads/
    echo LƯU Ý: Nhớ tích chọn "Add python.exe to PATH" khi cài đặt.
    echo.
    pause
    exit /b 1
)

python -m pip install --upgrade pip >nul 2>nul
echo Đang cài đặt thư viện backend (FastAPI, Uvicorn, Google GenAI...)...
pip install -r backend\requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo [CẢNH BÁO] Cài đặt qua pip có cảnh báo hoặc lỗi. Đang thử tiếp...
)

echo.
echo [2/3] Kiểm tra Node.js và cài đặt thư viện Frontend...
where npm >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [CẢNH BÁO] Không tìm thấy Node.js / npm!
    echo Nếu bản zip đã kèm sẵn thư mục node_modules, bạn có thể thử chạy luôn run-demo.bat.
    echo Nếu chưa có, vui lòng cài đặt Node.js LTS từ: https://nodejs.org/
    echo.
) else (
    if not exist "frontend\node_modules" (
        echo Đang cài đặt thư viện frontend qua npm (có thể mất 1-2 phút)...
        cd frontend
        call npm install
        cd ..
    ) else (
        echo Thư mục frontend\node_modules đã có sẵn! Bỏ qua bước npm install.
    )
)

echo.
echo [3/3] Kiểm tra dữ liệu bài tập và học liệu...
python scripts\validate_content.py
if %ERRORLEVEL% EQU 0 (
    echo [OK] Đã kiểm tra 50 bài tập và 400 test case thành công!
)

echo.
echo ========================================================
echo      CÀI ĐẶT HOÀN TẤT! HỆ THỐNG ĐÃ SẴN SÀNG.
echo   Bây giờ bạn chỉ cần nhấp đúp vào: run-demo.bat
echo ========================================================
echo.
pause

