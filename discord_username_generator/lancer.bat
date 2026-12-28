@echo off
chcp 65001 >nul
python discord_username_generator.py
if errorlevel 1 (
  echo.
  echo Si Python n'est pas reconnu, installe Python 3 et coche "Add Python to PATH".
  pause
)
pause
