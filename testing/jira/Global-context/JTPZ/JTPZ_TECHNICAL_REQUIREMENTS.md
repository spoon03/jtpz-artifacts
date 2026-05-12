---
source_repos: [gitlab:ai-rnd/qa-benchmark-callmeback]
source_other: [docs/REQUIREMENTS.md (Non-Functional)]
created: 2026-05-03
updated: 2026-05-03
updated_by: global-context-builder
---

# Технические требования JTPZ (CallMeBack)

> Источники: gitlab:ai-rnd/qa-benchmark-callmeback (app.py, db.py, schema.sql, requirements.txt, templates/, static/)
> Дата анализа: 2026-05-03

## 1. Компоненты системы

| Компонент | Стек | Назначение |
|-----------|------|-----------|
| `callmeback` | Python 3.11+, Flask 3.0.3 | Монолитное приложение: backend (REST API) + server-side rendering (Jinja2 шаблоны) + статика (vanilla JS/HTML/CSS) |

Структура внутри сервиса:
- `app.py` — Flask-роуты, middleware (Basic Auth), валидация, обработчики ошибок
- `db.py` — DAO-слой для SQLite (insert/get/update/clear)
- `schema.sql` — DDL единственной таблицы
- `seed.py` — наполнение БД sample-данными
- `templates/` — Jinja2 шаблоны страниц (`index.html`, `success.html`, `admin.html`)
- `static/js/` — vanilla JS: `form.js` (валидация формы), `admin.js` (логика админки)
- `static/css/styles.css` — стили

## 2. Инфраструктура и деплой

Инфраструктурных файлов в репозитории нет (нет `Dockerfile`, `docker-compose.yaml`, `.gitlab-ci.yml`, `k8s/`).

Запуск локальный:
- `python -m venv venv && pip install -r requirements.txt`
- `python seed.py` — инициализация БД и наполнение
- `python app.py` — запуск Flask dev-сервера на `0.0.0.0:5000`

Конфигурация через переменные окружения:

| Переменная | По умолчанию | Назначение |
|------------|--------------|-----------|
| `ADMIN_LOGIN` | `admin` | Логин для Basic Auth админки |
| `ADMIN_PASSWORD` | `admin123` | Пароль для Basic Auth админки |
| `DB_PATH` | `call_requests.db` | Путь к файлу SQLite БД |

### 2.1 Общие эндпоинты (health, metrics)

Не реализованы. Нет `/health`, `/metrics`, `/ready`.

## 3. Аутентификация и авторизация

- Тип: **HTTP Basic Auth** (стандарт RFC 7617).
- Cookies / сессии **не используются**.
- Защищённые эндпоинты:
  - `GET /api/requests` — требует Basic Auth (декоратор `@require_auth`)
  - `PATCH /api/requests/{id}` — **в коде декоратор `@require_auth` отсутствует** (расхождение с REQUIREMENTS.md / API_CONTRACT.md, требующими защиту)
- Публичный эндпоинт: `POST /api/requests`.
- При неуспешной авторизации возвращается `401 Unauthorized` с body `{"error": "unauthorized"}` и заголовком `WWW-Authenticate: Basic realm="admin"`.
- HTML-страницы (`/`, `/success`, `/admin`) Basic Auth НЕ требуют — защищён только API. Админ-страница рендерится всем, но JS подгружает данные через защищённый API.

## 4. Базы данных

### 4.1 Таблицы (из миграций)

Используется SQLite, одна таблица — определение в `schema.sql`:

#### `call_requests`

| Колонка | Тип | NOT NULL | Default | Описание |
|---------|-----|----------|---------|----------|
| `id` | INTEGER PRIMARY KEY AUTOINCREMENT | да | — | Идентификатор |
| `name` | TEXT | да | — | Имя посетителя |
| `phone` | TEXT | да | — | Телефон |
| `preferred_time` | TEXT | да | — | Удобное время (`within_hour`/`today_until_18`/`tomorrow`/`any`) |
| `comment` | TEXT | нет | `''` | Комментарий |
| `created_at` | TEXT | да | — | Дата создания (ISO 8601 строкой) |
| `status` | TEXT | да | `'new'` | Статус (`new`/`handled`) |

Индексы:
- `idx_created_at` ON `call_requests(created_at)` — для сортировки/выборки по дате
- `idx_status` ON `call_requests(status)` — для фильтрации по статусу

## 5. Межсервисное взаимодействие

### 5.1 REST

Внешних REST-интеграций нет. API сервиса описан в `api_callmeback.yaml`.

### 5.2 Kafka

Не используется.

### 5.3 gRPC

Не используется.

## 6. Мониторинг и логирование

Специализированных решений нет. Используется встроенный логгер Flask в режиме `DEBUG=True` и `PROPAGATE_EXCEPTIONS=True`. Метрики (Prometheus и т.п.) не экспортируются.

### Non-Functional требования (из REQUIREMENTS.md)

**Безопасность:**
- Пользовательские строки (имя, комментарий) должны экранироваться при отображении в админке (никакого innerHTML с raw-значениями).
- SQL — только параметризованные запросы (без конкатенации).
- Защищённые эндпоинты — Basic Auth.
- Rate-limit: одна и та же заявка с одного IP в 60 сек — отклоняется.

**Производительность:**
- Список заявок открывается за <500ms при 10 000 записях в БД (требуются индексы на `created_at`, `status`).
- `GET /api/requests` — пагинация обязательна, не более 20 записей за раз.

**Данные:**
- Телефон в API/UI — нормализован к виду `+7XXXXXXXXXX`.
- Временные метки — Europe/Moscow, формат `YYYY-MM-DDTHH:MM:SS+03:00` в API и `DD.MM.YYYY HH:MM` в UI.

**Доступность (a11y):**
- Все input'ы — связанный `<label for="...">`.
- Submit доступен по Enter из любого поля формы.
- Видимый focus-outline на всех интерактивных элементах.
