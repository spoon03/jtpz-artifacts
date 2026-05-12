# ERRORS_DISCREPANCIES_API: JTPZ-40

**Дата валидации:** 2026-05-10
**Стенд:** http://localhost:5000 (CallMeBack, локальный dev)
**Источник:** test-automation-api (Phase 3 debug & validate)
**Задача:** JTPZ-40 — Посетитель оставляет заявку на обратный звонок

> **Внимание.** Все 9 расхождений ниже — реальные дефекты бэкенда (`callmeback`),
> обнаруженные при прогоне сгенерированных pytest-тестов против запущенного
> SUT. Ожидаемое поведение взято из контракта (`api_callmeback.yaml` +
> `JTPZ_TECHNICAL_REQUIREMENTS.md`), фактическое — из ответов SUT.

---

## Сводка

| ID | Требование / TC | Тип | Severity | Статус | Jira |
|----|-----------------|-----|----------|--------|------|
| DISC-API-008 | F-JTPZ-40-BE-03, AC-JTPZ-40-BE-01 | BUG_BACKEND | HIGH | **BUG_CREATED** | [JTPZ-49](https://jira.xyzcorp.com/browse/JTPZ-49) |
| DISC-API-009 | F-JTPZ-40-BE-17, AC-JTPZ-40-BE-01 | RESPONSE_FIELD_MISSING | HIGH | **BUG_CREATED** | [JTPZ-50](https://jira.xyzcorp.com/browse/JTPZ-50) |
| DISC-API-010 | F-JTPZ-40-BE-04, AC-JTPZ-40-BE-03 | TEXT_MISMATCH | MEDIUM | **BUG_CREATED** | [JTPZ-51](https://jira.xyzcorp.com/browse/JTPZ-51) |
| DISC-API-011 | F-JTPZ-40-BE-05, AC-JTPZ-40-BE-02 / AC-JTPZ-40-BE-05 | BUG_MISSING_VALIDATION | HIGH | **BUG_CREATED** | [JTPZ-52](https://jira.xyzcorp.com/browse/JTPZ-52) |
| DISC-API-012 | F-JTPZ-40-BE-06, AC-JTPZ-40-BE-08 / AC-JTPZ-40-BE-09 | BUG_MISSING_VALIDATION | HIGH | **BUG_CREATED** | [JTPZ-53](https://jira.xyzcorp.com/browse/JTPZ-53) |
| DISC-API-013 | F-JTPZ-40-BE-08, AC-JTPZ-40-BE-15 | BUG_MISSING_VALIDATION | HIGH | **BUG_CREATED** | [JTPZ-54](https://jira.xyzcorp.com/browse/JTPZ-54) |
| DISC-API-014 | F-JTPZ-40-BE-10, F-JTPZ-40-BE-11, AC-JTPZ-40-BE-16/17 | BUG_BACKEND | HIGH | **BUG_CREATED** | [JTPZ-55](https://jira.xyzcorp.com/browse/JTPZ-55) |
| DISC-API-015 | NF-JTPZ-40-BE-06, AC-JTPZ-40-BE-01 | BUG_BACKEND | HIGH | **BUG_CREATED** | [JTPZ-56](https://jira.xyzcorp.com/browse/JTPZ-56) |
| DISC-API-016 | F-JTPZ-40-BE-08 / OpenAPI nullable:true | BUG_BACKEND | MEDIUM | **BUG_CREATED** | [JTPZ-57](https://jira.xyzcorp.com/browse/JTPZ-57) |

---

### DISC-API-008: BUG_BACKEND — POST /api/requests возвращает 200 вместо 201 (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** BUG_BACKEND
**Severity:** HIGH

**Связанные TC:** TC-JTPZ-40-BE-001, 002, 003 (×4 параметризации), 004, 005, 006, 015, 018, 019, 021, 022, 023, 024, 026, 027, 028, 029, 030

**Ожидаемое:** HTTP 201 Created при успешном создании заявки (см. `api_callmeback.yaml` §`paths./api/requests.post.responses.'201'`).

**Факт:** SUT отвечает HTTP 200 OK на каждый успешный POST. Тело корректное, но статус-код не соответствует контракту.

Пример:
```
POST /api/requests {"name":"Иван","phone":"+79001234567","preferred_time":"within_hour"}
→ HTTP 200
  {"id": 166, "status": "accepted"}
```

**Источник в коде:** `app.py:create_request` — `return jsonify({"id": new_id, "status": "accepted"}), 200` (нужно `201`).

**Влияние:** Все позитивные сценарии создания заявки падают. Клиенты, проверяющие 201 (REST best practice / OpenAPI compliance), будут считать запрос неуспешным.

**Рекомендация:** Изменить return на `201` в `create_request()`.

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-49](https://jira.xyzcorp.com/browse/JTPZ-49). Автотесты помечены xfail.

---

### DISC-API-009: RESPONSE_FIELD_MISSING — В ответе на POST отсутствует поле created_at (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** RESPONSE_FIELD_MISSING
**Severity:** HIGH

**Связанные TC:** TC-JTPZ-40-BE-001, 002, 024, 026

**Ожидаемое:** Тело ответа содержит `{id, status, created_at}` с `created_at` в формате `YYYY-MM-DDTHH:MM:SS+03:00` (см. OpenAPI и AC-JTPZ-40-BE-01).

**Факт:** Тело содержит только `{id, status}`. `created_at` записывается в БД, но НЕ возвращается клиенту:
```
{"id": 166, "status": "accepted"}
```
Дополнительно: значение в БД сохраняется в UTC-формате `YYYY-MM-DDTHH:MM:SS.ffffffZ` (исходник `datetime.utcnow().isoformat() + "Z"`), что противоречит требованию Europe/Moscow + смещение `+03:00`.

**Влияние:** Клиент не может показать время приёма заявки без второго запроса. На /success-странице нет данных.

**Рекомендация:** Добавить `created_at` в тело ответа, генерировать в `+03:00` (например, `datetime.now(zoneinfo.ZoneInfo("Europe/Moscow")).isoformat(timespec="seconds")`).

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-50](https://jira.xyzcorp.com/browse/JTPZ-50). Автотесты помечены xfail.

---

### DISC-API-010: TEXT_MISMATCH — Content-Type без charset=utf-8 (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** TEXT_MISMATCH
**Severity:** MEDIUM

**Связанные TC:** TC-JTPZ-40-BE-024, 025

**Ожидаемое:** `Content-Type: application/json; charset=utf-8` (см. F-JTPZ-40-BE-04, OpenAPI описание info).

**Факт:** SUT отвечает `Content-Type: application/json` (без `charset=utf-8`).

**Влияние:** Клиенты, явно проверяющие кодировку, могут отвергнуть ответ. Кириллица в JSON может интерпретироваться неправильно в редких сценариях.

**Рекомендация:** Использовать Flask `Response(..., mimetype="application/json; charset=utf-8")` или Set-Header.

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-51](https://jira.xyzcorp.com/browse/JTPZ-51). Автотесты помечены xfail.

---

### DISC-API-011: BUG_MISSING_VALIDATION — Имя не обрезается (trim) перед валидацией и сохранением (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** BUG_MISSING_VALIDATION
**Severity:** HIGH

**Связанные TC:** TC-JTPZ-40-BE-006 (positive trim), TC-JTPZ-40-BE-010 (3 пробела → 400)

**Ожидаемое:**
- `"  Пётр  "` → trim → сохранение `"Пётр"`.
- `"   "` (3 пробела) → trim → 0 символов → 400 validation_failed.

**Факт:** `app.py:validate_payload` проверяет `len(name)` без trim. Строка `"   "` (длина 3) считается валидной → 201 (точнее 200, см. DISC-API-008), сохраняется как есть. Аналогично `"  Пётр  "` сохраняется с пробелами.

**Влияние:** Реальные пользовательские заявки попадают в БД с лишними пробелами; пустые/whitespace-only заявки принимаются.

**Рекомендация:** В `validate_payload` использовать `name = name.strip()` ПЕРЕД проверкой длины и сохранением.

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-52](https://jira.xyzcorp.com/browse/JTPZ-52). Автотесты помечены xfail.

---

### DISC-API-012: BUG_MISSING_VALIDATION — Phone не валидируется по формату ^\+7\d{10}$ (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** BUG_MISSING_VALIDATION
**Severity:** HIGH

**Связанные TC:** TC-JTPZ-40-BE-012 (`+7900123`), TC-JTPZ-40-BE-013 (`8 900 123 45 67`), TC-JTPZ-40-BE-014 (`+790012345678`)

**Ожидаемое:** Согласно OpenAPI и F-JTPZ-40-BE-06: `phone` должен соответствовать regex `^\+7\d{10}$` (ровно `+7` + 10 цифр, всего 12 символов). Несоответствие → 400 с `fields.phone = "invalid format"`.

**Факт:** В `app.py:validate_payload` для phone проверка только `isinstance(phone, str) and phone` — не пуста, и всё. Любая непустая строка принимается. SUT возвращает 200 для всех «битых» phone.

**Влияние:** В БД попадают мусорные/невалидные телефонные номера; невозможно нормализовать данные для звонков обратно.

**Рекомендация:** Добавить `re.fullmatch(r"^\+7\d{10}$", phone)` в `validate_payload`; при несоответствии — `errors["phone"] = "invalid format"`.

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-53](https://jira.xyzcorp.com/browse/JTPZ-53). Автотесты помечены xfail.

---

### DISC-API-013: BUG_MISSING_VALIDATION — Comment не ограничен 500 символами (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** BUG_MISSING_VALIDATION
**Severity:** HIGH

**Связанные TC:** TC-JTPZ-40-BE-020 (comment 501 char → ожидалось 400)

**Ожидаемое:** `comment` ≤ 500 символов (F-JTPZ-40-BE-08, OpenAPI maxLength=500). Превышение → 400 с `fields.comment`.

**Факт:** `app.py:validate_payload` ограничивает comment 10000 символами (`elif len(comment) > 10000:`). 501-символьный comment принимается.

**Влияние:** В БД попадают неограниченно длинные комментарии. Контракт OpenAPI нарушен; UI/админка может ломаться на длинных строках.

**Рекомендация:** Изменить порог с 10000 на 500 в `validate_payload`.

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-54](https://jira.xyzcorp.com/browse/JTPZ-54). Автотесты помечены xfail.

---

### DISC-API-014: BUG_BACKEND — Rate-limit не реализован (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** BUG_BACKEND (missing feature)
**Severity:** HIGH

**Связанные TC:** TC-JTPZ-40-BE-021 (повтор < 60 сек → ожидалось 429), TC-JTPZ-40-BE-022, TC-JTPZ-40-BE-023

**Ожидаемое:** Защита от двойного клика: одинаковая заявка (name+phone+preferred_time+comment) с того же IP в течение 60 сек → 429 `{"error": "rate_limited"}` (F-JTPZ-40-BE-10/11, NF-JTPZ-40-BE-04, OpenAPI 429).

**Факт:** В `app.py:create_request` нет проверки rate-limit. Повторный идентичный POST через 0 мс возвращает новый id (200, новая запись в БД).

**Влияние:** Не выполняется требование «защита от двойного клика». Возможны дубли заявок и спам.

**Рекомендация:** Добавить in-memory словарь `{(client_ip, name, phone, preferred_time, comment): last_ts}` с TTL 60 сек; при попадании → 429.

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-55](https://jira.xyzcorp.com/browse/JTPZ-55). Автотесты помечены xfail.

---

### DISC-API-015: BUG_BACKEND — Время ответа > 500 мс (sleep(1.5) в обработчике) (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** BUG_BACKEND (performance)
**Severity:** HIGH

**Связанные TC:** TC-JTPZ-40-BE-029 (response time < 500 ms)

**Ожидаемое:** Полное время обработки POST `< 500 ms` (NF-JTPZ-40-BE-06, AC-JTPZ-40-BE-01).

**Факт:** В `app.py:create_request` присутствует строка `time.sleep(1.5)  # Notify the operator synchronously (SMS gateway ping).` Каждый запрос занимает ≥ 1.5 сек. Замер: ~1.7 сек end-to-end.

**Влияние:** UI «зависает» на ≥1.5 сек при каждой отправке формы. Грубо нарушается NFR.

**Рекомендация:** Удалить `time.sleep(1.5)`; если действительно нужна нотификация — выполнять асинхронно (фоновая задача, очередь).

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-56](https://jira.xyzcorp.com/browse/JTPZ-56). Автотесты помечены xfail.

---

### DISC-API-016: BUG_BACKEND — comment=null отвергается как 400 «must be string» (BUG_CREATED)

**Источник:** test-automation-api, Phase 3
**Тип:** BUG_BACKEND
**Severity:** MEDIUM

**Связанные TC:** TC-JTPZ-40-BE-018b

**Ожидаемое:** Согласно OpenAPI `comment: nullable: true` и решению DISC-003: `null` ≡ отсутствие поля → 201, в БД сохраняется `''`.

**Факт:** SUT отвечает 400 `{"error":"validation_failed","fields":{"comment":"must be string"}}`. В коде `validate_payload`: `if not isinstance(comment, str): errors["comment"] = "must be string"`.

**Влияние:** Контракт OpenAPI противоречит реализации; клиенты, явно передающие `comment: null`, получают ошибку.

**Рекомендация:** В `validate_payload`: `comment = data.get("comment") or ""` (или явная проверка `if comment is None: comment = ""`). Затем проверка `isinstance(comment, str)` уже на нормализованном значении.

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-57](https://jira.xyzcorp.com/browse/JTPZ-57). Автотесты помечены xfail.

---
