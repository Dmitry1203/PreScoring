"""
Тестовый скрипт для проверки парсинга резюме
Поддерживает: hh.ru, gorodrabot.ru
"""

from parser.universal_parser import UniversalParser
import json

def test_parser(url: str):
    """Тестирует парсер на конкретном URL"""
    
    print("=" * 70)
    print("  ТЕСТ ПАРСЕРА РЕЗЮМЕ")
    print("  Поддержка: hh.ru, gorodrabot.ru")
    print("=" * 70)
    print()
    
    print(f"📎 URL для парсинга:")
    print(f"   {url}")
    print()
    
    # Создаем универсальный парсер
    parser = UniversalParser()
    
    # Парсим резюме
    print("🚀 Начинаем парсинг...")
    print("-" * 70)
    
    result = parser.parse(url)
    
    print("-" * 70)
    print()
    
    if result:
        print("✅ УСПЕХ! Резюме успешно распарсено")
        print()
        print("=" * 70)
        print("  РЕЗУЛЬТАТЫ ПАРСИНГА")
        print("=" * 70)
        print()
        
        # Основная информация
        print("👤 ОСНОВНАЯ ИНФОРМАЦИЯ:")
        print(f"   Имя: {result['name']}")
        print(f"   Должность: {result['position']}")
        print(f"   Зарплата: {result['salary']}")
        print(f"   Город: {result['location']}")
        print(f"   Возраст: {result['age']}")
        print()
        
        # Опыт работы
        if result['experience']:
            print(f"💼 ОПЫТ РАБОТЫ ({len(result['experience'])} записей):")
            for i, exp in enumerate(result['experience'], 1):
                print(f"   {i}. {exp.get('position', 'N/A')} в {exp.get('company', 'N/A')}")
                print(f"      Период: {exp.get('period', 'N/A')}")
                if exp.get('description'):
                    desc = exp['description'][:100] + '...' if len(exp['description']) > 100 else exp['description']
                    print(f"      Описание: {desc}")
            print()
        else:
            print("💼 ОПЫТ РАБОТЫ: Не указан")
            print()
        
        # Образование
        if result['education']:
            print(f"🎓 ОБРАЗОВАНИЕ ({len(result['education'])} записей):")
            for i, edu in enumerate(result['education'], 1):
                print(f"   {i}. {edu.get('institution', 'N/A')}")
                if edu.get('faculty'):
                    print(f"      {edu['faculty']}")
                if edu.get('year'):
                    print(f"      {edu['year']}")
            print()
        else:
            print("🎓 ОБРАЗОВАНИЕ: Не указано")
            print()
        
        # Навыки
        if result['skills']:
            print(f"🛠 КЛЮЧЕВЫЕ НАВЫКИ ({len(result['skills'])} шт.):")
            print(f"   {', '.join(result['skills'][:10])}")
            if len(result['skills']) > 10:
                print(f"   ... и еще {len(result['skills']) - 10}")
            print()
        else:
            print("🛠 КЛЮЧЕВЫЕ НАВЫКИ: Не указаны")
            print()
        
        # О себе
        if result['about']:
            about = result['about'][:200] + '...' if len(result['about']) > 200 else result['about']
            print(f"📝 О СЕБЕ:")
            print(f"   {about}")
            print()
        
        # Языки
        if result['languages']:
            print(f"🌍 ЯЗЫКИ ({len(result['languages'])} шт.):")
            for lang in result['languages']:
                print(f"   - {lang.get('language', 'N/A')}")
            print()
        
        print("=" * 70)
        print()
        print("💾 Сохранение результатов в файл test_result.json...")
        
        # Сохраняем в JSON для детального просмотра
        with open('test_result.json', 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        print("✅ Результаты сохранены в test_result.json")
        
    else:
        print("❌ ОШИБКА! Не удалось распарсить резюме")
        print()
        print("💡 Возможные причины:")
        print("   1. Резюме закрыто (не публичное)")
        print("   2. Неверный URL")
        print("   3. Резюме удалено")
        print("   4. Изменилась структура сайта hh.ru")
        print("   5. Проблемы с интернет-соединением")
        print()
        print("🔧 Что попробовать:")
        print("   1. Убедитесь, что резюме публичное и открывается в браузере")
        print("   2. Попробуйте другое резюме")
        print("   3. Проверьте формат URL: https://hh.ru/resume/...")
    
    print("=" * 70)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        # URL передан как аргумент
        url = sys.argv[1]
    else:
        # Запрашиваем URL у пользователя
        print("=" * 70)
        print("  ТЕСТ ПАРСЕРА РЕЗЮМЕ")
        print("=" * 70)
        print()
        print("Введите URL резюме:")
        print("Поддерживаемые сайты:")
        print("  - https://hh.ru/resume/...")
        print("  - https://gorodrabot.ru/resume/...")
        print()
        url = input("URL: ").strip()
        print()
    
    if url:
        test_parser(url)
    else:
        print("❌ URL не указан")
