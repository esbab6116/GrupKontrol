@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title Roblox Grup Kontrolu
set "exe=C:\Program Files\Blender Foundation\Blender 5.3\5.3\python\bin\python.exe"
if exist "%exe%" (
  "%exe%" -I -X utf8 "gruplar.py"
) else (
  python -I -X utf8 "gruplar.py"
)
pause
