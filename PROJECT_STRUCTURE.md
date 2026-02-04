# Структура проекта

```
Vacancies/
│
├── app.py                      # Главный файл Flask приложения
│
├── parser/                     # Модуль парсинга резюме
│   ├── __init__.py
│   ├── resume_parser.py        # Парсер для hh.ru
│   ├── gorodrabot_parser.py    # Парсер для gorodrabot.ru
│   └── universal_parser.py     # Универсальный парсер (автоопределение источника)
│
├── analyzer/                   # Модуль анализа с OpenAI
│   ├── __init__.py
│   └── prescoring.py          # Прескоринг кандидатов
│
├── templates/                  # HTML шаблоны
│   └── index.html             # Главная страница
│
├── static/                     # Статические файлы
│   ├── style.css              # Стили CSS
│   └── script.js              # JavaScript для фронтенда
│
├── test_openai.py             # Тест подключения к OpenAI API
├── test_parser.py             # Тест парсинга резюме
│
├── requirements.txt           # Зависимости Python
├── .env.example              # Пример конфигурации
├── .env                      # Реальная конфигурация (не в git)
├── .gitignore                # Файлы для игнорирования в git
│
├── README.md                 # Основная документация
├── CHANGELOG.md              # История изменений
├── LIMITATIONS.md            # Ограничения и проблемы
├── EXAMPLES.md               # Примеры использования
├── CONTRIBUTING.md           # Руководство для контрибьюторов
├── LICENSE                   # Лицензия MIT
└── PROJECT_STRUCTURE.md      # Этот файл
```

## Описание модулей

### app.py
Главный файл приложения Flask. Содержит:
- Маршруты (routes) для API
- Инициализацию компонентов
- Обработчики запросов

### parser/
Модуль для парсинга резюме с различных сайтов.

**resume_parser.py** - парсер для hh.ru
- Извлечение имени, должности, опыта работы
- Образование и навыки
- Дополнительная информация

**gorodrabot_parser.py** - парсер для gorodrabot.ru
- Более надежный доступ к резюме
- Аналогичная структура данных

**universal_parser.py** - определяет источник и использует нужный парсер
- Автоматическое определение по URL
- Единый интерфейс для всех источников

### analyzer/
Модуль анализа кандидатов.

**prescoring.py** - прескоринг с OpenAI
- Формирование промптов
- Взаимодействие с OpenAI API
- Структурирование результатов

### templates/
HTML шаблоны для веб-интерфейса.

**index.html** - главная страница
- Форма ввода данных
- Отображение результатов
- Обработка ошибок

### static/
Статические файлы (CSS, JS).

**style.css** - стили
- Адаптивный дизайн
- Цветовая схема
- Анимации

**script.js** - JavaScript
- Отправка запросов к API
- Динамическое обновление UI
- Обработка ответов

## Основные технологии

### Backend
- **Flask 3.0.0** - веб-фреймворк
- **BeautifulSoup4** - парсинг HTML
- **Requests** - HTTP запросы
- **OpenAI** - API для анализа

### Frontend
- **HTML5** - структура
- **CSS3** - стили (без фреймворков)
- **Vanilla JavaScript** - функциональность

### AI
- **GPT-3.5-turbo** - анализ резюме
- **Температура 0.3** - более объективные оценки
- **JSON mode** - структурированные ответы

## Потоки данных

### 1. Парсинг резюме (без OpenAI)
```
URL → Universal Parser → Определение источника → Специфичный парсер → Structured Data → Frontend
```

### 2. Полный анализ (с OpenAI)
```
URL + Описание вакансии → Parser → Resume Data → Prescoring Analyzer → OpenAI API → Analysis Results → Frontend
```

## API Endpoints

### GET /
Главная страница приложения.

### POST /api/parse-resume
Парсинг резюме без анализа.

**Request:**
```json
{
  "resume_url": "https://gorodrabot.ru/resume/5622721"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "name": "...",
    "position": "...",
    "experience": [...],
    ...
  }
}
```

### POST /api/prescoring
Полный анализ кандидата.

**Request:**
```json
{
  "vacancy_description": "...",
  "resume_url": "https://gorodrabot.ru/resume/5622721"
}
```

**Response:**
```json
{
  "success": true,
  "resume_data": {...},
  "analysis": {
    "match_score": 7.5,
    "recommendation": "РЕКОМЕНДУЮ",
    "strengths": [...],
    "weaknesses": [...],
    ...
  }
}
```

## Конфигурация

### Переменные окружения (.env)
```
OPENAI_API_KEY=your_key_here
FLASK_ENV=development
FLASK_DEBUG=True
```

### Настройка OpenAI
- Модель: gpt-3.5-turbo (можно изменить в analyzer/prescoring.py)
- Температура: 0.3 (для объективности)
- Response format: JSON

## Расширение функциональности

### Добавление нового парсера
1. Создать файл в `parser/new_parser.py`
2. Реализовать класс с методом `parse(url)`
3. Добавить поддержку в `universal_parser.py`

### Изменение критериев оценки
1. Открыть `analyzer/prescoring.py`
2. Изменить метод `_create_prompt()`
3. Обновить структуру JSON ответа

### Добавление нового поля в резюме
1. Добавить метод `_extract_new_field()` в парсере
2. Добавить в словарь `resume_data`
3. Обновить отображение в `static/script.js`

## Безопасность

### Что защищено
- ✅ `.env` файл не попадает в git
- ✅ API ключи скрыты
- ✅ Валидация входных данных
- ✅ Обработка ошибок

### Рекомендации
- Не коммитьте `.env` файл
- Не публикуйте API ключи
- Используйте HTTPS в продакшене
- Ограничьте rate limiting для API

## Производительность

### Время выполнения
- Парсинг резюме: 2-5 секунд
- OpenAI анализ: 5-15 секунд
- Общее время: 7-20 секунд

### Оптимизация
- Кэширование результатов парсинга
- Асинхронные запросы
- CDN для статики
