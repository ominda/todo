# Quick dev runner for project-service
$env:PYTHONUNBUFFERED = "1"
if (-not (Test-Path ".venv")) {
    Write-Host "Creating venv..."
    python -m venv .venv
}
Write-Host "Activating venv and installing requirements (if needed)..."
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Write-Host "Starting uvicorn on port 8003"
uvicorn app.main:app --reload --port 8003
