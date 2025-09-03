@echo off
echo ====================================================
echo   Vodacom AI Suite - Quick Start Script
echo ====================================================
echo.

REM Check if Docker Desktop is running
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed or not running
    echo Please install Docker Desktop and make sure it's running
    pause
    exit /b 1
)

echo ✅ Docker is available

REM Check if docker-compose is available
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker Compose is not available
    echo Please make sure Docker Compose is installed
    pause
    exit /b 1
)

echo ✅ Docker Compose is available
echo.

echo 🚀 Starting Vodacom AI Suite...
echo    This will start:
echo    - PostgreSQL Database (port 5432)
echo    - Fraud Service (port 8001)
echo    - Churn Service (port 8002)
echo    - Maintenance Service (port 8003)
echo    - Aggregator Service (port 8004)
echo    - Vodacom Simulator (port 6000)
echo    - Dashboard (port 3001)
echo.

REM Build and start all services
docker-compose up --build

echo.
echo ⏹️  Services have been stopped.
echo.
echo 📖 To restart: run "docker-compose up"
echo 🧹 To reset: run "docker-compose down -v" then "docker-compose up --build"
echo.
pause