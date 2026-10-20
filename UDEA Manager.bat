@echo off
setlocal
cd /d "%~dp0"
python scripts\udea_manager.py %*
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
