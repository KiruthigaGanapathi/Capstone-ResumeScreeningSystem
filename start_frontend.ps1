# PowerShell script to start the frontend application

Write-Host "Starting Resume Screening Frontend (Streamlit)..." -ForegroundColor Green
Write-Host ""

# Check if in correct directory
if (-Not (Test-Path "frontend\app.py")) {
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
Write-Host "Starting Streamlit on http://localhost:8501" -ForegroundColor Green
Write-Host "Make sure backend is running on http://localhost:8000" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the application" -ForegroundColor Yellow
Write-Host ""

# Start Streamlit
cd frontend
python -m streamlit run app.py --server.port 8501
