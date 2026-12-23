@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Switch-Mods.ps1" %*
echo.
pause
