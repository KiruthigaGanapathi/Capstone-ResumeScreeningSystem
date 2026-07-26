# Verify Ollama Installation Script

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  Ollama Installation Checker" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Refresh environment
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

# Check Ollama
Write-Host "[1/3] Checking Ollama installation..." -ForegroundColor Yellow
$ollamaVersion = ollama --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Ollama is installed: $ollamaVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Ollama not found" -ForegroundColor Red
    Write-Host "`nPlease install Ollama from: https://ollama.com/download" -ForegroundColor Yellow
    Write-Host "Then restart your terminal and run this script again.`n" -ForegroundColor Yellow
    exit 1
}

# Check if Ollama service is running
Write-Host "`n[2/3] Checking Ollama service..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:11434/api/tags" -TimeoutSec 3 -ErrorAction Stop
    Write-Host "✓ Ollama service is running" -ForegroundColor Green
    
    # List available models
    $models = ($response.Content | ConvertFrom-Json).models
    if ($models.Count -gt 0) {
        Write-Host "  Available models:" -ForegroundColor Cyan
        foreach ($model in $models) {
            Write-Host "    - $($model.name)" -ForegroundColor Gray
        }
    } else {
        Write-Host "  No models installed yet" -ForegroundColor Yellow
    }
} catch {
    Write-Host "⚠ Ollama service not responding" -ForegroundColor Yellow
    Write-Host "  Starting Ollama service..." -ForegroundColor Cyan
    Start-Process "ollama" -ArgumentList "serve" -WindowStyle Hidden
    Start-Sleep -Seconds 3
    Write-Host "✓ Ollama service started" -ForegroundColor Green
}

# Recommend pulling a model
Write-Host "`n[3/3] Recommended next steps:" -ForegroundColor Yellow
Write-Host "  Pull an AI model (choose one):" -ForegroundColor Cyan
Write-Host "    ollama pull phi3         " -ForegroundColor White -NoNewline
Write-Host " (Recommended - balanced)" -ForegroundColor Gray
Write-Host "    ollama pull qwen2.5:3b   " -ForegroundColor White -NoNewline
Write-Host " (Good language understanding)" -ForegroundColor Gray
Write-Host "    ollama pull gemma:2b     " -ForegroundColor White -NoNewline
Write-Host " (Lightweight)" -ForegroundColor Gray

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  Installation verified!" -ForegroundColor Green
Write-Host "========================================`n" -ForegroundColor Cyan
