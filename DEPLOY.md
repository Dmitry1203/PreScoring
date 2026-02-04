# Руководство по развертыванию

## Локальная разработка

### Быстрый старт

**Windows:**
```bash
setup.bat
# После настройки .env:
run.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh run.sh
./setup.sh
# После настройки .env:
./run.sh
```

## Развертывание на сервере

### Вариант 1: VPS (Ubuntu/Debian)

#### 1. Подготовка сервера

```bash
# Обновление системы
sudo apt update && sudo apt upgrade -y

# Установка зависимостей
sudo apt install python3 python3-pip python3-venv nginx -y
```

#### 2. Клонирование проекта

```bash
cd /var/www
sudo git clone https://github.com/your-username/vacancies.git
cd vacancies
```

#### 3. Настройка окружения

```bash
# Создание виртуального окружения
python3 -m venv venv
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt
pip install gunicorn

# Создание .env
cp .env.example .env
nano .env  # Добавьте API ключ
```

#### 4. Настройка Gunicorn

Создайте файл `gunicorn_config.py`:

```python
bind = "127.0.0.1:8000"
workers = 4
threads = 2
timeout = 120
```

Запуск:
```bash
gunicorn -c gunicorn_config.py app:app
```

#### 5. Настройка Nginx

```bash
sudo nano /etc/nginx/sites-available/vacancies
```

Содержимое:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /var/www/vacancies/static;
    }
}
```

Активация:
```bash
sudo ln -s /etc/nginx/sites-available/vacancies /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 6. Настройка systemd для автозапуска

```bash
sudo nano /etc/systemd/system/vacancies.service
```

Содержимое:
```ini
[Unit]
Description=AI Prescoring Application
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/vacancies
Environment="PATH=/var/www/vacancies/venv/bin"
ExecStart=/var/www/vacancies/venv/bin/gunicorn -c gunicorn_config.py app:app

[Install]
WantedBy=multi-user.target
```

Запуск:
```bash
sudo systemctl enable vacancies
sudo systemctl start vacancies
sudo systemctl status vacancies
```

### Вариант 2: Docker

#### Создание Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
ENV FLASK_ENV=production

EXPOSE 5000

CMD ["python", "app.py"]
```

#### docker-compose.yml

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - FLASK_ENV=production
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped
```

#### Запуск

```bash
docker-compose up -d
```

### Вариант 3: Heroku

#### 1. Подготовка

Создайте `Procfile`:
```
web: gunicorn app:app
```

Создайте `runtime.txt`:
```
python-3.9.16
```

#### 2. Деплой

```bash
heroku login
heroku create your-app-name
heroku config:set OPENAI_API_KEY=your_key
git push heroku main
heroku open
```

### Вариант 4: Railway / Render

Оба сервиса поддерживают автоматический деплой из GitHub:

1. Подключите репозиторий
2. Укажите переменные окружения (OPENAI_API_KEY)
3. Сервис автоматически определит Flask приложение

## Безопасность в продакшене

### 1. Переменные окружения

```bash
# Никогда не коммитьте .env в git
# Используйте безопасное хранилище для секретов
```

### 2. HTTPS

```bash
# Установка Let's Encrypt
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### 3. Ограничение rate limit

Добавьте в app.py:
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/prescoring', methods=['POST'])
@limiter.limit("10 per minute")
def prescoring():
    ...
```

### 4. Мониторинг

```bash
# Установка мониторинга
pip install flask-monitoring-dashboard
```

## Оптимизация производительности

### 1. Кэширование

```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@cache.memoize(timeout=3600)
def parse_resume(url):
    ...
```

### 2. Асинхронная обработка

Используйте Celery для фоновых задач:
```bash
pip install celery redis
```

### 3. CDN для статики

Загрузите static файлы на CDN (Cloudflare, AWS CloudFront)

## Резервное копирование

### Автоматический бэкап

```bash
# Создайте скрипт backup.sh
#!/bin/bash
tar -czf backup-$(date +%Y%m%d).tar.gz /var/www/vacancies
```

## Мониторинг и логи

### Просмотр логов

```bash
# Systemd
sudo journalctl -u vacancies -f

# Nginx
sudo tail -f /var/log/nginx/error.log
```

### Мониторинг ресурсов

```bash
htop
df -h
free -m
```

## Обновление приложения

```bash
cd /var/www/vacancies
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart vacancies
```

## Troubleshooting

### Проблема: 502 Bad Gateway
```bash
# Проверьте статус
sudo systemctl status vacancies
sudo systemctl restart vacancies
```

### Проблема: Медленная работа
```bash
# Увеличьте количество workers в gunicorn
# Добавьте кэширование
# Оптимизируйте запросы к OpenAI
```

### Проблема: Высокая нагрузка
```bash
# Настройте rate limiting
# Используйте CDN
# Добавьте кэш Redis
```
