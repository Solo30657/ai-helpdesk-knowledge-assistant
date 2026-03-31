@echo off
echo Starting AI Helpdesk Knowledge Assistant...
start cmd /k "uvicorn app.main:app --reload"
timeout /t 3 >nul
start cmd /k "streamlit run streamlit_app.py"
