# PowerShell script to start the backend server

Write-Host "Starting Resume Screening Backend API..." -ForegroundColor Green
Write-Host ""

# Check if in correct directory
if (-Not (Test-Path "backend\app.py")) {
    Write-Host "Error: Please run this script from the project root directory" -ForegroundColor Red
    exit 1
}

# Check if Python is available
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Error: Python not found. Please install Python 3.9+" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Loading Hugging Face model (first run may take 2-5 minutes to download)..." -ForegroundColor Cyan
Write-Host "Model: google/flan-t5-base (~250MB)" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting FastAPI server on http://localhost:8000" -ForegroundColor Green
Write-Host "API Documentation: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start the server from project root (not backend folder)
python -m uvicorn backend.app:app --reload --host 0.0.0.0 --port 8000
