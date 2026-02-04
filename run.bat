@echo off
REM Скрипт запуска приложения (Windows)

REM Активация виртуального окружения
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
) else (
    echo Ошибка: Виртуальное окружение не найдено.
    echo        Запустите сначала: setup.bat
    pause
    exit /b 1
)

REM Проверка .env
if not exist .env (
    echo Ошибка: Файл .env не найден.
    echo        Создайте его на основе .env.example
    pause
    exit /b 1
)

REM Запуск приложения
echo Запуск AI Прескоринг...
echo.
python app.py
