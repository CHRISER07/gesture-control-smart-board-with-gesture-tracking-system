# Run Unified Desktop Application
# Single application with ALL features integrated

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Unified Gesture Control System" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Features Integrated:" -ForegroundColor Yellow
Write-Host "  ✓ PPT Controller (hand gestures)" -ForegroundColor White
Write-Host "  ✓ Smartboard (drawing + AI)" -ForegroundColor White
Write-Host "  ✓ Hand Tracking (servo control)" -ForegroundColor White
Write-Host ""

Write-Host "Starting application..." -ForegroundColor Green
Write-Host ""

# Run the unified app
python main_app.py

Write-Host ""
Write-Host "Application closed." -ForegroundColor Cyan
