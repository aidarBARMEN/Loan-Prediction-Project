@echo off
taskkill /FI "WindowTitle eq FastAPI Server*" /T /F
taskkill /FI "WindowTitle eq Streamlit App*" /T /F
echo Приложение остановлено.
pause