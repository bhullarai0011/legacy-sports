@echo off
echo ============================================
echo    LEGACY SPORTS - Starting Application
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit
)

REM Install dependencies
echo Installing required packages...
pip install -r requirements.txt

echo.
echo Starting Legacy Sports server...
echo Open your browser and go to: http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server.
echo.

python app.py
pause
