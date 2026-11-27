@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Первый запуск: создаём виртуальное окружение...
    where py >nul 2>&1
    if not errorlevel 1 (
        py -3 -m venv .venv
    ) else (
        python -m venv .venv
    )
    if errorlevel 1 (
        echo Не удалось создать окружение. Убедитесь, что Python установлен.
        pause
        exit /b 1
    )
)

echo Проверяем и устанавливаем необходимые библиотеки...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo Не удалось установить библиотеки. Проверьте подключение к интернету.
    pause
    exit /b 1
)

echo Запускаем Netmonitor...
".venv\Scripts\python.exe" main.py
if errorlevel 1 pause
