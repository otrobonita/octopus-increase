# Quick local healthcheck for Octopus Increase prerequisites and running host apps.
Write-Host "=== Octopus Increase Healthcheck ===" -ForegroundColor Cyan

# Check uv
if (Get-Command uv -ErrorAction SilentlyContinue) {
  Write-Host "[OK] uv: $(uv --version)" -ForegroundColor Green
} else {
  Write-Host "[MISSING] uv (install via: pip install uv)" -ForegroundColor Yellow
}

# Check ComfyUI on 127.0.0.1:8188
try {
  $resp = Invoke-WebRequest -Uri "http://127.0.0.1:8188/system_stats" -TimeoutSec 2 -UseBasicParsing
  if ($resp.StatusCode -eq 200) {
    Write-Host "[OK] ComfyUI responding on http://127.0.0.1:8188" -ForegroundColor Green
  }
} catch {
  Write-Host "[OFFLINE] ComfyUI not responding on http://127.0.0.1:8188" -ForegroundColor Yellow
}

# Check GIMP in PATH or standard Program Files
$gimp = Get-Command gimp -ErrorAction SilentlyContinue
if (-not $gimp) {
  $gimp = Get-ChildItem "C:\Program Files\GIMP 3\bin\gimp*.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
}
if ($gimp) {
  Write-Host "[OK] GIMP found: $($gimp.Source)$($gimp.FullName)" -ForegroundColor Green
} else {
  Write-Host "[CHECK] GIMP 3 not found in PATH or C:\Program Files\GIMP 3\bin\" -ForegroundColor Yellow
}
