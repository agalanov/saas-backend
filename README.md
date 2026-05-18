# SaaS Backend MVP

Современный бэкенд для SaaS-платформы, построенный на FastAPI, PostgreSQL и Redis. Предоставляет API для управления рабочими пространствами, пользователями, приглашениями и аутентификацией.

## 🚀 Быстрый старт

### Требования
- Docker Desktop (или Docker Engine + Docker Compose)

### Запуск
1. Скопируйте файл окружения:
   ```bash
   cp .env.example .env
   ```
   При необходимости отредактируйте переменные в `.env`.

2. Запустите контейнеры:
   ```bash
   docker compose up -d --build
   ```

3. (Опционально) Заполните базу данных тестовыми данными:
   ```bash
   docker compose exec backend python seed/seed_data.py
   ```

4. Приложение будет доступно по адресу: [http://localhost:8000](http://localhost:8000)

5. Документация API (Swagger): [http://localhost:8000/docs](http://localhost:8000/docs)

## 📦 Стек технологий

### Бэкенд
- **Python 3.11+** – основной язык
- **FastAPI** – асинхронный веб-фреймворк
- **SQLAlchemy 2.0** – ORM с асинхронной поддержкой
- **Alembic** – миграции базы данных
- **Pydantic & Pydantic Settings** – валидация и конфигурация
- **JWT (python-jose)** – аутентификация
- **Passlib (bcrypt)** – хеширование паролей
- **Celery** – фоновые задачи
- **Redis** – брокер для Celery и кэш
- **AIOSMTPLib** – отправка email
- **Jinja2** – шаблоны email

### Базы данных и инфраструктура
- **PostgreSQL 16** – основная реляционная БД
- **Redis 7** – кэш и брокер
- **Docker & Docker Compose** – контейнеризация
- **Uvicorn** – ASGI-сервер

### Тестирование и разработка
- **Pytest** – фреймворк для тестов
- **Pytest-asyncio** – асинхронные тесты
- **Pytest-cov** – покрытие кода
- **HTTPX** – HTTP-клиент для тестов

## 🏗️ Архитектура

### Структура проекта
```
saas-backend/
├── app/                           # Основной код приложения
│   ├── api/v1/endpoints/         # Маршруты (auth, workspaces, invites, me, admin)
│   ├── core/                     # Ядро (конфиг, БД, исключения)
│   ├── models/                   # SQLAlchemy модели
│   ├── schemas/                  # Pydantic схемы (DTO)
│   ├── services/                 # Бизнес-логика
│   ├── tasks/                    # Фоновые задачи Celery
│   ├── middleware/               # Промежуточное ПО
│   └── main.py                   # Точка входа FastAPI
├── migrations/                   # Скрипты миграций Alembic
├── seed/                         # Скрипты для заполнения БД
├── tests/                        # Тесты
├── docker-compose.yml            # Конфигурация Docker Compose
├── Dockerfile                    # Docker-образ бэкенда
├── requirements.txt              # Зависимости Python
├── .env.example                  # Шаблон переменных окружения
└── README.md                     # Документация
```

### Ключевые компоненты
1. **FastAPI приложение** (`app/main.py`) – инициализация, middleware, роутеры.
2. **Модели данных** (`app/models/`) – User, Workspace, Invite, WorkspaceMember.
3. **Сервисный слой** (`app/services/`) – бизнес-логика.
4. **Фоновые задачи** (`app/tasks/`) – обработка email и уведомлений через Celery.
5. **Конфигурация** (`app/core/config.py`) – управление настройками через Pydantic Settings.
6. **Миграции** (`migrations/`) – управление схемой БД через Alembic.

## 🔧 Разработка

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

## 🌐 API Endpoints

- `POST /api/v1/auth/login` – вход в систему
- `POST /api/v1/auth/register` – регистрация
- `GET /api/v1/me` – информация о текущем пользователе
- `GET /api/v1/workspaces` – список рабочих пространств
- `POST /api/v1/workspaces` – создание workspace
- `POST /api/v1/invites` – создание приглашения
- `GET /api/v1/admin/users` – административный список пользователей

Полный список endpoints доступен в Swagger UI.

## ⚙️ Конфигурация

Основные переменные окружения (файл `.env`):

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/saas_db
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your-secret-key-here-change-in-production
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FRONTEND_URL=http://localhost:3000
```

## 🐛 Отладка

### Просмотр логов
```bash
docker compose logs -f backend
docker compose logs -f postgres
docker compose logs -f redis
```

### Остановка и очистка
```bash
docker compose down -v  # удаляет тома данных
```

## 📄 Лицензия

Проект является частью SaaS-платформы. Подробности лицензии – в репозитории.

---
*Обновлено: май 2026*
