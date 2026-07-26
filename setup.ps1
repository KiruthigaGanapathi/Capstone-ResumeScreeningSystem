# Quick Setup Script for Resume Screening System

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Resume Screening System - Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python
Write-Host "[1/6] Checking Python installation..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Python not found. Please install Python 3.9+" -ForegroundColor Red
    Write-Host "  Download from: https://www.python.org/downloads/" -ForegroundColor Yellow
    exit 1
}

# Check Ollama
Write-Host "[2/6] Checking Ollama installation..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:11434/api/tags" -TimeoutSec 3 -ErrorAction Stop
    Write-Host "✓ Ollama is running" -ForegroundColor Green
    
    # Parse available models
    $models = ($response.Content | ConvertFrom-Json).models
    if ($models.Count -gt 0) {
        Write-Host "  Available models:" -ForegroundColor Cyan
        foreach ($model in $models) {
            Write-Host "    - $($model.name)" -ForegroundColor Gray
        }
    } else {
        Write-Host "⚠ No models found. You'll need to pull a model." -ForegroundColor Yellow
        Write-Host "  Run: ollama pull phi3" -ForegroundColor Cyan
    }
} catch {
    Write-Host "⚠ Ollama not running or not installed" -ForegroundColor Yellow
    Write-Host "  Download from: https://ollama.ai/download" -ForegroundColor Cyan
    Write-Host "  After installation, run: ollama pull phi3" -ForegroundColor Cyan
}

# Create virtual environment
Write-Host "[3/6] Setting up virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "✓ Virtual environment already exists" -ForegroundColor Green
} else {
    Write-Host "  Creating virtual environment..." -ForegroundColor Cyan
    python -m venv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Virtual environment created" -ForegroundColor Green
    } else {
        Write-Host "✗ Failed to create virtual environment" -ForegroundColor Red
        exit 1
    }
}

# Activate virtual environment
Write-Host "[4/6] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host "✓ Virtual environment activated" -ForegroundColor Green

# Install dependencies
Write-Host "[5/6] Installing dependencies..." -ForegroundColor Yellow
Write-Host "  This may take a few minutes..." -ForegroundColor Cyan
pip install -r requirements.txt --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Dependencies installed successfully" -ForegroundColor Green
} else {
    Write-Host "⚠ Some dependencies may have failed to install" -ForegroundColor Yellow
}

# Verify installation
Write-Host "[6/6] Verifying installation..." -ForegroundColor Yellow
$packages = @("fastapi", "uvicorn", "streamlit", "PyPDF2", "sentence-transformers")
$allInstalled = $true
foreach ($package in $packages) {
    $result = pip show $package 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✓ $package" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $package" -ForegroundColor Red
        $allInstalled = $false
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

if ($allInstalled) {
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "1. Ensure Ollama is running and has a model pulled:" -ForegroundColor White
    Write-Host "   ollama pull phi3" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "2. Start the backend (in a new terminal):" -ForegroundColor White
    Write-Host "   .\start_backend.ps1" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "3. Start the frontend (in another terminal):" -ForegroundColor White
    Write-Host "   .\start_frontend.ps1" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "4. Open your browser to:" -ForegroundColor White
    Write-Host "   http://localhost:8501" -ForegroundColor Cyan
    Write-Host ""
} else {
    Write-Host "⚠ Some packages failed to install." -ForegroundColor Yellow
    Write-Host "  Try running: pip install -r requirements.txt" -ForegroundColor Cyan
}

Write-Host "For detailed setup instructions, see SETUP.md" -ForegroundColor Gray
Write-Host ""
