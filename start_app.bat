@echo off
title Loan Default App - FastAPI + Streamlit
echo ================================================
echo   Запуск Loan Default Prediction Application
echo ================================================
echo.

:: Активируем виртуальное окружение
call venv\Scripts\activate.bat

echo [1/2] Запуск FastAPI сервера...
start "FastAPI Server" cmd /k "python -m uvicorn app.main:app --reload --port 8000"

timeout /t 3 >nul

echo [2/2] Запуск Streamlit интерфейса...
start "Streamlit App" cmd /k "streamlit run streamlit_app/app.py"

echo.
echo ================================================
echo   Приложение запущено!
echo   - FastAPI:   http://localhost:8000
echo   - Streamlit: http://localhost:8501
echo ================================================
echo.
pause