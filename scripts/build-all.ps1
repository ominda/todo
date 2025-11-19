# PowerShell script to build all Docker images for local development
param(
    [string]$Tag = "dev"
)

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

Write-Host "Building user-service..."
docker build -t "todo-user-service:$Tag" -f user-service/Dockerfile user-service

Write-Host "Building task-service..."
docker build -t "todo-task-service:$Tag" -f task-service/Dockerfile task-service

Write-Host "Building project-service..."
docker build -t "todo-project-service:$Tag" -f project-service/Dockerfile project-service

Write-Host "Building frontend (if Dockerfile exists)..."
if (Test-Path "frontend/Dockerfile") {
    docker build -t "todo-frontend:$Tag" -f frontend/Dockerfile frontend
} else {
    Write-Host "frontend/Dockerfile not found, skipping frontend build"
}

Write-Host "All builds complete. Images tagged with :$Tag"
