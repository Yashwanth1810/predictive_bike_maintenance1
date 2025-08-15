# Bike Maintenance API Startup Script for Windows
param(
    [string]$Environment = "production",
    [int]$Port = 8000,
    [int]$Workers = 1
)

Write-Host "🚀 Starting Bike Maintenance API..." -ForegroundColor Green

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

# Check if virtual environment exists
if (-not (Test-Path "venv\Scripts\Activate.ps1")) {
    Write-Error "Virtual environment not found!"
    Write-Host "Please run: python setup.py" -ForegroundColor Yellow
    exit 1
}

# Activate virtual environment
Write-Status "Activating virtual environment..."
& "venv\Scripts\Activate.ps1"

# Check if .env file exists
if (-not (Test-Path ".env")) {
    Write-Warning ".env file not found, creating from template..."
    if (Test-Path "env.example") {
        Copy-Item "env.example" ".env"
        Write-Status "Environment file created"
    } else {
        Write-Error "env.example not found!"
        exit 1
    }
}

# Set environment variables
$env:ENVIRONMENT = $Environment
$env:API_PORT = $Port
$env:WORKERS = $Workers

# Start the API
Write-Status "Starting API server..."
Write-Host "📡 API will be available at: http://localhost:$Port" -ForegroundColor Cyan
Write-Host "📚 Documentation: http://localhost:$Port/docs" -ForegroundColor Cyan
Write-Host "🔍 Interactive docs: http://localhost:$Port/redoc" -ForegroundColor Cyan
Write-Host "🏥 Health check: http://localhost:$Port/health" -ForegroundColor Cyan
Write-Host ""

try {
    python start_production.py
} catch {
    Write-Error "Failed to start API: $_"
    exit 1
}
