#!/bin/bash
# Скрипт запуска приложения (Linux/Mac)

# Активация виртуального окружения
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "❌ Виртуальное окружение не найдено."
    echo "   Запустите сначала: ./setup.sh"
    exit 1
fi

# Проверка .env
if [ ! -f ".env" ]; then
    echo "❌ Файл .env не найден."
    echo "   Создайте его на основе .env.example"
    exit 1
fi

# Запуск приложения
echo "🚀 Запуск AI Прескоринг..."
echo ""
python app.py
