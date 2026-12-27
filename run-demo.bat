@echo off
chcp 65001 >nul
echo ========================================================
echo       KHỞI CHẠY HỆ THỐNG VIVACODE (DEMO NCKH)
echo ========================================================
echo.

powershell -ExecutionPolicy Bypass -File "%~dp0scripts\start-demo.ps1"

