@echo off
title IFFar Study Studio — Analista de TI (Python)
cd /d "%~dp0"
echo Iniciando IFFar Study Studio em http://127.0.0.1:8765 ...
start "" http://127.0.0.1:8765
python -m uvicorn app:app --host 127.0.0.1 --port 8765
pause
