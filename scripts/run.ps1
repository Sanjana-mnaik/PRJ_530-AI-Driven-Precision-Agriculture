# KrishiAI Automated PowerShell Run Script
$ErrorActionPreference = "Stop"

if (-not (Test-Path ".venv")) {
    Write-Host "[Error] Virtual environment .venv not found. Running setup.ps1 first..." -ForegroundColor Red
    & .\scripts\setup.ps1
}

Write-Host "==========================================================" -ForegroundColor Green
Write-Host "  Starting KrishiAI Web Application Server" -ForegroundColor Green
Write-Host "  Access at: http://127.0.0.1:5000" -ForegroundColor Green
Write-Host "==========================================================" -ForegroundColor Green

& .venv\Scripts\python.exe run.py
