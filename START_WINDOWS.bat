@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3.12 -m venv .venv || goto fail
)
if not exist ".venv\dashboard-ready" (
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto fail
  type nul > ".venv\dashboard-ready"
)
".venv\Scripts\python.exe" -m streamlit run app.py
if errorlevel 1 goto fail
exit /b 0
:fail
echo Check the error above. Install Python 3.12 x64 with the py launcher and check your connection.
pause
exit /b 1
