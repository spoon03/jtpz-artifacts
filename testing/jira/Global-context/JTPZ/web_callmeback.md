---
source_repos: [gitlab:ai-rnd/qa-benchmark-callmeback]
source_other: [templates/, static/js/]
created: 2026-05-03
updated: 2026-05-03
updated_by: global-context-builder
---

# Frontend: web_callmeback

> Источник: gitlab:ai-rnd/qa-benchmark-callmeback (templates/, static/js/, static/css/)
> Стек: vanilla JS / HTML5 / CSS3 (без фреймворков), server-side rendering через Jinja2

## 1. Роутинг

| Path | Page | Guard |
|------|------|-------|
| `/` | `index.html` — лендинг с формой заявки (US-1) | Нет |
| `/success` | `success.html` — страница подтверждения после отправки заявки | Нет |
| `/admin` | `admin.html` — админ-панель со списком заявок (US-2) | Нет на уровне HTML; защита на API (`GET /api/requests` требует Basic Auth — браузер сам покажет popup) |

## 2. API-вызовы (→ backend)

| Frontend action | Backend endpoint | Method |
|----------------|-----------------|--------|
| Submit формы заявки (`form.js`) | `/api/requests` | POST |
| Загрузка списка заявок при открытии `/admin` и при изменении фильтров (`admin.js`) | `/api/requests?status=...&page=...&phone=...&sort=...` | GET |
| Клик «Отметить обработанной» (`admin.js`) | `/api/requests/{id}` | PATCH |

## 3. Формы

### 3.1 Форма заявки (callback-form, `templates/index.html` + `static/js/form.js`)

| Поле | Тип | Обязательное | Валидация |
|------|-----|-------------|-----------|
| `name` | text input, `maxlength=50`, `autocomplete=name` | да | `length 2..50` (после trim) |
| `phone` | tel input, `placeholder="+7XXXXXXXXXX"`, `autocomplete=tel` | да | regex `/^\+7\d{10}$/` |
| `preferred_time` | select (5 опций: пустая «Выберите время» + 4 значения enum) | да | значение не пустое |
| `comment` | textarea, `rows=3`, `maxlength=500`, placeholder «Опишите, что вас интересует» | нет | `length <= 500` |

Поведение submit-кнопки:
- По умолчанию `disabled`.
- Активируется когда `validate()` возвращает `true` (все обязательные поля валидны).
- При submit — `fetch('/api/requests', {method: 'POST', headers: {Content-Type: 'application/json'}, body: JSON.stringify(payload)})`.
- При статусе 200/201 — `window.location = '/success'`.
- При 400 — раскладывает ошибки `data.fields` по соответствующим полям через `setError(k, msg)`.
- При 429 — общий `formError` «Слишком много запросов. Попробуйте позже».
- При сетевой ошибке — `formError` «Нет связи с сервером».

## 4. Auth flow

Cookies / session-токены не используются.

- Публичная часть (`/`, `/success`, `POST /api/requests`) — без авторизации.
- Админ-часть: `GET /api/requests` и `PATCH /api/requests/{id}` требуют HTTP Basic Auth.
  - При первом обращении из `/admin` браузер ловит `401` + `WWW-Authenticate: Basic realm="admin"` и показывает нативный диалог логин/пароль.
  - Кредлы хранятся браузером для домена; «Выйти» (`#logout-btn` в админке) — кнопка декларирована, но в JS её обработчик не реализован (сам Basic Auth логаут возможен только через очистку кеша или закрытие браузера).

## 5. Состояния UI (loading, error, empty)

- **Loading:** явных лоадеров нет. На страницах `/` и `/admin` контент рендерится сразу, данные подгружаются асинхронно.
- **Error (форма заявки):**
  - Inline `field-error` под каждым полем.
  - Общий `form-error` под кнопкой submit (для 429 и сетевых ошибок).
- **Error (админка):** `totalCounter.textContent = 'Ошибка загрузки'` при fetch-ошибке; `alert('Не удалось обновить заявку')` при ошибке PATCH; `alert('Войдите')` при 401.
- **Empty (админка):** declared в требованиях («Пока нет заявок» по центру таблицы), но в коде явной empty-state разметки нет — таблица просто остаётся пустой.

## 6. Role-based UI

- На фронте нет ролевой логики (`if role ===`) — две страницы изолированы, доступ к `/admin` фильтруется только через Basic Auth на API.
- В таблице админки строки с разным `status` визуально различаются:
  - `status: 'new'` — обычным цветом, есть кнопка «Отметить обработанной».
  - `status: 'handled'` — серым (класс `status-handled`), вместо кнопки — символ «—».

## 7. Модальные окна и нотификации

- Кастомных модалок нет.
- Нативные диалоги:
  - Browser Basic Auth popup при заходе на `/admin` без кредов.
  - `alert('Войдите')` — при 401 во время работы в админке.
  - `alert('Не удалось обновить заявку')` — при ошибке PATCH.
- Toast/snackbar отсутствуют.
