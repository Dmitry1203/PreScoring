# Быстрый старт

## За 5 минут до запуска

### Шаг 1: Установка (выберите вашу ОС)

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### Шаг 2: Настройка OpenAI ключа

Откройте `.env` файл и добавьте ваш API ключ:

```env
OPENAI_API_KEY=sk-your-actual-key-here
```

Где взять ключ? → https://platform.openai.com/api-keys

### Шаг 3: Проверка подключения

```bash
python test_openai.py
```

Если видите "✅ УСПЕХ!" - всё готово!

### Шаг 4: Запуск приложения

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
./run.sh
```

**Или вручную:**
```bash
python app.py
```

### Шаг 5: Открыть в браузере

Перейдите на: **http://localhost:5000**

## Первый тест

1. **Используйте пример резюме:**
   ```
   https://gorodrabot.ru/resume/5622721
   ```

2. **Введите описание вакансии:**
   ```
   Требуется Python разработчик с опытом работы от 2 лет.
   Знание Django, PostgreSQL, Git.
   ```

3. **Нажмите "Анализировать кандидата"**

4. **Получите результат!**
   - Оценка 0-10
   - Сильные/слабые стороны
   - Рекомендации
   - Вопросы для собеседования

## Что дальше?

- 📖 Прочитайте [README.md](README.md) для подробностей
- 🔧 См. [DEPLOY.md](DEPLOY.md) для деплоя на сервер
- 🐛 Нашли проблему? См. [LIMITATIONS.md](LIMITATIONS.md)
- 💡 Хотите помочь? См. [CONTRIBUTING.md](CONTRIBUTING.md)

## Проблемы?

### "Не удалось распарсить резюме"
- Используйте **gorodrabot.ru** вместо hh.ru
- Проверьте что резюме публичное
- Запустите: `python test_parser.py`

### "Ошибка OpenAI"
- Проверьте API ключ в `.env`
- Убедитесь что есть средства на аккаунте
- Запустите: `python test_openai.py`

### "Не запускается"
- Проверьте что Python 3.8+
- Убедитесь что установлены зависимости
- Запустите: `pip install -r requirements.txt`

## Полезные команды

```bash
# Тест OpenAI
python test_openai.py

# Тест парсинга
python test_parser.py

# Запуск приложения
python app.py

# Обновление зависимостей
pip install -r requirements.txt --upgrade
```

Готово! Приятного использования! 🚀
