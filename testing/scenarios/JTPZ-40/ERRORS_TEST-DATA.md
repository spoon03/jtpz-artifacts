# ERRORS_TEST-DATA: JTPZ-40

**Дата:** 2026-05-10
**Задача:** JTPZ-40 — Посетитель оставляет заявку на обратный звонок

## Сводка

| ID | Тестовые данные | Статус | Где использовано |
|----|-----------------|--------|------------------|
| TD-001 | Способ доступа к SQLite БД из тестов | **DEFERRED_TO_LEVEL_API** | TC-JTPZ-40-BE-001..006, 015, 018, 028, 030 (шаги SELECT) |
| TD-002 | Способ очистки in-memory rate-limit кэша между тестами | **DEFERRED_TO_LEVEL_API** | TC-JTPZ-40-BE-021, 022, 023 |
| TD-003 | Базовый URL сервиса в test/CI окружении | **CLOSED** | Все TC |
| TD-004 | Уникальные данные для параллельного прогона | **DEFERRED_TO_LEVEL_API** | Все TC, особенно rate-limit |
| TD-005 | UI-селекторы (SELECTORS.json) — лендинг и /success | **DEFERRED_TO_LEVEL_UI** | Все TC из TASK-JTPZ-40-01-SC-UI.json и US-JTPZ-40-SC-E2E.json |
| TD-006 | Mock-стратегия для backend в UI isolated тестах | **DEFERRED_TO_LEVEL_UI** | TC-JTPZ-40-FE-012..017, 024 |
| TD-007 | Способ имитации сетевой ошибки (fetch reject) в браузере | **DEFERRED_TO_LEVEL_UI** | TC-JTPZ-40-FE-017 |
| TD-008 | Точные тексты пользовательских сообщений (network/rate-limit) | **CLOSED** | TC-JTPZ-40-FE-016, 017; TC-US-E2E-003 |
| TD-009 | Cleanup E2E-заявок (нет публичного DELETE) | **CLOSED** | TC-US-E2E-001, TC-US-E2E-003 (postconditions) |

**Итог validation_before_automation:**
- CLOSED (окончательно): 3 (TD-003, TD-008, TD-009)
- DEFERRED_TO_LEVEL_API (решается на этапе test-automation-api/conftest.py): 3 (TD-001, TD-002, TD-004)
- DEFERRED_TO_LEVEL_UI (решается на этапе test-automation-ui / test-selectors-collector): 3 (TD-005, TD-006, TD-007)
- OPEN (требует ручной обработки): 0

---

## TD-001: Способ доступа к SQLite БД из тестов (DEFERRED_TO_LEVEL_API)

**Описание:** Многие сценарии содержат шаги верификации в БД: `SELECT name FROM call_requests WHERE id = <id>`. Необходимо определить, как тесты получают доступ к БД:
- Прямое подключение к файлу `call_requests.db` (путь из env `DB_PATH`).
- Через тестовый эндпоинт (нет в OpenAPI).
- Через GET /api/requests с Basic Auth (admin/admin123 из test_data.yaml) — но тогда верификация косвенная.

**Где использовано:** TC-JTPZ-40-BE-001, 002, 006, 015, 018, 028, 030 (шаги SELECT), а также для очистки postcondition.

**Placeholder:** `<db_access_method>` — выбрать перед автоматизацией.

**Решение (2026-05-10) [AUTO]:** DEFERRED_TO_LEVEL_API. Конкретная реализация (sqlite3 fixture, путь из `DB_PATH` env, helper-функция `assert_request_in_db(id, **fields)`) фиксируется на этапе `test-automation-api` в `conftest.py`. Источник: JTPZ_TECHNICAL_REQUIREMENTS.md (§ 4.1, env `DB_PATH`, default `call_requests.db`); test_data.yaml (`infrastructure.database.file_path`, `env_var: DB_PATH`).

**Рекомендация для test-automation-api:** sqlite3-fixture с подключением к `${DB_PATH}` (по умолчанию `call_requests.db`); хелперы `select_request_by_id(id)`, `delete_requests_by_phone(phone)`. На уровне сценария плейсхолдеры в шагах SELECT остаются как «Verify in DB: SELECT ...» — pytest-обёртка резолвит их в реальные SQL-запросы.

---

## TD-002: Способ очистки in-memory rate-limit кэша между тестами (DEFERRED_TO_LEVEL_API)

**Описание:** Rate-limit хранится в in-memory структуре сервиса. Тесты на rate-limit (TC-021/022/023) требуют гарантированно «чистого» состояния кэша.

**Способы:**
- Рестарт сервиса между тестами (медленно).
- Ожидание > 60 сек.
- Изменение одного из ключевых полей (name/phone/comment) между тестами для уникальности.

**Где использовано:** TC-JTPZ-40-BE-021, 022, 023, и косвенно во всех TC, использующих одинаковые `(name, phone, preferred_time, comment)` подряд.

**Placeholder:** `<rate_limit_reset_strategy>`.

**Решение (2026-05-10) [AUTO]:** DEFERRED_TO_LEVEL_API. Стратегия фиксируется в `conftest.py`/fixture'ах test-automation-api. Базовая стратегия: для большинства тестов — генерация уникальных значений (TD-004), для прицельных rate-limit-тестов (TC-021..023) — последовательный прогон в одном test-class'е без параллелизации (`@pytest.mark.serial` или xdist group), с фиксированными «целевыми» данными и очисткой через рестарт/manual reset. Источник: JTPZ_TECHNICAL_REQUIREMENTS.md (§ Non-Functional, rate-limit 60 сек/IP).

**Рекомендация для test-automation-api:** изолировать rate-limit-suite через `pytest.mark.no_parallel` + использовать уникальные phone-номера через TD-004 для всех остальных тестов.

---

## TD-003: Базовый URL сервиса в test/CI окружении (CLOSED)

**Описание:** В `services_endpoints.yaml` все окружения указывают `http://localhost:5000`. Это применимо только к локальному запуску. Для CI требуется параметризация.

**Где использовано:** Все TC.

**Placeholder:** `<API_BASE_URL>` (по умолчанию `http://localhost:5000`).

**Решение (2026-05-10) [AUTO]:** CLOSED. Источник: `services_endpoints.yaml` (все окружения = `http://localhost:5000`). Базовый URL читается из env-переменной `API_BASE_URL` со значением по умолчанию `http://localhost:5000`. Зафиксировано в test_data.yaml (см. ниже, секция `runtime.api_base_url`).

---

## TD-004: Уникальные данные для параллельного прогона (DEFERRED_TO_LEVEL_API)

**Описание:** При параллельном прогоне тесты с одинаковыми `(name, phone, preferred_time, comment)` будут срабатывать друг на друга rate-limit'ом, давая ложные 429.

**Где использовано:** Все TC, особенно негативные сценарии валидации, которые многократно используют `+79001234567`.

**Placeholder:** Шаблон `<unique_phone_per_test>` — например, `+790000XXXXX` со счётчиком, либо `comment` с unique_id.

**Решение (2026-05-10) [AUTO]:** DEFERRED_TO_LEVEL_API. Стратегия уникализации реализуется на уровне фикстур/factory в `conftest.py` test-automation-api. Согласованный подход:
- Для тестов, где значение phone не критично — генерация `+790` + `random 7 digits` (или счётчик процесса) через factory `unique_phone()`.
- Для тестов формата phone (TC-019, TC-020 и т.п.) — фиксированные значения из test_data.yaml.
- Дополнительно — уникальный `comment` с `uuid4()` для гарантированной уникализации rate-limit-ключа.

Источник: JTPZ_TECHNICAL_REQUIREMENTS.md (Non-Functional § rate-limit, source `request.remote_addr`); test_data.yaml (`sample_phones`).

**Рекомендация для test-automation-api:** фикстура `unique_request_payload()` возвращает payload с уникальными `phone` и `comment`; используется во всех TC, кроме явно фиксирующих формат phone.

---

## TD-005: UI-селекторы (SELECTORS.json) — лендинг и /success (DEFERRED_TO_LEVEL_UI)

**Описание:** UI-сценарии (TASK-JTPZ-40-01-SC-UI.json и E2E) используют placeholder'ы вида `${selector:landing.h1.title}`, `${selector:landing.input.name}`, `${selector:landing.submit_button}` и т.п. SELECTORS.json для JTPZ-40 пока не существует — он будет создан скиллом `test-selectors-collector` или `test-automation-ui` (Phase 2/on-the-fly).

**Список требуемых селекторов (минимум):**

Лендинг (`/`):
- `landing.h1.title` — заголовок «Закажите обратный звонок»
- `landing.subtitle` — подзаголовок «Перезвоним в удобное вам время»
- `landing.form_card` — карточка формы
- `landing.input.name` — поле «Имя»
- `landing.input.phone` — поле «Телефон»
- `landing.select.preferred_time` — поле «Удобное время»
- `landing.textarea.comment` — поле «Комментарий»
- `landing.submit_button` — кнопка «Заказать звонок»
- `landing.consent_text` — текст под кнопкой про обработку ПДн
- `landing.error.name` — inline-ошибка под полем Имя
- `landing.error.phone` — inline-ошибка под полем Телефон
- `landing.error.preferred_time` — inline-ошибка под select
- `landing.error.comment` — inline-ошибка под textarea
- `landing.error.rate_limit` — общее сообщение rate-limit
- `landing.error.network` — общее сообщение сетевой ошибки

Страница `/success`:
- `success.thank_you_text` — текст «Спасибо, мы позвоним вам в выбранное время»
- `success.order_again_button` — кнопка/ссылка «Заказать ещё»

**Где использовано:** Все TC в `TASK-JTPZ-40-01-SC-UI.json` и `US-JTPZ-40-SC-E2E.json`.

**Placeholder:** `${selector:<key>}` — будет резолвлен после запуска `test-selectors-collector`.

**Решение (2026-05-10) [AUTO]:** DEFERRED_TO_LEVEL_UI. Плейсхолдеры `${selector:...}` сохраняются в JSON-сценариях и резолвятся на стадии 2.5 (test-selectors-collector → SELECTORS.json) перед запуском `test-automation-ui` `--level ui`. Источник: web_callmeback.md (структура форм и страниц), JTPZ_TECHNICAL_REQUIREMENTS.md (templates index.html, success.html, admin.html).

**Рекомендация для следующего этапа:** `test-selectors-collector JTPZ-40` против запущенного `http://localhost:5000`.

---

## TD-006: Mock-стратегия для backend в UI isolated тестах (DEFERRED_TO_LEVEL_UI)

**Описание:** UI isolated TC (TC-JTPZ-40-FE-012..017, 024) полагаются на мокирование `POST /api/requests` с разными ответами (201, 400, 429) и сетевыми ошибками. Конкретный механизм — Playwright `route()` (рекомендуется) или прокси/MSW.

**Где использовано:** TC-JTPZ-40-FE-012, 013, 014, 015, 016, 017, 024.

**Placeholder:** `<mock_strategy>` (Playwright `page.route()` рекомендуется).

**Решение (2026-05-10) [AUTO]:** DEFERRED_TO_LEVEL_UI. Стратегия: Playwright `page.route('**/api/requests', handler)` — реализуется как набор pytest-fixture'ов в test-automation-ui (`mock_post_201`, `mock_post_400_validation`, `mock_post_429`, `mock_post_network_abort`). Источник: web_callmeback.md (POST /api/requests — единственный вызов backend из формы).

**Рекомендация для test-automation-ui:** в `conftest.py` UI-сьюта определить factory `mock_api_response(status, body=None, abort=None)` и использовать в TC-FE-012..017, 024.

---

## TD-007: Способ имитации сетевой ошибки (fetch reject) в браузере (DEFERRED_TO_LEVEL_UI)

**Описание:** TC-JTPZ-40-FE-017 проверяет поведение при сетевой ошибке. Способы:
- Playwright: `page.route('**/api/requests', route => route.abort('failed'))`.
- Снижение сети до offline через CDP.
- Невалидный URL.

**Где использовано:** TC-JTPZ-40-FE-017.

**Placeholder:** `<network_error_simulation>`.

**Решение (2026-05-10) [AUTO]:** DEFERRED_TO_LEVEL_UI. Принят способ Playwright `route.abort('failed')` — самый надёжный, не требует CDP-вмешательства. Реализуется как fixture `mock_post_network_abort` в test-automation-ui (см. TD-006). Источник: TD-006 (общая mock-стратегия).

---

## TD-008: Точные тексты пользовательских сообщений (network / rate-limit) (CLOSED)

**Описание:** Точные тексты сообщений на UI для случаев `429` и `fetch reject` не зафиксированы в требованиях (см. DISC-005). Тесты используют примерные тексты в `expectedResult`.

**Где использовано:**
- TC-JTPZ-40-FE-016 — текст rate-limit зафиксирован в требованиях («Похоже, заявка уже отправлена. Попробуйте чуть позже.»), но требует подтверждения 1-в-1.
- TC-JTPZ-40-FE-017 — текст сетевой ошибки не задан. Использован пример «Не удалось отправить заявку, проверьте соединение».
- TC-US-E2E-003 — аналогично rate-limit.

**Placeholder:** `<network_error_text>`, `<rate_limit_message_text>`.

**Решение (2026-05-10) [AUTO]:** CLOSED. Тексты согласованы по фактической реализации (DISC-005, см. NOTES.md п.5):
- 429 → `«Слишком много запросов. Попробуйте позже»`
- network → `«Нет связи с сервером»`

Источник: web_callmeback.md (§ 3.1 Поведение submit-кнопки). expectedResult в TC-JTPZ-40-FE-016, TC-JTPZ-40-FE-017, TC-US-E2E-003 уже обновлены на этапе discrepancies-fix.

---

## TD-009: Cleanup созданных E2E-заявок (нет публичного DELETE) (CLOSED)

**Описание:** В E2E-тестах TC-US-E2E-001 и TC-US-E2E-003 создаётся реальная запись в БД (postcondition: cleanup). Публичного DELETE-эндпоинта в API нет (только `PATCH status=handled` для админа). Прямое удаление через SQL — единственный путь.

**Где использовано:** TC-US-E2E-001 (postconditions), TC-US-E2E-003 (postconditions).

**Placeholder:** `<e2e_cleanup_strategy>`.

**Решение (2026-05-10) [AUTO]:** CLOSED. Принята стратегия изоляции через уникальные phone-номера (см. TD-004): каждый E2E-тест генерирует уникальный phone (`unique_phone()` factory), что обеспечивает отсутствие конфликтов между прогонами. Cleanup в postcondition выполняется через прямое подключение к SQLite (см. TD-001 / DEFERRED_TO_LEVEL_API): `DELETE FROM call_requests WHERE phone = '<test_phone>'`. Реализация — общая sqlite3-fixture, разделяемая API- и E2E-сьютами.

Источник: JTPZ_TECHNICAL_REQUIREMENTS.md (§ 4.1, единственная таблица call_requests; нет DELETE-эндпоинта в OpenAPI); api_callmeback.yaml.

**Рекомендация:** в test-automation-ui (E2E-сьют) использовать ту же sqlite3-fixture, что и в API-сьюте, через общий test-helpers пакет либо conftest.py верхнего уровня.
