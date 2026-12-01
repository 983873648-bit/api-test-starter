@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist .venv (
    python -m venv .venv
)

call .venv\Scripts\activate

pip install -r requirements.txt

echo.
echo Running REAL API tests (Restful Booker)...
echo.

python -m pytest -c pytest_real.ini

pause
