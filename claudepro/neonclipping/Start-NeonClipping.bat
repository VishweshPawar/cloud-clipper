@echo off
title NeonClipping - Launcher
if not defined NEONCLIPPING_PORT set NEONCLIPPING_PORT=8770

cd /d "C:\claudepro\neonclipping"

REM Check if server is already running
echo Checking if NeonClipping server is running...
powershell -NoProfile -Command "try{Invoke-WebRequest -UseBasicParsing http://127.0.0.1:%NEONCLIPPING_PORT%/healthz -TimeoutSec 2 | Out-Null; exit 0}catch{exit 1}"

if %errorlevel%==0 (
  echo Server already running! Opening browser...
  start "" "http://127.0.0.1:%NEONCLIPPING_PORT%"
  echo Browser opening now. Close this window when done.
  timeout /t 3 /nobreak >nul
  exit /b 0
)

echo Server not running. Starting it now...
start "" /min powershell -NoProfile -WindowStyle Hidden -Command "cd 'C:\claudepro\neonclipping' ; & .\.venv\Scripts\python.exe -c '^import sys; sys.path.insert(0,''.''); import uvicorn; from app import app; uvicorn.run(app, host=''127.0.0.1'', port=%NEONCLIPPING_PORT%)^'"

echo Waiting for server to start (up to 15 seconds)...
for /l %%i in (1,1,15) do (
    powershell -NoProfile -Command "try{Invoke-WebRequest -UseBasicParsing http://127.0.0.1:%NEONCLIPPING_PORT%/healthz -TimeoutSec 1 | Out-Null; exit 0}catch{exit 1}"
    if %errorlevel%==0 (
        echo Server started! Opening browser...
        start "" "http://127.0.0.1:%NEONCLIPPING_PORT%"
        echo Done!
        timeout /t 3 /nobreak >nul
        exit /b 0
    )
    timeout /t 1 >nul
)

echo Error: Server failed to start after 15 seconds.
echo Please run Start-NeOnClipping-Server.bat manually first.
pause
exit /b 1