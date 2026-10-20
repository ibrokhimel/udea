@echo off
setlocal
cd /d "%~dp0"
python scripts\udea_tui.py %*
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
