@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\activate.bat" (
  echo [ERROR] Virtual environment missing. Run setup.bat first.
  pause
  exit /b 1
)
call ".venv\Scripts\activate.bat"
start "" "http://127.0.0.1:5000"
python app.py
