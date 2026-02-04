# Инициализация Git репозитория

## Шаг 1: Инициализация локального репозитория

Откройте терминал в корне проекта и выполните:

```bash
# Инициализация git
git init

# Проверка статуса
git status
```

## Шаг 2: Создание первого коммита

```bash
# Добавить все файлы (кроме тех, что в .gitignore)
git add .

# Создать первый коммит
git commit -m "Initial commit: AI prescoring system v2.1.0

- Flask web application for candidate prescoring
- Support for hh.ru and gorodrabot.ru
- OpenAI GPT-3.5 integration
- Modern responsive UI
- Score 0-10 evaluation system
- Detailed analysis with recommendations"

# Проверка коммита
git log
```

## Шаг 3: Создание удаленного репозитория на GitHub

### Через веб-интерфейс:

1. Перейдите на https://github.com
2. Нажмите "New repository"
3. Заполните:
   - **Repository name**: `ai-prescoring` (или любое другое)
   - **Description**: `AI-powered candidate prescoring system using OpenAI`
   - **Visibility**: Public или Private
   - ⚠️ **НЕ создавайте** README, .gitignore, LICENSE (они уже есть)
4. Нажмите "Create repository"

### Через GitHub CLI (если установлен):

```bash
gh repo create ai-prescoring --public --source=. --remote=origin
```

## Шаг 4: Подключение удаленного репозитория

После создания репозитория на GitHub, выполните:

```bash
# Добавить удаленный репозиторий
git remote add origin https://github.com/YOUR_USERNAME/ai-prescoring.git

# Или для SSH:
git remote add origin git@github.com:YOUR_USERNAME/ai-prescoring.git

# Проверка
git remote -v
```

## Шаг 5: Отправка на GitHub

```bash
# Переименовать ветку в main (если нужно)
git branch -M main

# Отправить на GitHub
git push -u origin main
```

## Шаг 6: Проверка

Откройте ваш репозиторий на GitHub и убедитесь, что:
- ✅ Все файлы загружены
- ✅ `.env` файл **НЕ загружен** (он в .gitignore)
- ✅ README.md отображается красиво
- ✅ LICENSE присутствует

## Важные проверки перед push

### 1. Проверьте .gitignore

```bash
# Убедитесь что .env не будет закоммичен
git status

# Если .env виден - добавьте его в .gitignore
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Update .gitignore"
```

### 2. Проверьте секреты

```bash
# Поиск возможных API ключей в коде
grep -r "sk-" . --exclude-dir=venv

# Если нашли - замените на переменные окружения
```

### 3. Очистка истории (если случайно закоммитили секреты)

```bash
# Удалить файл из истории Git
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch .env" \
  --prune-empty --tag-name-filter cat -- --all

# Принудительный push (ОСТОРОЖНО!)
git push origin --force --all
```

## Работа с ветками

### Создание веток для разработки

```bash
# Создать и переключиться на новую ветку
git checkout -b feature/new-parser

# Внести изменения...
git add .
git commit -m "Add new parser support"

# Отправить ветку на GitHub
git push -u origin feature/new-parser
```

### Слияние через Pull Request

1. Перейдите на GitHub
2. Нажмите "Compare & pull request"
3. Опишите изменения
4. Дождитесь ревью (если работаете в команде)
5. Нажмите "Merge pull request"

## Настройка GitHub репозитория

### 1. Описание и теги

В настройках репозитория на GitHub добавьте:
- **Description**: `AI-powered candidate prescoring system using OpenAI GPT-3.5`
- **Topics**: `python`, `flask`, `openai`, `ai`, `hr-tech`, `resume-parser`, `prescoring`
- **Website**: URL если есть деплой

### 2. README badges

Бейджи уже добавлены в README.md:
- Python version
- Flask version
- OpenAI
- License

### 3. GitHub Actions (опционально)

Создайте `.github/workflows/test.yml` для автотестов:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          python -m pytest
```

### 4. Issue templates

Создайте `.github/ISSUE_TEMPLATE/bug_report.md` для багов.

### 5. Security

В настройках репозитория:
- Enable "Dependency graph"
- Enable "Dependabot alerts"
- Enable "Dependabot security updates"

## Частые команды

```bash
# Проверка статуса
git status

# Просмотр изменений
git diff

# История коммитов
git log --oneline

# Отмена изменений
git checkout -- filename

# Создание тега версии
git tag -a v2.1.0 -m "Version 2.1.0"
git push origin v2.1.0

# Обновление с GitHub
git pull origin main
```

## Совместная работа

### Клонирование репозитория

Другие разработчики могут клонировать:

```bash
git clone https://github.com/YOUR_USERNAME/ai-prescoring.git
cd ai-prescoring
```

### Синхронизация форка

```bash
# Добавить upstream
git remote add upstream https://github.com/ORIGINAL_OWNER/ai-prescoring.git

# Получить изменения
git fetch upstream

# Слить изменения
git merge upstream/main
```

## Полезные ссылки

- [GitHub Docs](https://docs.github.com)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)
- [Semantic Versioning](https://semver.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)

## Checklist перед публикацией

- [ ] Код протестирован локально
- [ ] `.env` в .gitignore
- [ ] README.md актуален
- [ ] LICENSE добавлен
- [ ] CHANGELOG.md обновлен
- [ ] Версия проставлена в VERSION
- [ ] Нет секретов в коде
- [ ] requirements.txt актуален
- [ ] Документация полная
- [ ] Примеры работают
