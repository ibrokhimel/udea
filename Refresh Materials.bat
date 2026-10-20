@echo off
cd /d "%~dp0"
echo UDEA Refresh - sign in to the LMS in Chrome first.
echo New and changed files are saved to Documents\UDEA-LMS-Synced.
python scripts\refresh_materials.py %*
echo.
pause
