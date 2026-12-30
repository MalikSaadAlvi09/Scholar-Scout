@echo off
setlocal
cd /d "%~dp0" || goto fail
set "PY=.venv\Scripts\python.exe"
if not exist "%PY%" (
    where py >nul 2>nul
    if errorlevel 1 (
        python -m venv .venv || goto fail
    ) else (
        py -3 -m venv .venv || goto fail
    )
)
"%PY%" -m pip install --disable-pip-version-check -r requirements.txt || goto fail
"%PY%" -m playwright install chromium || goto fail
"%PY%" run.py --open || goto fail
exit /b 0
:fail
echo Startup failed. Check Python installation, internet connection and errors above.
pause
exit /b 1
