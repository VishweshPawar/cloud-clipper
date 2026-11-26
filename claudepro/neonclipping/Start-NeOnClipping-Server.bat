@echo off
title NeonClipping - Start Server

cd /d "C:\claudepro\neonclipping"

echo Starting NeonClipping server...
echo.

.venv\Scripts\python.exe -c "import sys; sys.path.insert(0, '.'); import uvicorn; from app import app; uvicorn.run(app, host='127.0.0.1', port=8770)"

pause