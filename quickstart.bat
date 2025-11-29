@echo off
REM Quick start script for Dark Robin on Windows

echo ================================================
echo Dark Robin - Quick Start Setup
echo ================================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

echo [1/3] Installing dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo.
echo [2/3] Setting up project structure...
python setup.py

echo.
echo [3/3] Running demo...
python demo.py

echo.
echo ================================================
echo Setup complete! Check the output folder for reports.
echo ================================================
pause
