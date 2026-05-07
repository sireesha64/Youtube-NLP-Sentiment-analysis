@echo off
echo ======================================================
echo   Starting YouTube Sentiment Analysis Project...
echo ======================================================

:: Check if requirements are installed (optional but helpful)
echo [1/3] Installing/Updating dependencies...
pip install -r requirements.txt

:: Start FastAPI Backend in a new terminal window
echo [2/3] Starting FastAPI Backend...
start "FastAPI Backend" cmd /k "uvicorn app.main:app --reload --port 8000"

:: Start Streamlit Frontend in the current terminal window
echo [3/3] Starting Streamlit Frontend...
streamlit run frontend/streamlit_app.py

pause
