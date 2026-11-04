@echo off
title Genz Pilots
cd /d "%~dp0"

start "" /MIN "%~dp0.venv\Scripts\pythonw.exe" "%~dp0genzpilots\keep_genz_pilots.py"

timeout /t 2 /nobreak >nul
start "" "http://127.0.0.1:8000/"
exit
