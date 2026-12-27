# VivaCode Runner Setup Script
Write-Host "=== VivaCode Runner Setup ===" -ForegroundColor Cyan

# Check Docker
$docker = Get-Command docker -ErrorAction SilentlyContinue
if (-not $docker) {
    Write-Host "ERROR: Docker not found. Please install Docker Desktop from https://www.docker.com/products/docker-desktop/" -ForegroundColor Red
    exit 1
}

# Check Linux containers
$osType = docker info --format "{{.OSType}}" 2>$null
if ($osType -ne "linux") {
    Write-Host "ERROR: Docker must be in Linux container mode." -ForegroundColor Red
    Write-Host "In Docker Desktop: Settings > General > Use the WSL 2 based engine" -ForegroundColor Yellow
    exit 1
}

# Build image
Write-Host "Building vivacode-python:local image..." -ForegroundColor Green
$projectRoot = Split-Path -Parent $PSScriptRoot
docker build -t vivacode-python:local "$projectRoot\backend\runner"
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Docker build failed." -ForegroundColor Red
    exit 1
}

Write-Host "SUCCESS: Runner image built. You can now start the backend." -ForegroundColor Green
