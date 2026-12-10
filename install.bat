@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

echo.
echo ==========================================
echo   CellHub - Installer
echo ==========================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found in PATH.
    echo Install Python 3.10 or newer from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/2] Python detected:
python --version

echo.
echo [2/2] Installing dependencies from requirements.txt ...
python -m pip install --upgrade pip >nul 2>&1
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo [ERROR] Dependency installation failed. See messages above.
    pause
    exit /b 1
)

echo.
echo Verifying imports ...
python -c "import PySide6, aiohttp, bs4, PIL, psutil; print('OK: all dependencies importable')"
if errorlevel 1 (
    echo [ERROR] Import check failed.
    pause
    exit /b 1
)

echo.
echo ==========================================
echo   Installation complete.
echo   Start the app with:  run.bat
echo ==========================================
pause
