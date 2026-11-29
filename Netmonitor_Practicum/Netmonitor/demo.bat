@echo off
cd /d "%~dp0"
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
py -3 main.py --si3 examples/published.si3
if errorlevel 1 goto done
py -3 main.py --si3 examples/yartsevo_test.si3 --map-file demo_map.html
if not errorlevel 1 start "" "demo_map.html"
:done
pause
