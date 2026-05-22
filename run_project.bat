@echo off
title Phishing Email Detection System Setup
color 0A

echo ========================================
echo   🛡️ Phishing Email Detection System
echo ========================================
echo.

echo [1/6] Checking Python installation...
python --version
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.8+
    pause
    exit
)
echo ✅ Python found
echo.

echo [2/6] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists
) else (
    python -m venv venv
    echo ✅ Virtual environment created
)
echo.

echo [3/6] Activating virtual environment...
call venv\Scripts\activate.bat
echo ✅ Virtual environment activated
echo.

echo [4/6] Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
echo ✅ Dependencies installed
echo.

echo [5/6] Downloading NLTK data...
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); print('✅ NLTK data downloaded')"
echo.

echo [6/6] Generating dataset and training model...
python dataset_creator.py
python train_model.py
echo.

echo ========================================
echo   🎉 Setup Complete!
echo ========================================
echo.
echo To run the application:
echo   1. Make sure venv is activated
echo   2. Run: streamlit run app.py
echo.
echo Or simply run: streamlit run app.py
echo.
pause