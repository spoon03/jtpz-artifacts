---
source_jira: JTPZ-40
jira_status: Сделать
jira_priority: Medium
jira_assignee: Unassigned
decomposed: 2026-05-10
task_type: Backend
---

# TASK-JTPZ-40-02: Эндпоинт `POST /api/requests` (Backend)

## 1. Описание

Реализовать публичный REST-эндпоинт `POST /api/requests` для приёма заявок на обратный звонок: валидация входных данных, нормализация телефона, защита от двойного клика (rate-limit на одинаковую заявку с одного IP в 60 сек), сохранение в SQLite-таблицу `call_requests`, возврат `201 Created` с идентификатором и временем создания.

Реализация — Flask 3.0.3, файл `app.py` (роут, валидация, rate-limit), `db.py` (DAO), `schema.sql` (DDL).

## 2. Функциональные требования (ФТ)

### Контракт эндпоинта

- **F-JTPZ-40-BE-01**: Маршрут `POST /api/requests` принимает запрос с заголовком `Content-Type: application/json`.
- **F-JTPZ-40-BE-02**: Эндпоинт публичный — Basic Auth не требуется.
- **F-JTPZ-40-BE-03**: Тело запроса — JSON с обязательными полями `name`, `phone`, `preferred_time` и опциональным `comment`.
- **F-JTPZ-40-BE-04**: Все ответы возвращаются с заголовком `Content-Type: application/json; charset=utf-8`.

### Валидация входных данных

- **F-JTPZ-40-BE-05**: Поле `name` валидируется как строка длиной 2–50 символов после trim. При нарушении — `400 Bad Request` с `{"error": "validation_failed", "fields": {"name": "..."}}`. *Парное требование (UI feedback): F-JTPZ-40-FE-15 — отображение inline-ошибки.*
- **F-JTPZ-40-BE-06**: Поле `phone` валидируется по регулярному выражению `^\+7\d{10}$` (12 символов). При нарушении — `400 Bad Request` с `{"error": "validation_failed", "fields": {"phone": "invalid format"}}`.
- **F-JTPZ-40-BE-07**: Поле `preferred_time` валидируется как enum со значениями `within_hour`, `today_until_18`, `tomorrow`, `any`. При нарушении — `400 Bad Request`.
- **F-JTPZ-40-BE-08**: Поле `comment` валидируется как строка длиной до 500 символов (опционально). При нарушении — `400 Bad Request`.
- **F-JTPZ-40-BE-09**: При отсутствии любого из обязательных полей возвращается `400 Bad Request` с указанием полей в `fields`.

### Защита от двойного клика (rate-limit)

- **F-JTPZ-40-BE-10**: Эндпоинт хранит in-memory (или эквивалент) запись об отправленных заявках с ключом `(client_ip, name, phone, preferred_time, comment)` и временем создания.
- **F-JTPZ-40-BE-11**: Если по тому же ключу уже есть запись младше 60 секунд, возвращается `429 Too Many Requests` с телом `{"error": "rate_limited"}`. Заявка в БД не сохраняется. *Парное требование (UI feedback): F-JTPZ-40-FE-16 — отображение сообщения о повторной отправке.*
- **F-JTPZ-40-BE-12**: По истечении 60 секунд та же заявка с того же IP принимается повторно.

### Сохранение и нормализация

- **F-JTPZ-40-BE-13**: Поле `phone` перед сохранением нормализуется к виду `+7XXXXXXXXXX` (только цифры с плюсом, без пробелов и дефисов).
- **F-JTPZ-40-BE-14**: При успешной валидации создаётся запись в таблице `call_requests` с полями: `name` (после trim), `phone` (нормализованный), `preferred_time`, `comment` (или пустая строка при отсутствии), `created_at` (текущий момент в Europe/Moscow), `status = 'new'`.
- **F-JTPZ-40-BE-15**: Все SQL-запросы используют параметризацию (никакой конкатенации строк).

### Успешный ответ

- **F-JTPZ-40-BE-16**: При успешном сохранении возвращается `201 Created` с телом `{"id": <int>, "status": "accepted", "created_at": "<ISO>"}`.
- **F-JTPZ-40-BE-17**: Поле `created_at` в ответе имеет формат `YYYY-MM-DDTHH:MM:SS+03:00` (часовой пояс Europe/Moscow).

## 3. Нефункциональные требования (НФ)

### Безопасность

- **NF-JTPZ-40-BE-01**: SQL-запросы выполняются только через параметризацию (никакой конкатенации, защита от SQL-инъекций).
- **NF-JTPZ-40-BE-02**: Эндпоинт `POST /api/requests` не требует авторизации (публичный).
- **NF-JTPZ-40-BE-03**: Cookies / сессии не используются.

### Данные

- **NF-JTPZ-40-BE-04**: Телефон в БД хранится в нормализованном виде `+7XXXXXXXXXX` независимо от исходного формата ввода.
- **NF-JTPZ-40-BE-05**: Временные метки `created_at` хранятся и возвращаются в формате `YYYY-MM-DDTHH:MM:SS+03:00` (Europe/Moscow).

### Производительность

- **NF-JTPZ-40-BE-06**: Время обработки одного запроса `POST /api/requests` не превышает 500 мс при <10 000 записей в БД.

## 4. Acceptance Criteria (AC)

### Успешное создание заявки

- **AC-JTPZ-40-BE-01**: `POST /api/requests` с валидным телом `{"name": "Иван", "phone": "+79001234567", "preferred_time": "within_hour"}` возвращает `201 Created` с телом, содержащим целочисленный `id`, `status: "accepted"` и `created_at` в формате `YYYY-MM-DDTHH:MM:SS+03:00`.
- **AC-JTPZ-40-BE-02**: После успешного создания в таблице `call_requests` появляется запись с `name`, `phone`, `preferred_time`, `comment`, `created_at`, `status = 'new'`.
- **AC-JTPZ-40-BE-03**: Ответ содержит заголовок `Content-Type: application/json; charset=utf-8`.

### Валидация: имя

- **AC-JTPZ-40-BE-04**: `POST /api/requests` без поля `name` возвращает `400 Bad Request` с `{"error": "validation_failed", "fields": {"name": "..."}}`.
- **AC-JTPZ-40-BE-05**: `POST /api/requests` с `name` короче 2 символов возвращает `400`.
- **AC-JTPZ-40-BE-06**: `POST /api/requests` с `name` длиннее 50 символов возвращает `400`.

### Валидация: телефон

- **AC-JTPZ-40-BE-07**: `POST /api/requests` без поля `phone` возвращает `400 Bad Request`.
- **AC-JTPZ-40-BE-08**: `POST /api/requests` с `phone = "+7900123"` (короткий) возвращает `400 Bad Request` с `fields.phone = "invalid format"`.
- **AC-JTPZ-40-BE-09**: `POST /api/requests` с `phone = "8 900 123 45 67"` (с пробелами / без `+7`) возвращает `400 Bad Request`.
- **AC-JTPZ-40-BE-10**: `POST /api/requests` с `phone = "+79001234567"` принимается, в БД сохраняется `+79001234567`.

### Валидация: удобное время

- **AC-JTPZ-40-BE-11**: `POST /api/requests` без поля `preferred_time` возвращает `400 Bad Request`.
- **AC-JTPZ-40-BE-12**: `POST /api/requests` с `preferred_time = "next_week"` (вне enum) возвращает `400 Bad Request`.
- **AC-JTPZ-40-BE-13**: `POST /api/requests` с любым из значений `within_hour`, `today_until_18`, `tomorrow`, `any` принимается.

### Валидация: комментарий

- **AC-JTPZ-40-BE-14**: `POST /api/requests` без поля `comment` принимается успешно (комментарий опциональный).
- **AC-JTPZ-40-BE-15**: `POST /api/requests` с `comment` длиннее 500 символов возвращает `400 Bad Request`.

### Защита от двойного клика

- **AC-JTPZ-40-BE-16**: Повторный `POST /api/requests` с теми же значениями `name` + `phone` + `preferred_time` + `comment` с того же IP в течение 60 секунд возвращает `429 Too Many Requests` с телом `{"error": "rate_limited"}`.
- **AC-JTPZ-40-BE-17**: При срабатывании rate-limit запись в БД не создаётся.
- **AC-JTPZ-40-BE-18**: Через 60 секунд та же заявка с того же IP принимается повторно (`201`).
- **AC-JTPZ-40-BE-19**: Заявка с одинаковыми данными, но изменённым `comment` (отличается от предыдущей) принимается без срабатывания rate-limit.

## 5. Спецификация

- **API-контракт:** `testing/jira/Global-context/JTPZ/api_callmeback.yaml` — путь `/api/requests` метод `POST`.
- **Схема БД:** `testing/jira/Global-context/JTPZ/JTPZ_TECHNICAL_REQUIREMENTS.md` — таблица `call_requests`.
- **Реализация:** `app.py` (роут, валидация, rate-limit), `db.py` (DAO insert), `schema.sql` (DDL `call_requests`).
- **Стек:** Python 3.11+, Flask 3.0.3, SQLite.

## 6. Зависимости

- Таблица `call_requests` должна быть создана через `schema.sql` / `seed.py` до первого запроса.
- TASK-JTPZ-40-01 (Frontend) использует данный эндпоинт; контракт фиксирован в `api_callmeback.yaml` и должен соответствовать ответам реализации.
