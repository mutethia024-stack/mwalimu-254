@echo off
echo Starting AI Tutor Frontend...
cd /d "%~dp0frontend"
echo.
echo Starting server on http://localhost:3000
echo Press Ctrl+C to stop
echo.
C:\Users\hp\AppData\Local\Programs\Python\Python314\python.exe -m http.server 3000
pause
