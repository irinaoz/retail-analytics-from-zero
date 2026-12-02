@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Сначала подготовьте среду по инструкции docs/setup.md
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m jupyterlab
