@echo off
REM Скрипт быстрой установки проекта (Windows)

echo ================================
echo   AI Прескоринг - Установка
echo ================================
echo.

REM Проверка Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Ошибка: Python не найден. Установите Python 3.8 или выше.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo Найден: %PYTHON_VERSION%
echo.

REM Создание виртуального окружения
echo Создание виртуального окружения...
python -m venv venv

REM Активация
echo Активация окружения...
call venv\Scripts\activate.bat

REM Установка зависимостей
echo Установка зависимостей...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Создание .env файла
if not exist .env (
    echo Создание .env файла...
    copy .env.example .env
    echo.
    echo ВАЖНО: Отредактируйте файл .env и добавьте ваш OpenAI API ключ!
    echo        notepad .env
) else (
    echo Файл .env уже существует
)

echo.
echo ================================
echo   Установка завершена!
echo ================================
echo.
echo Следующие шаги:
echo 1. Активируйте окружение: venv\Scripts\activate
echo 2. Добавьте OpenAI API ключ в .env
echo 3. Проверьте подключение: python test_openai.py
echo 4. Запустите приложение: python app.py
echo.
pause
