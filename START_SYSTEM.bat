@echo off
title AI-Based Rockfall Prediction System
echo ========================================
echo   AI-Based Rockfall Prediction System
echo ========================================
echo.

cd /d "C:\Users\msath\OneDrive\Desktop\Rockfall\rockfall-mvp\backend"

echo Starting API Server...
start "API Server" cmd /k "python -m uvicorn app.main:app --reload --port 8000"

timeout /t 3 /nobreak >nul

echo Starting Data Simulator...
start "Data Simulator" cmd /k "python enhanced_simulator.py"

timeout /t 2 /nobreak >nul

echo Opening Dashboard...
start "" "C:\Users\msath\OneDrive\Desktop\Rockfall\rockfall-mvp\enhanced_dashboard.html"

echo.
echo ========================================
echo   System Started Successfully!
echo ========================================
echo   API Server: http://127.0.0.1:8000
echo   Dashboard: enhanced_dashboard.html
echo   WebSocket: ws://localhost:8765
echo ========================================
echo.
echo Press any key to exit...
pause >nul
