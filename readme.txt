# SaaS Backend MVP - Описание проекта и стек технологий

## Обзор проекта
Это бэкенд-часть SaaS-платформы (Software as a Service), предоставляющая API для управления рабочими пространствами, пользователями, приглашениями и аутентификацией. Проект реализован как минимально жизнеспособный продукт (MVP) с фокусом на модульность, масштабируемость и готовность к развертыванию в production-среде.

## Основные возможности
- **Аутентификация и авторизация** (JWT, сессии)
- **Управление рабочими пространствами** (workspaces) с ролевой моделью
- **Система приглашений** (invites) для добавления пользователей в workspace
- **Профиль пользователя** (endpoint /me)
- **Административные функции** (admin panel)
- **Фоновые задачи** (Celery) для асинхронной обработки
- **Отправка email-уведомлений** (SMTP)
- **Health-check и мониторинг**
- **Полная документация API** (Swagger/OpenAPI)

## Стек технологий

### Бэкенд
- **Python 3.11+** – основной язык программирования
- **FastAPI** – современный асинхронный веб-фреймворк
- **SQLAlchemy 2.0** – ORM с асинхронной поддержкой (asyncpg)
- **Alembic** – миграции базы данных
- **Pydantic & Pydantic Settings** – валидация данных и управление конфигурацией
- **JWT (python-jose)** – токены для аутентификации
- **Passlib (bcrypt)** – хеширование паролей
- **Celery** – распределенная очередь задач
- **Redis** – брокер сообщений для Celery и кэширование
- **AIOSMTPLib** – асинхронная отправка email
- **Jinja2** – шаблонизация email-писем

### Базы данных и инфраструктура
- **PostgreSQL 16** – основная реляционная БД
- **Redis 7** – кэш и брокер для Celery
- **Docker & Docker Compose** – контейнеризация и оркестрация
- **Uvicorn** – ASGI-сервер для запуска FastAPI

### Вспомогательные инструменты
- **Pytest** – тестирование (unit, integration)
- **Pytest-asyncio** – поддержка асинхронных тестов
- **Pytest-cov** – покрытие кода тестами
- **HTTPX** – асинхронный HTTP-клиент для тестов
- **Python-dotenv** – загрузка переменных окружения

## Архитектура проекта

### Структура каталогов
```
saas-backend/
├── app/                           # Основной код приложения
│   ├── api/v1/endpoints/         # Маршруты (auth, workspaces, invites, me, admin)
│   ├── core/                     # Ядро (конфиг, БД, исключения)
│   ├── models/                   # SQLAlchemy модели (User, Workspace, Invite, WorkspaceMember)
│   ├── schemas/                  # Pydantic схемы (DTO)
│   ├── services/                 # Бизнес-логика
│   ├── tasks/                    # Фоновые задачи Celery
│   ├── middleware/               # Промежуточное ПО
│   └── main.py                   # Точка входа FastAPI
├── migrations/                   # Скрипты миграций Alembic
├── seed/                         # Скрипты для заполнения БД тестовыми данными
├── tests/                        # Тесты
├── docker-compose.yml            # Конфигурация Docker Compose
├── Dockerfile                    # Docker-образ бэкенда
├── requirements.txt              # Зависимости Python
├── .env.example                  # Шаблон переменных окружения
└── README.md                     # Основная документация
```

### Ключевые компоненты
1. **FastAPI приложение** (`app/main.py`) – инициализация, подключение middleware, регистрация роутеров.
2. **Модели данных** (`app/models/`) – User, Workspace, Invite, WorkspaceMember с отношениями.
3. **Сервисный слой** (`app/services/`) – инкапсуляция бизнес-логики.
4. **Фоновые задачи** (`app/tasks/`) – обработка email, уведомлений через Celery.
5. **Конфигурация** (`app/core/config.py`) – централизованное управление настройками через Pydantic Settings.
6. **Миграции** (`migrations/`) – управление схемой БД через Alembic.

## Запуск проекта

### Требования
- Docker Desktop (Windows/Mac) или Docker Engine (Linux)
- Docker Compose

### Шаги запуска
1. Скопируйте `.env.example` в `.env` и при необходимости отредактируйте переменные.
2. Запустите контейнеры:
   ```bash
   docker compose up -d --build
   ```
3. Примените миграции (выполняются автоматически при старте контейнера backend).
4. Заполните БД тестовыми данными (опционально):
   ```bash
   docker compose exec backend python seed/seed_data.py
   ```
5. API будет доступно по адресу: `http://localhost:8000`
6. Документация Swagger: `http://localhost:8000/docs`
7. Health-check: `http://localhost:8000/health`

### Переменные окружения (`.env`)
- `DATABASE_URL` – строка подключения к PostgreSQL
- `REDIS_URL` – строка подключения к Redis
- `SECRET_KEY` – секретный ключ для JWT и сессий
- `SMTP_*` – настройки SMTP-сервера для отправки email
- `FRONTEND_URL` – URL фронтенд-приложения для CORS

## Разработка

### Установка зависимостей (без Docker)
```bash
python -m venv venv
source venv/bin/activate  # или venv\Scripts\activate на Windows
pip install -r requirements.txt
```

### Запуск в режиме разработки
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Создание миграций
```bash
alembic revision --autogenerate -m "Описание изменений"
alembic upgrade head
```

### Запуск тестов
```bash
pytest
pytest --cov=app
```

## Деплоймент
Проект готов к деплою в облачные платформы (AWS, GCP, Azure) благодаря контейнеризации. Рекомендуется использовать:
- **PostgreSQL** как managed service (AWS RDS, Google Cloud SQL)
- **Redis** как managed service (ElastiCache, Memorystore)
- **Celery workers** в отдельном контейнере
- **Reverse proxy** (Nginx) для статики и балансировки нагрузки

## Лицензия
Проект является частью SaaS-платформы и может распространяться под лицензией, указанной в репозитории.

---
*Обновлено: май 2026*