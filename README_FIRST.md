# 🚀 Читайте это первым!

## Что это за проект?

**AI Прескоринг кандидатов** - веб-приложение для автоматической оценки соответствия резюме кандидатов требованиям вакансии с использованием искусственного интеллекта OpenAI.

### Основные возможности:
- ✅ Парсинг резюме с gorodrabot.ru и hh.ru
- ✅ Оценка соответствия по шкале 0-10
- ✅ Детальный анализ по критериям (навыки, опыт, образование)
- ✅ Выявление сильных и слабых сторон
- ✅ Готовые вопросы для собеседования
- ✅ Обнаружение потенциальных проблем

## Быстрый старт (2 минуты)

### 1. Установка

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### 2. Настройка

Откройте `.env` и добавьте ваш OpenAI API ключ:
```env
OPENAI_API_KEY=sk-ваш-ключ-здесь
```

Получить ключ: https://platform.openai.com/api-keys

### 3. Запуск

```bash
python app.py
```

Откройте: http://localhost:5000

### 4. Тест

Используйте пример резюме: `https://gorodrabot.ru/resume/5622721`

## Структура документации

📖 **Для пользователей:**
- [QUICK_START.md](QUICK_START.md) - Быстрый старт за 5 минут
- [README.md](README.md) - Полная документация
- [EXAMPLES.md](EXAMPLES.md) - Примеры использования
- [LIMITATIONS.md](LIMITATIONS.md) - Ограничения и решение проблем

🔧 **Для разработчиков:**
- [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - Архитектура проекта
- [CONTRIBUTING.md](CONTRIBUTING.md) - Как внести свой вклад
- [DEPLOY.md](DEPLOY.md) - Развертывание на сервере
- [CHANGELOG.md](CHANGELOG.md) - История изменений

📦 **Для Git:**
- [GIT_INIT.md](GIT_INIT.md) - Инициализация репозитория
- [PRE_COMMIT_CHECKLIST.md](PRE_COMMIT_CHECKLIST.md) - Чеклист перед коммитом

## Типичные проблемы

### "Не удалось распарсить резюме"
→ Используйте **gorodrabot.ru** (hh.ru резюме часто закрыты)
→ Запустите: `python test_parser.py`

### "Ошибка OpenAI"
→ Проверьте API ключ в `.env`
→ Запустите: `python test_openai.py`

### "Не запускается"
→ Проверьте Python 3.8+
→ Установите зависимости: `pip install -r requirements.txt`

## Что дальше?

1. **Попробуйте приложение** с тестовым резюме
2. **Прочитайте [README.md](README.md)** для понимания всех возможностей
3. **Изучите [LIMITATIONS.md](LIMITATIONS.md)** чтобы знать ограничения
4. **Ознакомьтесь с [CONTRIBUTING.md](CONTRIBUTING.md)** если хотите помочь

## Для публикации в Git

Следуйте инструкциям в [GIT_INIT.md](GIT_INIT.md):

```bash
# Инициализация
git init
git add .
git commit -m "Initial commit: AI prescoring system v2.1.0"

# Создайте репозиторий на GitHub, затем:
git remote add origin https://github.com/ваш-username/ваш-repo.git
git push -u origin main
```

## Технологии

- **Backend:** Python 3.8+, Flask 3.0
- **AI:** OpenAI GPT-3.5-turbo
- **Парсинг:** BeautifulSoup4, Requests
- **Frontend:** HTML5, CSS3, Vanilla JavaScript

## Лицензия

MIT License - свободное использование

## Поддержка

- 📧 Вопросы: создайте Issue на GitHub
- 🐛 Баги: используйте Bug Report template
- 💡 Идеи: создайте Feature Request

---

**Важно:** Это учебный проект. Не используйте для массового парсинга сайтов!

**Безопасность:** Никогда не коммитьте `.env` файл с API ключами в Git!

---

Готовы начать? → [QUICK_START.md](QUICK_START.md)

Хотите больше деталей? → [README.md](README.md)

Нужна помощь? → [LIMITATIONS.md](LIMITATIONS.md)

🚀 **Удачи!**
