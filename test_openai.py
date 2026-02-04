"""
Тестовый скрипт для проверки подключения к OpenAI API
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Загружаем переменные окружения
load_dotenv()

def test_openai_connection():
    """Тестирует подключение к OpenAI API"""
    
    print("🔍 Проверка подключения к OpenAI API...\n")
    
    # Проверяем наличие ключа
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("❌ ОШИБКА: API ключ не найден в .env файле")
        print("   Убедитесь, что в файле .env указан OPENAI_API_KEY")
        return False
    
    if api_key == 'your_openai_api_key_here':
        print("❌ ОШИБКА: API ключ не настроен")
        print("   Замените 'your_openai_api_key_here' на ваш реальный ключ OpenAI")
        return False
    
    print(f"✅ API ключ найден: {api_key[:10]}...{api_key[-4:]}\n")
    
    # Пытаемся подключиться к OpenAI
    try:
        print("📡 Отправка тестового запроса к OpenAI...")
        
        client = OpenAI(api_key=api_key)
        
        # Простой тестовый запрос
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "Ты - помощник для тестирования API."
                },
                {
                    "role": "user",
                    "content": "Скажи 'Привет! Подключение работает!' одним предложением."
                }
            ],
            max_tokens=50,
            temperature=0.5
        )
        
        # Получаем ответ
        answer = response.choices[0].message.content
        
        print(f"\n✅ УСПЕХ! Подключение к OpenAI работает!")
        print(f"\n📝 Ответ от GPT-3.5-turbo:")
        print(f"   {answer}")
        print(f"\n📊 Информация о запросе:")
        print(f"   - Модель: {response.model}")
        print(f"   - Использовано токенов: {response.usage.total_tokens}")
        print(f"   - Промпт токенов: {response.usage.prompt_tokens}")
        print(f"   - Ответ токенов: {response.usage.completion_tokens}")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ОШИБКА при подключении к OpenAI:")
        print(f"   {str(e)}")
        print(f"\n💡 Возможные причины:")
        print(f"   - Неверный API ключ")
        print(f"   - Недостаточно средств на аккаунте OpenAI")
        print(f"   - Проблемы с интернет-соединением")
        print(f"   - API ключ не активирован")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("  ТЕСТ ПОДКЛЮЧЕНИЯ К OPENAI API")
    print("=" * 60)
    print()
    
    success = test_openai_connection()
    
    print("\n" + "=" * 60)
    if success:
        print("✅ Все работает! Можете запускать основное приложение.")
        print("   Команда: python app.py")
    else:
        print("❌ Тест не пройден. Проверьте настройки.")
    print("=" * 60)
