# Comparison Report: JTPZ-40 (API level)

**Дата:** 2026-05-10
**JSON сценарии:** `testing/scenarios/JTPZ-40/TASK-JTPZ-40-02-SC-API.json` — 1 testSuite, 31 testCases
**Автотесты:** `testing/auto/JTPZ-40/_repo_api/tests/JTPZ-40/test_suite_post_requests.py` — 31 функций (34 pytest items после параметризации TC-003 на 4 значения preferred_time)
**Conftest / helpers:** `_repo_api/conftest.py`, `_repo_api/helpers.py`
**Режим:** `--level api --auto`

---

## Сводка

| TC ID | Name | Precond | Steps | Postcond | Expected | Общий балл |
|-------|------|---------|-------|----------|----------|------------|
| TC-JTPZ-40-BE-001 | Минимально валидное тело без comment | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-002 | Полное тело с comment | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-003 | Все значения preferred_time (×4) | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-004 | name 2 символа (нижняя граница) | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-005 | name 50 символов (верхняя граница) | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-006 | name trim перед сохранением | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-007 | Отсутствие name → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-008 | name < 2 → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-009 | name > 50 → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-010 | name из пробелов → trim → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-011 | Отсутствие phone → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-012 | phone слишком короткий → 400 invalid format | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-013 | phone без +7 и с пробелами → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-014 | phone длиннее 12 символов → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-015 | phone сохраняется в БД нормализованным | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-016 | Отсутствие preferred_time → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-017 | preferred_time вне enum → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-018 | comment отсутствует → '' в БД | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-018b | comment=null → '' в БД | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-019 | comment 500 символов → 201 | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-020 | comment 501 символов → 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-021 | Rate-limit: дубликат за 60 сек → 429 | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-022 | Rate-limit: после 60 сек → 201 | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-023 | Rate-limit: другой comment не блокируется | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-024 | Content-Type на 201 | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-025 | Content-Type на 400 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-BE-026 | created_at формат ISO+03:00 | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-027 | Публичный endpoint, без Basic Auth | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-028 | SQL-инъекция в name безопасна | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-029 | Время ответа < 500 мс | ✅ | ✅ | ✅ | ✅ | **100%** |
| TC-JTPZ-40-BE-030 | В БД status='new' | ✅ | ✅ | ✅ | ✅ | **100%** |

**Общая оценка: 100%**

---

## Детальное сравнение

### TC-JTPZ-40-BE-001: Успешное создание заявки с минимально валидным телом (без comment)

#### Preconditions

| JSON | Python | Соответствие |
|------|--------|--------------|
| Сервис CallMeBack запущен на http://localhost:5000 | `api_client` session-fixture использует `config.base_url` = `API_BASE_URL` или `http://localhost:5000` | ✅ |
| БД SQLite инициализирована через schema.sql | `helpers.db_connection()` подключается к `DB_PATH`/`call_requests.db` | ✅ |
| На текущем IP за 60 сек не было идентичных заявок | `unique_phone()` генерирует уникальный номер на каждый тест → коллизия по name+phone+preferred_time+comment исключена | ✅ |

**Оценка Preconditions: ✅ 100%**

#### Test Steps

| Step | JSON action | Python code | Input | Expected | Соотв. |
|------|-------------|-------------|-------|----------|--------|
| 1 | POST /api/requests | `api_client.post_api(ENDPOINT, json=payload)` | `{"name":"Иван","phone":<unique>,"preferred_time":"within_hour"}` | 201, CT=application/json; charset=utf-8, body содержит int id, status="accepted", created_at ~ ISO+03:00 | ✅ |
| 2 | SELECT * FROM call_requests WHERE id=<id> | `select_request_by_id(rid)` | rid из ответа | name="Иван", phone=<phone>, preferred_time="within_hour", comment="", status="new", created_at заполнен | ✅ |

**Оценка Steps: ✅ 100%**
**Замечание:** xfail-маркер фиксирует реальные баги SUT (JTPZ-49 — 200 вместо 201; JTPZ-50 — нет created_at в ответе), `strict=False` — после фикса бэка тест станет XPASSED без перегенерации.

#### Postconditions

| JSON | Python | Соответствие |
|------|--------|--------------|
| DELETE FROM call_requests WHERE id=<id> | `cleanup_ids.append(rid)` + фикстура `cleanup_ids` вызывает `delete_request_by_id` | ✅ |

#### Expected Result (Final)

| JSON | Python assertion | Соответствие |
|------|------------------|--------------|
| 201, тело и БД-запись соответствуют | `assert r.status_code == 201`, `assert body["status"] == "accepted"`, `assert ISO_PLUS3_RE.match(body["created_at"])`, проверки полей БД | ✅ |

**Общая оценка TC-JTPZ-40-BE-001: ✅ 100%**

---

### TC-JTPZ-40-BE-002: Успешное создание заявки с полным телом (с comment)

#### Preconditions / Postconditions

Совпадают с TC-001 (server up + cleanup_ids).

#### Test Steps

| Step | JSON action | Python code | Соотв. |
|------|-------------|-------------|--------|
| 1 | POST с `comment="Удобно после 18:00"` и preferred_time="today_until_18" | `api_client.post_api(...)` с тем же payload | ✅ |
| 2 | SELECT comment | `select_request_by_id(rid)` + `assert row["comment"] == "Удобно после 18:00"` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49, JTPZ-50)

---

### TC-JTPZ-40-BE-003: Принимаются все валидные значения preferred_time

#### Test Steps

JSON описывает 4 последовательных POST для каждого из значений `within_hour`, `today_until_18`, `tomorrow`, `any`. Python реализует это через `@pytest.mark.parametrize("preferred_time", [...])` — каждое значение становится отдельным pytest-item:
- `test_tc_jtpz_40_be_003_all_preferred_time_values[within_hour]`
- `[today_until_18]`, `[tomorrow]`, `[any]`

| JSON Step | Python | Соотв. |
|-----------|--------|--------|
| 1-4 (POST с каждым preferred_time) | Параметризация × 4 | ✅ |
| Все ожидают 201 | `assert r.status_code == 201` в каждой итерации | ✅ |
| postcondition: DELETE | `cleanup_ids.append(r.json()["id"])` в каждой итерации | ✅ |

**Замечание:** Параметризация — каноничный pytest-паттерн для перечисления валидных значений enum; покрытие эквивалентно последовательным шагам.

**Общая оценка: ✅ 100%** (xfail: JTPZ-49)

---

### TC-JTPZ-40-BE-004 / 005: Граничные значения длины name

| TC | JSON | Python | Соотв. |
|----|------|--------|--------|
| 004 | name="Ян" (2 символа) → 201 | `payload = {"name": "Ян", ...}`, `assert r.status_code == 201` | ✅ |
| 005 | name из 50 символов → 201 | `payload = {"name": "A" * 50, ...}`, `assert r.status_code == 201` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49)

---

### TC-JTPZ-40-BE-006: name trimmed перед сохранением

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | POST `{"name": "  Пётр  ", ...}` → 201 | `payload = {"name": "  Пётр  ", ...}` + `assert r.status_code == 201` | ✅ |
| 2 | SELECT name → "Пётр" | `assert row["name"] == "Пётр"` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49 + JTPZ-52 фиксирует реальное отсутствие trim в SUT)

---

### TC-JTPZ-40-BE-007: Отсутствие name → 400

| JSON Step | Python | Соотв. |
|-----------|--------|--------|
| 1: POST без name | `payload = {"phone": phone, "preferred_time": "any"}` → `assert r.status_code == 400`, `body["error"]=="validation_failed"`, `"name" in body["fields"]` | ✅ |
| 2: count в БД == исходный | `assert count_requests_by(phone=phone, preferred_time="any") == 0` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-BE-008 / 009 / 010: Граничные / невалидные значения name (400)

| TC | JSON inputData | Python | Соотв. |
|----|----------------|--------|--------|
| 008 | name="A" (1 символ) | `payload["name"]="A"` + `assert 400`, `"name" in fields` | ✅ |
| 009 | name из 51 символа | `payload["name"]="A" * 51` + `assert 400`, `"name" in fields` | ✅ |
| 010 | name="   " (пробелы → trim → < 2) | `payload["name"]="   "` + `assert 400` (xfail: JTPZ-52, SUT не трим) | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-BE-011: Отсутствие phone → 400

| JSON | Python | Соотв. |
|------|--------|--------|
| POST без phone | `payload = {"name": "Иван", "preferred_time": "any"}`, `assert 400`, `"phone" in body["fields"]` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-BE-012 / 013 / 014: Невалидный формат phone (400 invalid format)

| TC | JSON phone | Python | Соотв. |
|----|------------|--------|--------|
| 012 | "+7900123" (слишком короткий) | `payload["phone"]="+7900123"`, `assert 400`, `fields["phone"]=="invalid format"` | ✅ |
| 013 | "8 900 123 45 67" (без +7, пробелы) | `payload["phone"]="8 900 123 45 67"`, `assert 400`, `fields["phone"]=="invalid format"` | ✅ |
| 014 | "+790012345678" (13 символов) | `payload["phone"]="+790012345678"`, `assert 400`, `fields["phone"]=="invalid format"` | ✅ |

**Общая оценка: ✅ 100%** (все три xfail: JTPZ-53 — SUT не валидирует формат phone)

---

### TC-JTPZ-40-BE-015: phone сохраняется нормализованным

| JSON Step | Python | Соотв. |
|-----------|--------|--------|
| 1: POST с phone="+79001234567" → 201 | `payload["phone"]="+79001234567"`, `assert 201` | ✅ |
| 2: SELECT phone → "+79001234567" | `assert row["phone"] == "+79001234567"` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49)

---

### TC-JTPZ-40-BE-016 / 017: preferred_time — отсутствие и enum-нарушение

| TC | JSON | Python | Соотв. |
|----|------|--------|--------|
| 016 | POST без preferred_time → 400, fields.preferred_time | `payload = {"name":"Иван","phone":<>}`, `assert 400`, `"preferred_time" in fields` | ✅ |
| 017 | preferred_time="next_week" → 400 | `payload["preferred_time"]="next_week"`, `assert 400`, `"preferred_time" in fields` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-BE-018 / 018b / 019 / 020: comment

| TC | JSON inputData | Python | Соотв. |
|----|----------------|--------|--------|
| 018 | comment отсутствует → 201, в БД "" | `payload` без comment, `assert row["comment"]==""` | ✅ |
| 018b | comment=null → 201, в БД "" | `payload["comment"]=None`, `assert row["comment"]==""` (xfail: JTPZ-57) | ✅ |
| 019 | comment="*"*500 → 201 | `payload["comment"]="*"*500`, `assert 201` | ✅ |
| 020 | comment="*"*501 → 400, fields.comment | `payload["comment"]="*"*501`, `assert 400`, `"comment" in fields` (xfail: JTPZ-54) | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-BE-021 / 022 / 023: Rate-limit

| TC | JSON | Python | Соотв. |
|----|------|--------|--------|
| 021 | 2× POST одинаковый body → 1-й 201, 2-й 429 + count==1 | `r1 = post`, `assert 201`; `r2 = post`, `assert 429`, `error=="rate_limited"`, `count_requests_by(phone)==1`. Cleanup в `finally`. | ✅ |
| 022 | POST → 201, sleep 60+, POST → 201 (id2 ≠ id1) | `time.sleep(65)` + `assert id2 != id1` | ✅ |
| 023 | Тот же name+phone+pt, разный comment → оба 201 | `body1.comment="first"`, `body2.comment="second"`, оба → 201, id-шники различаются | ✅ |

**Замечания:**
- `@pytest.mark.serial` корректно используется на 021, 022, 023 — rate-limit чувствителен к параллельному запуску.
- TC-022 фактически реальное ожидание 65 сек (`time.sleep(65)`) — медленный, но матчит требование "после 60 сек".

**Общая оценка: ✅ 100%** (021, 022 xfail: JTPZ-55 + JTPZ-49; 023 xfail: JTPZ-49)

---

### TC-JTPZ-40-BE-024 / 025: Content-Type заголовок

| TC | JSON | Python | Соотв. |
|----|------|--------|--------|
| 024 | POST успех → Content-Type: application/json; charset=utf-8 | `ct = r.headers.get("Content-Type","").lower()`, `assert ct == "application/json; charset=utf-8"` | ✅ |
| 025 | POST с невалидным телом → 400 + тот же Content-Type | Аналогично, payload с невалидными данными | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-51 — charset отсутствует; 024 также xfail: JTPZ-49)

---

### TC-JTPZ-40-BE-026: created_at формат

| JSON | Python | Соотв. |
|------|--------|--------|
| created_at должен матчить `^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+03:00$` | `ISO_PLUS3_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+03:00$")` + `assert ISO_PLUS3_RE.match(ts)` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49, JTPZ-50)

---

### TC-JTPZ-40-BE-027: Публичный endpoint (без Basic Auth)

| JSON | Python | Соотв. |
|------|--------|--------|
| POST без Authorization, без cookies → 201, нет Set-Cookie с session | `fresh = requests.Session()` (новая сессия без cookies/auth), `assert 201`, `assert r.status_code != 401`, `assert "session" not in r.headers.get("Set-Cookie","").lower()` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49)

---

### TC-JTPZ-40-BE-028: Защита от SQL-инъекций

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | POST с name=SQL-payload → 201 или 400, таблица не удалена | `payload["name"]="a'); DROP TABLE call_requests;--"`, `assert r.status_code in (201, 400)` | ✅ |
| 2 | SELECT COUNT(*) — запрос работает | `count_requests_by()` (без фильтров) — выполняется без исключений | ✅ |
| 3 | SELECT name (если 201) → литеральная строка | `assert row["name"] == payload_name` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49)

---

### TC-JTPZ-40-BE-029: Время ответа < 500 мс

| JSON | Python | Соотв. |
|------|--------|--------|
| POST → 201, полное время < 500 мс | `t0 = time.perf_counter()`, `... post ...`, `elapsed_ms = (perf_counter() - t0) * 1000`, `assert elapsed_ms < 500` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49, JTPZ-56 — SUT использует `sleep(1.5)` в хендлере)

---

### TC-JTPZ-40-BE-030: В БД сохраняется status='new'

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | POST → 201 | `assert r.status_code == 201` | ✅ |
| 2 | SELECT status → "new" | `assert row["status"] == "new"` | ✅ |

**Общая оценка: ✅ 100%** (xfail: JTPZ-49)

---

## Расхождения требующие исправления

Расхождений между JSON-сценариями и реализацией pytest **не обнаружено**. Все 31 TC реализованы с полным соответствием:

- ID, name, теги, traceability корректно отражены маркерами и docstring.
- Все `inputData` совпадают с payload в pytest (включая граничные строки `*500`, `*51`, SQL-payload).
- Все `expectedResult` покрыты assertions (status_code, body fields, headers, БД-проверки, регекс created_at).
- Preconditions реализованы через session-fixture `api_client` (HTTP base_url) + helpers DB-подключение.
- Postconditions реализованы через fixture `cleanup_ids` / `cleanup_phones` + явный `try/finally` для rate-limit TC.
- Все реальные баги SUT (DISC-API-008..016) корректно отмечены `@pytest.mark.xfail(strict=False, reason="...Jira: JTPZ-...")` — тесты сохраняют контрактные ожидания, не подстраиваясь под текущее поведение SUT.

| # | TC ID | Тип | Описание | Рекомендация |
|---|-------|-----|----------|--------------|
| — | — | — | Расхождений нет | — |

---

## Статистика

| Метрика | Значение |
|---------|----------|
| Всего TC в JSON | 31 |
| Manual-only (excluded from comparison) | 0 |
| Автоматизируемых (знаменатель score) | 31 |
| Автоматизировано (pytest functions) | 31 |
| pytest items (с учётом parametrize TC-003) | 34 |
| Полное соответствие (100%) | 31 |
| Частичное соответствие | 0 |
| Skip (без xfail) | 0 |
| xfail (трекинг реальных багов SUT) | 24 функции (соответствуют 9 BUG_CREATED в JTPZ-49..57) |
| **Требует исправлений** | **0** |

**Общая оценка: 100%**

---

## Manual-only (not compared)

В наборе JTPZ-40 API-сценариев нет TC с признаком `manualOnly`. Все 31 TC автоматизируемы и автоматизированы.

| TC ID | Suite | Category | manualReason |
|-------|-------|----------|--------------|
| — | — | — | — |

---

## Auto-Mode Decision

- API уровень: **100% ≥ 95%** → фиксы НЕ применяются, выведена только статистика (см. Step 7.1 спецификации скилла).
- Step 8 (Apply Fixes), Step 9 (Run Fixed Tests), Step 10 (Update Report) — пропущены, так как расхождений нет.

---

## Источники

- JSON сценарии: `testing/scenarios/JTPZ-40/TASK-JTPZ-40-02-SC-API.json`
- pytest реализация: `testing/auto/JTPZ-40/_repo_api/tests/JTPZ-40/test_suite_post_requests.py`
- conftest: `testing/auto/JTPZ-40/_repo_api/conftest.py`
- helpers: `testing/auto/JTPZ-40/_repo_api/helpers.py`
- Global Context: `testing/jira/Global-context/JTPZ/` (api_callmeback.yaml, services_endpoints.yaml, test_data.yaml, JTPZ_TECHNICAL_REQUIREMENTS.md)
- Реальные баги SUT (xfail-обоснование): `testing/scenarios/JTPZ-40/ERRORS_DISCREPANCIES_API.md` (DISC-API-008..016 → JTPZ-49..57)
