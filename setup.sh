#!/bin/bash
# Скрипт быстрой установки проекта (Linux/Mac)

echo "================================"
echo "  AI Прескоринг - Установка"
echo "================================"
echo ""

# Проверка Python
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 не найден. Установите Python 3.8 или выше."
    exit 1
fi

echo "✅ Python найден: $(python3 --version)"
echo ""

# Создание виртуального окружения
echo "📦 Создание виртуального окружения..."
python3 -m venv venv

# Активация
echo "🔧 Активация окружения..."
source venv/bin/activate

# Установка зависимостей
echo "📥 Установка зависимостей..."
pip install --upgrade pip
pip install -r requirements.txt

# Создание .env файла
if [ ! -f .env ]; then
    echo "📝 Создание .env файла..."
    cp .env.example .env
    echo ""
    echo "⚠️  ВАЖНО: Отредактируйте файл .env и добавьте ваш OpenAI API ключ!"
    echo "   nano .env"
else
    echo "✅ Файл .env уже существует"
fi

echo ""
echo "================================"
echo "  Установка завершена! 🎉"
echo "================================"
echo ""
echo "📋 Следующие шаги:"
echo "1. Активируйте окружение: source venv/bin/activate"
echo "2. Добавьте OpenAI API ключ в .env"
echo "3. Проверьте подключение: python test_openai.py"
echo "4. Запустите приложение: python app.py"
echo ""
