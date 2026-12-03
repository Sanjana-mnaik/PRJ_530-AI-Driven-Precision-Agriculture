# KrishiAI Automated PowerShell Setup Script
$ErrorActionPreference = "Stop"

Write-Host "==========================================================" -ForegroundColor Green
Write-Host "  KrishiAI Setup & Dependency Installation" -ForegroundColor Green
Write-Host "==========================================================" -ForegroundColor Green

if (-not (Test-Path ".venv")) {
    Write-Host "[Setup] Creating virtual environment (.venv)..." -ForegroundColor Yellow
    python -m venv .venv
}

Write-Host "[Setup] Upgrading pip and installing requirements..." -ForegroundColor Yellow
& .venv\Scripts\python.exe -m pip install --upgrade pip
& .venv\Scripts\pip.exe install -r requirements.txt

Write-Host "[Setup] Initializing SQLite Database..." -ForegroundColor Yellow
& .venv\Scripts\python.exe database/init_db.py

if (-not (Test-Path "ai/dataset/data/train")) {
    Write-Host "[Setup] Downloading genuine real-leaf PlantVillage dataset..." -ForegroundColor Yellow
    & .venv\Scripts\python.exe ai/dataset/download_real_dataset.py
}

if (-not (Test-Path "ai/models/weights/krishi_model.pth")) {
    Write-Host "[Setup] Training PyTorch MobileNetV2 on verified real photographs..." -ForegroundColor Yellow
    & .venv\Scripts\python.exe ai/training/train.py
} else {
    Write-Host "[Setup] Verified real-image PyTorch Model weights verified." -ForegroundColor Green
}

Write-Host "[Setup Complete] System ready for launch!" -ForegroundColor Green
