@echo off
echo Building and starting Docker containers...
cd /d "%~dp0"
docker-compose down
docker-compose build --no-cache
docker-compose up -d
echo.
echo Containers started!
echo Frontend: http://localhost:3000
echo Backend: http://localhost:8000
pause
