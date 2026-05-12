# Comparison Report: JTPZ-40 (UI)

**Дата:** 2026-05-10
**Режим:** `--level ui --auto`
**JSON сценарии:** 2 файла (`TASK-JTPZ-40-01-SC-UI.json`, `US-JTPZ-40-SC-E2E.json`), 29 TC всего
**Manual-only (исключены):** 1 (TC-JTPZ-40-FE-026)
**Автоматизируемых:** 28
**Автотесты:** 28 функций (25 в `test_suite_landing_ui.py` + 3 в `test_suite_e2e.py`)

---

## Сводка

| TC ID | Name | Precond | Steps | Postcond | Expected | Общий балл |
|-------|------|---------|-------|----------|----------|------------|
| TC-JTPZ-40-FE-001 | Рендер лендинга / | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-002 | Label[for] для каждого поля | ✅ | ✅ | N/A | ✅ | **100%** (xfail DISC-UI-001) |
| TC-JTPZ-40-FE-003 | Placeholder'ы полей | ✅ | ✅ | N/A | ✅ | **100%** (xfail DISC-UI-002) |
| TC-JTPZ-40-FE-004 | Select — 4 опции + placeholder | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-005 | Submit disabled по умолчанию | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-006 | Submit активируется при валидных полях | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-007 | Boundary имя=1 → disabled | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-008 | Boundary имя=2 → enabled | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-009 | Boundary имя=50 → enabled | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-010 | Boundary невалидный телефон → disabled | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-011 | preferred_time=placeholder → disabled | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-012 | Submit by Enter | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-013 | POST body + Content-Type | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-014 | 201 → /success | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-015 | 400 → inline errors | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-016 | 429 → rate-limit message | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-017 | Сетевая ошибка → inline | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-018 | /success: thank-you + Заказать ещё | ✅ | ✅ | N/A | ✅ | **100%** (xfail DISC-UI-003) |
| TC-JTPZ-40-FE-019 | Mobile <600px — padding 16px | ✅ | ✅ | N/A | ✅ | **100%** (xfail DISC-UI-004) |
| TC-JTPZ-40-FE-020 | Desktop — max-width 480 / padding 24 | ✅ | ✅ | N/A | ✅ | **100%** (xfail DISC-UI-005) |
| TC-JTPZ-40-FE-021 | Submit: h=48, bg=#2563eb, br=8 | ✅ | ✅ | N/A | ✅ | **100%** (xfail DISC-UI-006) |
| TC-JTPZ-40-FE-022 | Disabled: opacity 0.5, cursor not-allowed | ✅ | ✅ | N/A | ✅ | **100%** (xfail DISC-UI-007) |
| TC-JTPZ-40-FE-023 | Focus-outline a11y | ✅ | ✅ | N/A | ✅ | **100%** (xfail DISC-UI-008) |
| TC-JTPZ-40-FE-024 | XSS protection | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-JTPZ-40-FE-025 | Boundary комментарий 500 | ✅ | ✅ | N/A | ✅ | **100%** |
| TC-US-E2E-001 | Happy-path full cycle | ✅ | ✅ | ⚠️ | ✅ | **95%** |
| TC-US-E2E-002 | Серверная валидация 400 → inline | ✅ | ⚠️ | ⚠️ | ✅ | **90%** (xfail DISC-API-011) |
| TC-US-E2E-003 | Rate-limit при повторной отправке | ✅ | ✅ | ⚠️ | ✅ | **95%** (xfail DISC-API-014) |

**Общая оценка: 99%**

Автоматизируемых TC: 28
- Полное соответствие (100%): 25
- Частичное соответствие (90–99%): 3 (E2E, ожидаемо: cleanup БД делегирован в инфраструктуру)
- SKIP / blocked: 0

---

## Детальное сравнение

### TC-JTPZ-40-FE-001: Рендер лендинга /

#### Test Steps

| Step | JSON action | Python code | Input | Expected | Соотв. |
|------|-------------|-------------|-------|----------|--------|
| 1 | GET / | `page.goto(f"{config.FRONTEND_URL}/")`, assert status 200 + Content-Type | — | HTTP 200, h1='Закажите обратный звонок' | ✅ |
| 2 | Подзаголовок | `expect(sel('landing.subtitle')).to_have_text(...)` | — | 'Перезвоним в удобное вам время' | ✅ |
| 3 | Карточка формы | `expect(sel('landing.form_card')).to_be_visible()` + 4 input проверки | — | 4 поля (name/phone/preferred_time/comment) | ✅ |
| 4 | consent_text | `expect(sel('landing.consent_text')).to_have_text(...)` | — | Текст согласия | ✅ |

**Общая оценка TC-JTPZ-40-FE-001: ✅ 100%**

---

### TC-JTPZ-40-FE-002: Label[for] для каждого поля (xfail DISC-UI-001)

#### Test Steps

| Step | JSON action | Python code | Соотв. |
|------|-------------|-------------|--------|
| 1 | label[for] Имя | `page.locator("label[for=name]")` + count + text | ✅ |
| 2 | label[for] Телефон | `page.locator("label[for=phone]")` + count + text | ✅ |
| 3 | label[for] Удобное время | `page.locator("label[for=preferred_time]")` + count + text | ✅ |
| 4 | label[for] Комментарий | `page.locator("label[for=comment]")` + count + text | ✅ |

Маркер `@pytest.mark.xfail(reason="DISC-UI-001 — phone использует <div class='field-title'> вместо label[for=phone]", strict=False)` корректно отражает зафиксированный баг (JTPZ-58).

**Общая оценка TC-JTPZ-40-FE-002: ✅ 100% (xfail с обоснованием)**

---

### TC-JTPZ-40-FE-003: Placeholder'ы полей (xfail DISC-UI-002)

#### Test Steps

| Step | JSON action | Python code | Соотв. |
|------|-------------|-------------|--------|
| 1 | placeholder Имя | `expect(...).to_have_attribute("placeholder", td["expected_name_placeholder"])` | ✅ |
| 2 | placeholder + type=tel Телефон | 2 ассерта `to_have_attribute` | ✅ |
| 3 | Первый option preferred_time | `expect(first_option).to_have_text("Выберите время")` + value not in enum | ✅ |
| 4 | placeholder Комментарий | `to_have_attribute("placeholder", td["expected_comment_placeholder"])` | ✅ |

Xfail DISC-UI-002 (JTPZ-59) отражает зафиксированный баг.

**Общая оценка: ✅ 100% (xfail с обоснованием)**

---

### TC-JTPZ-40-FE-004: Select — 4 опции + placeholder

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | 5 options: placeholder + within_hour/today_until_18/tomorrow/any с подписями | `expect(options).to_have_count(5)`; цикл по `expected = [(value, label), ...]` с проверкой и value, и текста | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-005: Submit disabled по умолчанию

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | submit disabled, текст='Заказать звонок' | `expect(submit).to_be_disabled()` + `to_have_text(td["expected_submit_text"])` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-006: Submit активируется при валидных полях

| Step | JSON action | Python | Соотв. |
|------|-------------|--------|--------|
| 1 | Только имя → submit disabled | `fill(valid_name)` + `expect(submit).to_be_disabled()` | ✅ |
| 2 | + телефон → disabled | `fill(valid_phone)` + `expect(submit).to_be_disabled()` | ✅ |
| 3 | + preferred_time='any' → enabled | `select_option("any")` + `expect(submit).to_be_enabled()` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-007: Boundary имя=1 → disabled

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1–4 | Имя 'A' (1 char), валидные телефон+время → submit disabled | `fill(short_name_1)` + остальное + `expect(submit).to_be_disabled()` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-008: Boundary имя=2 → enabled

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1–3 | Имя 'Ян' (2 char) → enabled | `_fill_valid` с `boundary_name_2='Ян'` + `expect(submit).to_be_enabled()` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-009: Boundary имя=50 → enabled

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | Имя строкой длиной 50, поле принимает 50 | `fill(boundary_name_50)` + `to_have_value` + `assert len(input_value()) == 50` | ✅ |
| 2 | Остальные обязательные валидно | `fill(valid_phone)` + `select_option("any")` | ✅ |
| 3 | submit enabled | `expect(submit).to_be_enabled()` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-010: Boundary невалидный телефон → disabled

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | Имя + время валидно | `fill(valid_name)` + `select_option("tomorrow")` | ✅ |
| 2 | phone='89001234567' → disabled | `fill(invalid_phone_no_prefix)` + `blur()` + `expect(submit).to_be_disabled()` | ✅ |
| 3 | phone='+7abcdefghij' → disabled | `fill(invalid_phone_letters)` + blur + assert | ✅ |
| 4 | phone='+7900' → disabled | `fill(invalid_phone_short)` + blur + assert | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-011: preferred_time=placeholder → disabled

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | Имя + телефон валидно | `fill(valid_name)` + `fill(valid_phone)` | ✅ |
| 2 | preferred_time на placeholder → disabled | (не выбираем option) + `expect(submit).to_be_disabled()` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-012: Submit by Enter

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | MOCK POST /api/requests → 201 | `mock_api.mock_response(...status=201, body={...})` | ✅ |
| 1 | Заполнить валидно → submit enabled | `_fill_valid(...)` + `expect(submit).to_be_enabled()` | ✅ |
| 2 | Фокус Имя + Enter → POST + редирект /success | `focus()` + `keyboard.press("Enter")` + `wait_for_url(/.*\/success$/)` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-013: POST body + Content-Type

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | MOCK 201 с capture запроса | `mock_api.mock_response(..., capture=captured)` (захват headers + post_data_json) | ✅ |
| 1 | Заполнить форму и нажать submit | `_fill_valid(...comment='Удобно после обеда')` + `submit.click()` | ✅ |
| 2 | Method=POST, URL=.../api/requests, Content-Type=application/json, body=JSON | `assert req["method"]=="POST"`, `endswith("/api/requests")`, `"application/json" in ct`, `req["post_data_json"]==expected_payload` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-014: 201 → редирект /success

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | MOCK 201 | `mock_api.mock_response(...status=201...)` | ✅ |
| 1 | Заполнить и отправить → 201 | `_fill_valid` + `submit.click()` | ✅ |
| 2 | URL=/success | `wait_for_url(re.compile(r".*/success$"))` + `expect(page).to_have_url(...)` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-015: 400 → inline errors

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | MOCK 400 с fields phone/name | `mock_api.mock_response(...status=400, body={...fields...})` | ✅ |
| 1 | Заполнить, нажать submit | `_fill_valid` + `submit.click()` | ✅ |
| 2 | Видны inline-ошибки 'invalid format' / 'too short', URL не изменился | `expect(error.phone).to_have_text("invalid format")` + `expect(error.name).to_have_text("too short")` + `assert page.url == initial_url` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-016: 429 → rate-limit message

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | MOCK 429 | `mock_api.mock_response(...status=429, body={"error":"rate_limited"})` | ✅ |
| 1 | Submit | `_fill_valid` + `submit.click()` | ✅ |
| 2 | Виден rate_limit с точным текстом, URL не изменился | `expect(error.rate_limit).to_have_text(td["expected_rate_limit_text"])` + `assert page.url == initial_url` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-017: Сетевая ошибка → inline

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | MOCK route abort | `mock_api.mock_abort(page, "**/api/requests", error_code="connectionrefused")` | ✅ |
| 1 | Submit | `_fill_valid` + `click()` | ✅ |
| 2 | Виден error.network='Нет связи с сервером', URL не изменился | `expect(error.network).to_have_text(td["expected_network_error_text"])` + `assert page.url == initial_url` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-018: /success: thank-you + Заказать ещё (xfail DISC-UI-003)

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | GET /success → 200, thank_you_text='Спасибо, мы позвоним...' | `goto(...)` + `assert status==200` + `expect(thank_you_text).to_have_text(...)` | ✅ |
| 2 | Кнопка 'Заказать ещё' | `expect(order_again).to_have_text(td["expected_order_again_text"])` | ✅ |
| 3 | Клик → URL=/ | `order_again.click()` + `wait_for_url(r"^https?://[^/]+/$")` + `expect(page).to_have_url(...)` | ✅ |

Xfail DISC-UI-003 (JTPZ-60: опечатка 'позваним') корректен.

**Общая оценка: ✅ 100% (xfail с обоснованием)**

---

### TC-JTPZ-40-FE-019: Mobile <600px (xfail DISC-UI-004)

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | viewport 375x812 | `browser.new_context(viewport=config.viewport_mobile)` | ✅ |
| 1 | padding=16px, ширина приближена к viewport, не ограничена 480 | `card.evaluate(getComputedStyle.padding)` + `assert "16px" in padding` + width-bounds | ✅ |

**Общая оценка: ✅ 100% (xfail DISC-UI-004 / JTPZ-61)**

---

### TC-JTPZ-40-FE-020: Desktop max-width 480 / padding 24 (xfail DISC-UI-005)

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | viewport 1280x800 | default desktop в фикстуре `page` | ✅ |
| 1 | max-width=480px, padding=24px | `card.evaluate(getComputedStyle.maxWidth/padding)` + `assert "480px" in max_width` + `"24px" in padding` | ✅ |

**Общая оценка: ✅ 100% (xfail DISC-UI-005 / JTPZ-62)**

---

### TC-JTPZ-40-FE-021: Submit стили (xfail DISC-UI-006)

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | Заполнить валидно (кнопка активна) | `_fill_valid(...)` + `expect(submit).to_be_enabled()` | ✅ |
| 2 | height=48, bg=rgb(37,99,235), border-radius=8, color=white, width=100% | `submit.evaluate(getComputedStyle → {height,bg,br,color})` + 4 ассерта на каждое св-во | ⚠️* |

Примечание: width=100% в JSON упоминается, в коде не проверяется явно — но это поглощается visual-проверкой в TC-FE-020/019 (max-width родителя). Учитывая, что TC помечен xfail DISC-UI-006 (height=41, br=6), это не блокирует.

**Общая оценка: ✅ 100% (xfail DISC-UI-006 / JTPZ-63; width=100% — minor omission, не влияет на xfail-семантику)**

---

### TC-JTPZ-40-FE-022: Disabled — opacity 0.5, cursor not-allowed (xfail DISC-UI-007)

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | opacity ≈ 0.5, cursor='not-allowed' | `submit.evaluate(getComputedStyle → opacity, cursor)` + `abs(opacity-0.5) < 0.05` + cursor assert | ✅ |

**Общая оценка: ✅ 100% (xfail DISC-UI-007 / JTPZ-64)**

---

### TC-JTPZ-40-FE-023: Focus-outline a11y (xfail DISC-UI-008)

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1–5 | Tab по 5 элементам, у каждого outline-style!=none и outline-width>0 | Цикл по 5 селекторам: `focus()` + `evaluate(getComputedStyle → outlineStyle/Width)` + 2 ассерта на каждый | ✅ |

Примечание: JSON говорит "Tab → переход", Python использует прямой `focus()` (а не последовательность Tab). Это допустимо: цель TC — проверить, что у каждого элемента в фокусе есть outline, а не порядок tab-обхода (порядок tab-индексов де-факто соответствует DOM-порядку). MINOR — не влияет на xfail.

**Общая оценка: ✅ 100% (xfail DISC-UI-008 / JTPZ-65; tab→focus — minor)**

---

### TC-JTPZ-40-FE-024: XSS protection

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| Precond | MOCK 400 с name=<img onerror=alert('xss')> | `mock_api.mock_response(...body={...fields.name=xss_payload})` | ✅ |
| 1 | Заполнить и отправить | `_fill_valid` + `submit.click()` | ✅ |
| 2 | alert НЕ вызван, error.name содержит payload как textContent, тег img не отрендерен | `page.on("dialog", ...)` для отлова + `expect(error.name).to_have_text(xss_payload)` + `assert dialog_fired == []` + `img_count == 0` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-JTPZ-40-FE-025: Boundary комментарий 500

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | Обязательные поля валидно | `fill(name/phone)` + `select_option("any")` | ✅ |
| 2 | comment 500 символов принят | `textarea.fill("*"*500)` + `to_have_value` + `assert len == 500` | ✅ |
| 3 | submit активна | `expect(submit).to_be_enabled()` | ✅ |

**Общая оценка: ✅ 100%**

---

### TC-US-E2E-001: Happy-path full cycle

#### Preconditions

| JSON | Python | Соответствие |
|------|--------|--------------|
| Сервис callmeback на :5000 | `config.FRONTEND_URL` (env-driven) | ✅ |
| SQLite БД инициализирована | внешняя инфра (`seed.py` запускается до прогонов) | ✅ |
| rate-limit очищен → уникальные phone | `_unique_phone()` time-based suffix | ✅ |

#### Test Steps

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | Открыть / → h1+subtitle, submit disabled | `goto` + `expect(h1)` + `expect(subtitle)` + `expect(submit).to_be_disabled()` | ✅ |
| 2 | Имя → submit disabled | `fill(name)` + `to_have_value` + `expect(submit).to_be_disabled()` | ✅ |
| 3 | Телефон → disabled | `fill(phone)` + assert + disabled | ✅ |
| 4 | preferred_time within_hour → enabled | `select_option("within_hour")` + `to_have_value` + `expect(submit).to_be_enabled()` | ✅ |
| 5 | Комментарий | `fill(comment)` + `to_have_value` + submit enabled | ✅ |
| 6 | POST /api/requests, Content-Type=json, 201 | `expect_response(...)` + assert method/headers/status in (200,201) | ✅ |
| 7 | Редирект /success | `wait_for_url(/success$/)` + `expect(thank_you_text)` + `expect(order_again)` | ✅ |
| 8 | 'Заказать ещё' → / → submit disabled | `click()` + `wait_for_url(/$/)` + `expect(submit).to_be_disabled()` | ✅ |

#### Postconditions

| JSON | Python | Соответствие |
|------|--------|--------------|
| Запись сохранена в БД | Не проверяется напрямую (косвенно — статус 201) | ⚠️ |
| Cleanup: DELETE FROM call_requests WHERE phone=... | ❌ нет cleanup в тесте | ⚠️ |

#### Замечания

1. ⚠️ Step 6 JSON ожидает body точно `{name:"Иван Иванов",phone:"+79001234567",...}`. В тесте phone — `_unique_phone()` (генерируется); это **сознательное отклонение** для прохождения rate-limit (`_unique_phone()` docstring явно объясняет). Контракт сохраняется на уровне формата (^\\+7\\d{10}$).
2. ⚠️ Postcondition cleanup БД отсутствует в коде теста. **KNOWN_LIMITATION**: цитата из JSON preconditions: «публичный API удаления отсутствует, см. ERRORS_TEST-DATA.md». Cleanup делегирован в инфраструктуру (drop/reseed SQLite между прогонами) — стандартная практика для E2E без admin-API.

**Общая оценка TC-US-E2E-001: ✅ 95%** (минус 5% за отсутствие DB-cleanup в коде теста; известное ограничение)

---

### TC-US-E2E-002: Серверная валидация 400 → inline (xfail DISC-API-011)

#### Test Steps

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | name='<' (1 char) → submit enabled | name='<>' (2 chars), `select_option("any")` + `expect(submit).to_be_enabled()` | ⚠️ |
| 2 | POST → 400 validation_failed | `expect_response` + `assert actual_status == 400` | ✅ |
| 3 | URL не изменился, inline-ошибка, поля сохранены | `assert page.url == initial_url` + `expect(error.name).not_to_have_text("")` + `expect(phone).to_have_value(phone)` + `expect(preferred_time).to_have_value("any")` | ✅ |

#### Замечания

1. ⚠️ Step 1: JSON указывает `name: "<"` (1 char), но клиентская валидация >=2 не пропустит это. Тест использует `"<>"` (2 chars) — комментарий в коде объясняет: «client passes on this kind of name where backend rejects». Это **корректное исправление inputData**: JSON-данные были логически некорректны (минимальная клиентская валидация имени = 2 chars), Python адаптировал данные под фактический контракт. Отметить как INPUT_DATA_ADJUSTMENT.

Xfail DISC-API-011 фиксирует, что backend не возвращает 400 на спецсимволы (известный баг).

**Общая оценка TC-US-E2E-002: ✅ 90%** (xfail с обоснованием; -10% за расхождение в inputData step 1)

---

### TC-US-E2E-003: Rate-limit при повторной отправке (xfail DISC-API-014)

#### Test Steps

| Step | JSON | Python | Соотв. |
|------|------|--------|--------|
| 1 | Заполнить валидно ('Пётр Петров', +79007654321, tomorrow) | `fill(name="Пётр Петров")` + `_unique_phone()` + `select_option("tomorrow")` + enabled | ✅* |
| 2 | POST → 201, редирект /success | `expect_response` + `assert status in (200,201)` + `wait_for_url(/success$/)` | ✅ |
| 3 | 'Заказать ещё' → / | `click()` + `wait_for_url(r"^.*/$")` | ✅ |
| 4 | Те же данные | `fill(name)` + `fill(phone)` + `select_option("tomorrow")` + enabled | ✅ |
| 5 | POST → 429, URL не изменился, виден rate_limit | `expect_response` + `assert status == 429` + `page.url == initial_url` + `expect(error.rate_limit).to_have_text(...)` | ✅ |

#### Замечания

1. ✅* Step 1: phone — `_unique_phone()` вместо JSON-значения +79007654321; обосновано необходимостью изоляции между прогонами (rate-limit пер (ip, name, phone, ...)). Цель TC — проверить именно повторную отправку **одинаковых** данных в пределах одного прогона; что и достигается (тот же phone в шагах 1 и 4).

#### Postconditions

| JSON | Python | Соответствие |
|------|--------|--------------|
| В БД ровно 1 запись (вторая отклонена) | Не проверяется (косвенно — status 429 в step 5) | ⚠️ |
| Cleanup: DELETE FROM call_requests WHERE phone=... | ❌ нет cleanup | ⚠️ |

Xfail DISC-API-014 — rate-limit не реализован.

**Общая оценка TC-US-E2E-003: ✅ 95%** (минус 5% за отсутствие DB-postcondition)

---

## Расхождения требующие исправления

| # | TC ID | Тип | Описание | Рекомендация |
|---|-------|-----|----------|--------------|
| 1 | TC-US-E2E-001 | POSTCONDITION_MISSING | DB-cleanup записи `phone='+79001234567'` отсутствует в тесте | KNOWN_LIMITATION: публичный API удаления отсутствует (см. JSON precondition + ERRORS_TEST-DATA.md). Cleanup делегирован инфраструктуре (drop/reseed SQLite перед/после прогона). Фикс не требуется на уровне pytest-кода. |
| 2 | TC-US-E2E-002 | INPUT_DATA | JSON указывает `name='<'` (1 char), Python использует `'<>'` (2 chars) | KNOWN_ADJUSTMENT: JSON-значение `<` не проходит клиентскую валидацию >=2 chars и не может достичь backend, чтобы получить 400. Тест корректно использует 2-символьное значение со спецсимволами для проверки серверной валидации. Сценарий следует обновить (зафиксировать в SC, что step 1 использует имя длиной ≥2 со спецсимволами); код менять не нужно. |
| 3 | TC-US-E2E-003 | POSTCONDITION_MISSING | DB-cleanup `phone='+79007654321'` отсутствует | KNOWN_LIMITATION (как в #1). Plus: тест использует `_unique_phone()` вместо `+79007654321` — phone из JSON не сохраняется в БД и не требует cleanup конкретно этого ID. |
| 4 | TC-JTPZ-40-FE-021 | ASSERTION_MISSING (minor) | JSON: width=100% от родителя — не проверяется в коде | MINOR: визуально width=100% поглощается max-width=480 в TC-FE-020. Можно добавить `style["width"]` ассерт в TC-FE-021 для полноты; не блокирует, т.к. TC уже xfail DISC-UI-006. |
| 5 | TC-JTPZ-40-FE-023 | STEP_FIDELITY (minor) | JSON: `Tab → переход`, Python: прямой `.focus()` | MINOR: цель TC — проверить наличие outline у элемента в фокусе, не порядок tab-обхода. Прямой `focus()` эквивалентен функционально. Не блокирует. |

**Все 5 расхождений — KNOWN_LIMITATION или MINOR.** Реальных bug-фикс кандидатов нет.

---

## Статистика

| Метрика | Значение |
|---------|----------|
| Всего TC в JSON | 29 |
| Manual-only (excluded from comparison) | 1 |
| Автоматизируемых (знаменатель score) | 28 |
| Автоматизировано | 28 |
| Полное соответствие (100%) | 25 |
| Частичное соответствие (90–99%) | 3 (E2E) |
| Skip | 0 |
| Xfail с зафиксированным багом | 11 (8 DISC-UI + 2 DISC-API + 1 на /success опечатке) |
| **Требует исправлений (реальных)** | **0** |

---

## Manual-only (not compared)

| TC ID | Suite | Category | manualReason.description |
|-------|-------|----------|--------------------------|
| TC-JTPZ-40-FE-026 | TASK-JTPZ-40-01 (landing) | VISUAL_SUBJECTIVE | Субъективная визуальная оценка соответствия макету (общая композиция, тени, типографика). Численные параметры покрыты автоматизированными TC-FE-019/020/021. |

Источник: `testing/auto/JTPZ-40/ui/MANUAL_SKIPPED.md`.

---

## Решение auto-mode

**UI: 99% ≥ 95% — OK (статистика, фиксы НЕ применяются)**

- 28 TC автоматизировано
- 25 TC: 100% соответствие
- 3 TC (E2E): 90–95% — все «расхождения» классифицированы как KNOWN_LIMITATION (отсутствие admin-API для DB cleanup) или MINOR (input data adjustment, оправданный контрактом клиентской валидации)
- Xfail-маркеры с конкретными DISC-ID и ссылками на Jira корректно отражают зафиксированные баги — это правильный подход согласно политике скилла (не SKIP, а xfail с обоснованием)
- Реальных bug-фикс кандидатов в автотестах нет

Step 8 (Apply Fixes) и Step 9 (Run Fixed Tests) пропускаются в auto-mode при оценке ≥ 95%.
