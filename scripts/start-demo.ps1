# VivaCode Demo Startup Script
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "       ĐANG KHỞI CHẠY HỆ THỐNG VIVACODE (DEMO NCKH)     " -ForegroundColor Cyan
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host ""

$root = Split-Path -Parent $PSScriptRoot
$backendDir = Join-Path $root "backend"
$frontendDir = Join-Path $root "frontend"

$pythonCmd = "python"
$venvPython = Join-Path $root ".venv\Scripts\python.exe"
if (Test-Path $venvPython) {
    try {
        $testRun = & $venvPython -c "import sys; sys.exit(0)" 2>$null
        if ($LASTEXITCODE -eq 0) {
            $pythonCmd = $venvPython
        }
    } catch {}
}

# Kiểm tra Python
try {
    & $pythonCmd --version | Out-Null
} catch {
    Write-Host "[LỖI] Không tìm thấy Python trong PATH!" -ForegroundColor Red
    Write-Host "Vui lòng cài đặt Python (>= 3.10) và tích chọn 'Add Python to PATH'." -ForegroundColor Yellow
    Write-Host "Tải Python tại: https://www.python.org/downloads/" -ForegroundColor Yellow
    pause
    exit 1
}

# Tự động kiểm tra uvicorn / fastapi
$uvicornCheck = & $pythonCmd -c "import uvicorn, fastapi; print('OK')" 2>$null
if ($uvicornCheck -ne "OK") {
    Write-Host "Đang tự động cài đặt thư viện backend (FastAPI, Uvicorn)..." -ForegroundColor Yellow
    & $pythonCmd -m pip install -r "$backendDir\requirements.txt"
}

# Kiểm tra node_modules ở frontend
$nodeModulesDir = Join-Path $frontendDir "node_modules"
if (-not (Test-Path $nodeModulesDir)) {
    Write-Host "Chưa thấy frontend/node_modules, đang tự động chạy npm install..." -ForegroundColor Yellow
    Push-Location $frontendDir
    npm install
    Pop-Location
}

# Start backend
Write-Host "[1/2] Khởi động Backend API tại http://127.0.0.1:8000 ..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location '$backendDir'; Write-Host '--- VIVACODE BACKEND API SERVER ---' -ForegroundColor Cyan; & '$pythonCmd' -m uvicorn main:app --host 127.0.0.1 --port 8000"

# Wait for backend
Start-Sleep -Seconds 3

# Start frontend
Write-Host "[2/2] Khởi động Frontend tại http://127.0.0.1:8080 ..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location '$frontendDir'; Write-Host '--- VIVACODE FRONTEND DEV SERVER ---' -ForegroundColor Cyan; npm.cmd run dev"

Start-Sleep -Seconds 4
Start-Process "http://127.0.0.1:8080"
Write-Host ""
Write-Host ">>> Demo đã sẵn sàng! Ứng dụng đã mở tại http://127.0.0.1:8080 <<<" -ForegroundColor Green
Write-Host "Tài liệu API Swagger: http://127.0.0.1:8000/docs" -ForegroundColor Cyan

