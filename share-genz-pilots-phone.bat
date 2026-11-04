@echo off
title Genz Pilots phone link
cd /d "%~dp0"

echo Starting Genz Pilots on this PC, then a phone link.
echo Close this window only when you are done on the phone.
echo.

start "" /MIN "%~dp0.venv\Scripts\pythonw.exe" "%~dp0genzpilots\keep_genz_pilots.py"
timeout /t 2 /nobreak >nul

if exist "%~dp0tools\cloudflared.exe" (
  echo Open the https link below on the phone.
  "%~dp0tools\cloudflared.exe" tunnel --url http://127.0.0.1:8000
) else (
  echo cloudflared is not installed. On the same Wi-Fi open http://THIS-PC-IP:8000
  pause
)
