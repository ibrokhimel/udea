@echo off
setlocal
cd /d "%~dp0"
rem Opens the control panel only; downloads require explicit confirmation.
python scripts\udea_manager.py %*
set "result=%errorlevel%"
if not "%result%"=="0" pause
exit /b %result%
