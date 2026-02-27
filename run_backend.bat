@echo off
echo Starting AI Tutor Backend...
cd /d "%~dp0backend"
echo Installing dependencies if needed...
pip install -r requirements.txt >nul 2>&1
echo Seeding database...
python -m app.seed
echo.
echo Starting server on http://localhost:8000
echo Press Ctrl+C to stop
echo.
uvicorn app.main:app --reload --port 8000
pause
