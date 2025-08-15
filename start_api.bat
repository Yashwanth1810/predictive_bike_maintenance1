@echo off
echo 🚀 Starting Bike Maintenance API...
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ❌ Virtual environment not found!
    echo Please run: python setup.py
    pause
    exit /b 1
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️  .env file not found, creating from template...
    if exist "env.example" (
        copy env.example .env
        echo ✅ Environment file created
    ) else (
        echo ❌ env.example not found!
        pause
        exit /b 1
    )
)

REM Start the API
echo 🚀 Starting API server...
python start_production.py

pause
