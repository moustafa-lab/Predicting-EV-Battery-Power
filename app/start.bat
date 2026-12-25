@echo off
start "Backend" /D "%~dp0backend" cmd /k python -m uvicorn main:app --reload
timeout /t 8 /nobreak >nul
start "Frontend" /D "%~dp0frontend" cmd /k python -m streamlit run app.py