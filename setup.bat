@echo off
setlocal
cd /d "%~dp0"
echo Checking Python...
where python >nul 2>&1
if errorlevel 1 (
  echo [ERROR] Python was not found. Install Python 3.11 or newer and enable "Add Python to PATH".
  pause
  exit /b 1
)
python --version
where pip >nul 2>&1
if errorlevel 1 (
  echo [ERROR] pip was not found.
  pause
  exit /b 1
)
if not exist ".venv" python -m venv .venv
call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 (
  echo [ERROR] Dependency installation failed.
  pause
  exit /b 1
)
if not exist ".env" copy ".env.example" ".env" >nul
if not exist "data\samples" mkdir "data\samples"
if not exist "data\downloaded" mkdir "data\downloaded"
python -c "import flask, google.genai, dotenv, datasets, pandas, numpy, langdetect; print('Essential dependencies verified')"
echo Setup complete. Add your Gemini key to .env, then run run.bat.
pause
