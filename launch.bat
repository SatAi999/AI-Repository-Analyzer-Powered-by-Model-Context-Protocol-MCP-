@echo off
REM Windows Quick Launch Script for AI Repository Analyzer

echo ========================================
echo   AI Repository Analyzer
echo   Quick Launch
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment not found!
    echo Please run: python setup.py
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Launch Streamlit
echo.
echo Launching Streamlit UI...
echo.
echo The app will open in your browser at: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

streamlit run app.py

pause
