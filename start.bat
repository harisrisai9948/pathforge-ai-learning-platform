@echo off
echo ========================================
echo    PathForge - AI Learning Platform
echo ========================================
echo.

echo Starting PathForge servers...
echo.

echo [1/2] Starting Backend Server (FastAPI)...
start "PathForge Backend" cmd /k "cd C:\temp\pathforge\backend\app && C:\temp\pathforge\backend\venv\Scripts\python.exe main.py"

timeout /t 3 /nobreak > nul

echo [2/2] Starting Frontend Server (HTTP)...
start "PathForge Frontend" cmd /k "cd C:\temp\pathforge && C:\temp\pathforge\backend\venv\Scripts\python.exe server.py"

echo.
echo ========================================
echo Servers starting up...
echo.
echo Backend API:  http://127.0.0.1:8001
echo Frontend App: http://localhost:8000
echo API Docs:     http://127.0.0.1:8001/docs
echo.
echo Press any key to close this window...
echo (Servers will continue running in background)
echo ========================================
pause > nul