@echo off
REM Quick Start Script for AI Job Market Analytics Dashboard
REM Windows Batch File

echo.
echo ========================================
echo  AI Job Market Analytics Dashboard
echo  Quick Start Setup
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Python version:
python --version
echo.

REM Create virtual environment
echo [2/5] Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created: venv/
) else (
    echo Virtual environment already exists: venv/
)
echo.

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated
echo.

REM Install dependencies
echo [4/5] Installing dependencies...
pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

REM Launch Streamlit app
echo [5/5] Launching Streamlit dashboard...
echo.
echo Opening browser to: http://localhost:8501
echo.
streamlit run app.py

pause
