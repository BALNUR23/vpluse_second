# В Плюсе — Backend (Django + PostgreSQL)

## Быстрый старт

### 1. Создай базу данных PostgreSQL
```sql
CREATE DATABASE vpluse_db;
CREATE USER vpluse_user WITH PASSWORD 'твой_пароль';
GRANT ALL PRIVILEGES ON DATABASE vpluse_db TO vpluse_user;
```

### 2. Настрой окружение
```bash
cd vpluse_backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Отредактируй .env — укажи DB_PASSWORD и остальные параметры
```

### 3. Миграции и запуск
```bash
python manage.py makemigrations
python manage.py migrate
python seed_data.py             # заполнить тестовыми данными
python manage.py runserver
```

API доступен по адресу: http://localhost:8000/api/

---

## Структура API

| Метод | URL | Описание |
|-------|-----|----------|
| POST | `/api/auth/login/` | Вход (возвращает JWT) |
| POST | `/api/auth/logout/` | Выход (blacklist refresh) |
| GET/PATCH | `/api/auth/me/` | Мой профиль |
| GET | `/api/auth/users/` | Список пользователей (admin+) |
| POST | `/api/auth/users/` | Создать пользователя (admin+) |
| PATCH | `/api/auth/users/{id}/toggle_status/` | Блокировка (admin+) |
| PATCH | `/api/auth/users/{id}/set_role/` | Сменить роль (superadmin) |
| GET/POST | `/api/auth/departments/` | Отделы |
| GET/POST | `/api/auth/positions/` | Должности |
| GET/POST | `/api/core/news/` | Новости |
| GET/POST | `/api/content/regulations/` | Регламенты |
| GET/POST | `/api/content/instructions/` | FAQ/Инструкции |
| GET | `/api/onboarding/my/` | Мой онбординг |
| GET/POST | `/api/onboarding/reports/` | Ежедневные отчёты |
| POST | `/api/onboarding/reports/{id}/review/` | Проверить отчёт (admin+) |
| GET/POST | `/api/schedules/work-schedules/` | Шаблоны графиков |
| GET/POST | `/api/schedules/user-schedules/` | Назначенные графики |
| GET | `/api/schedules/user-schedules/mine/` | Мой график |
| GET/POST | `/api/schedules/holidays/` | Праздничные дни |
| GET/POST | `/api/feedback/tickets/` | Обращения |
| POST | `/api/feedback/tickets/{id}/reply/` | Ответить на обращение (admin+) |
| GET | `/api/core/audit/` | Лог действий (superadmin) |

---

## Роли

| Роль | Slug | Доступ |
|------|------|--------|
| Стажёр | `intern` | Онбординг, регламенты, профиль |
| Сотрудник | `employee` | Регламенты, профиль, обратная связь |
| Проект-менеджер | `projectmanager` | + задачи команды |
| Администратор | `admin` | Управление пользователями, контентом, онбордингом |
| Суперадминистратор | `superadmin` | Полный доступ, отделы/должности, система |

---

## Переменные окружения (.env)

```
SECRET_KEY=...
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=vpluse_db
DB_USER=postgres
DB_PASSWORD=...
DB_HOST=localhost
DB_PORT=5432
```
