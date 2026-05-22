@echo off
title Phishing Email Detector
color 0A

echo ========================================
echo   🚀 Starting Phishing Email Detector
echo ========================================
echo.

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Launching Streamlit app...
streamlit run app.py

pause