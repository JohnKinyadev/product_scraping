@echo off
REM Quick Run Script for Windows
REM Checks dependencies and runs the Price Scraper application

echo.
echo ========================================================
echo PRICE SCRAPER ^& CURRENCY CONVERTER
echo ========================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo Checking environment...

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo Error: Could not create virtual environment
        pause
        exit /b 1
    )
)

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Installing dependencies...
pip install -q -r requirements.txt
if errorlevel 1 (
    echo Error: Could not install dependencies
    pause
    exit /b 1
)

echo.
echo ========================================================
echo Starting application...
echo ========================================================
echo.

python main.py

pause
