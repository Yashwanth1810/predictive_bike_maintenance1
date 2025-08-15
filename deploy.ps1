# Bike Maintenance API Deployment Script for Windows
param(
    [switch]$SkipEnvCheck
)

Write-Host "🚀 Starting Bike Maintenance API Deployment..." -ForegroundColor Green

# Function to print colored output
function Write-Status {
    param([string]$Message)
    Write-Host "[INFO] $Message" -ForegroundColor Green
}

function Write-Warning {
    param([string]$Message)
    Write-Host "[WARNING] $Message" -ForegroundColor Yellow
}

function Write-Error {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

# Check if Docker is installed
try {
    docker --version | Out-Null
    Write-Status "Docker is installed"
} catch {
    Write-Error "Docker is not installed. Please install Docker Desktop first."
    exit 1
}

# Check if Docker Compose is installed
try {
    docker-compose --version | Out-Null
    Write-Status "Docker Compose is installed"
} catch {
    Write-Error "Docker Compose is not installed. Please install Docker Compose first."
    exit 1
}

# Create .env file if it doesn't exist
if (-not (Test-Path ".env")) {
    Write-Warning ".env file not found. Creating from template..."
    Copy-Item "env.example" ".env"
    Write-Status "Please edit .env file with your configuration before continuing."
    if (-not $SkipEnvCheck) {
        Read-Host "Press Enter after editing .env file"
    }
}

# Build and start services
Write-Status "Building Docker images..."
docker-compose build

Write-Status "Starting services..."
docker-compose up -d

# Wait for services to be ready
Write-Status "Waiting for services to be ready..."
Start-Sleep -Seconds 10

# Check if API is responding
Write-Status "Checking API health..."
$maxAttempts = 30
$attempt = 0
$apiHealthy = $false

while ($attempt -lt $maxAttempts -and -not $apiHealthy) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -TimeoutSec 5 -ErrorAction Stop
        if ($response.StatusCode -eq 200) {
            Write-Status "✅ API is healthy and responding!"
            $apiHealthy = $true
        }
    } catch {
        $attempt++
        if ($attempt -eq $maxAttempts) {
            Write-Error "❌ API failed to start within 30 seconds"
            docker-compose logs api
            exit 1
        }
        Start-Sleep -Seconds 1
    }
}

Write-Status "🎉 Deployment completed successfully!"
Write-Host ""
Write-Host "📡 API is available at: http://localhost:8000" -ForegroundColor Cyan
Write-Host "📚 API Documentation: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host "🔍 Interactive docs: http://localhost:8000/redoc" -ForegroundColor Cyan
Write-Host ""
Write-Host "📋 Useful commands:" -ForegroundColor Yellow
Write-Host "  View logs: docker-compose logs -f" -ForegroundColor White
Write-Host "  Stop services: docker-compose down" -ForegroundColor White
Write-Host "  Restart services: docker-compose restart" -ForegroundColor White
Write-Host "  Update and redeploy: .\deploy.ps1" -ForegroundColor White
