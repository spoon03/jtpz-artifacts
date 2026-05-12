# ERRORS_DISCREPANCIES_UI: JTPZ-40

**Дата валидации:** 2026-05-10
**Стенд:** http://localhost:5000 (CallMeBack, локальный dev из services_endpoints.yaml)
**Источник:** test-automation-ui, Phase 2 — debug (mode: automator)

---

## Сводка

| ID | Тип | Требование/TC | Severity | Статус |
|----|-----|---------------|----------|--------|
| DISC-UI-001 | BUG_UI_BEHAVIOR_MISMATCH | F-JTPZ-40-FE-09 / AC-JTPZ-40-FE-02 / TC-JTPZ-40-FE-002 | MEDIUM | BUG_CREATED ([JTPZ-58](https://jira.xyzcorp.com/browse/JTPZ-58)) |
| DISC-UI-002 | BUG_UI_BEHAVIOR_MISMATCH | F-JTPZ-40-FE-05/06/08 / TC-JTPZ-40-FE-003 | LOW | BUG_CREATED ([JTPZ-59](https://jira.xyzcorp.com/browse/JTPZ-59)) |
| DISC-UI-003 | TEXT_MISMATCH | F-JTPZ-40-FE-18 / AC-JTPZ-40-FE-12 / TC-JTPZ-40-FE-018 | LOW | BUG_CREATED ([JTPZ-60](https://jira.xyzcorp.com/browse/JTPZ-60)) |
| DISC-UI-004 | BUG_UI_BEHAVIOR_MISMATCH | NF-JTPZ-40-FE-09 / AC-JTPZ-40-FE-16 / TC-JTPZ-40-FE-019 | LOW | BUG_CREATED ([JTPZ-61](https://jira.xyzcorp.com/browse/JTPZ-61)) |
| DISC-UI-005 | BUG_UI_BEHAVIOR_MISMATCH | NF-JTPZ-40-FE-01/04 / AC-JTPZ-40-FE-14 / TC-JTPZ-40-FE-020 | LOW | BUG_CREATED ([JTPZ-62](https://jira.xyzcorp.com/browse/JTPZ-62)) |
| DISC-UI-006 | BUG_UI_BEHAVIOR_MISMATCH | NF-JTPZ-40-FE-06 / AC-JTPZ-40-FE-15 / TC-JTPZ-40-FE-021 | LOW | BUG_CREATED ([JTPZ-63](https://jira.xyzcorp.com/browse/JTPZ-63)) |
| DISC-UI-007 | BUG_UI_BEHAVIOR_MISMATCH | NF-JTPZ-40-FE-07 / AC-JTPZ-40-FE-15 / TC-JTPZ-40-FE-022 | LOW | BUG_CREATED ([JTPZ-64](https://jira.xyzcorp.com/browse/JTPZ-64)) |
| DISC-UI-008 | BUG_UI_BEHAVIOR_MISMATCH | NF-JTPZ-40-FE-10 / AC-JTPZ-40-FE-17 / TC-JTPZ-40-FE-023 | MEDIUM | BUG_CREATED ([JTPZ-65](https://jira.xyzcorp.com/browse/JTPZ-65)) |

> Дополнительно: E2E-002 и E2E-003 падают из-за уже известных backend-багов
> (DISC-API-011 — отсутствие validation+trim для name; DISC-API-014 — отсутствие rate-limit).
> Эти TC помечены `xfail` со ссылкой на API-discrepancies. Новые UI-DISC не заводим.

---

### DISC-UI-001: BUG_UI_BEHAVIOR_MISMATCH — Поле "Телефон" не имеет связанного `<label for=phone>` (BUG_CREATED)

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-58](https://jira.xyzcorp.com/browse/JTPZ-58). Тест TC-JTPZ-40-FE-002 помечен `xfail` со ссылкой на Jira-задачу.


**Источник:** test-automation-ui, Phase 2 — debug
**Тип:** BUG_UI_BEHAVIOR_MISMATCH
**Требование/TC:** F-JTPZ-40-FE-09 / AC-JTPZ-40-FE-02 — каждое поле формы должно иметь связанный `<label for="...">`. TC-JTPZ-40-FE-002.
**Severity:** MEDIUM

**Ожидаемое:** Поле `<input id="phone">` имеет связанный `<label for="phone">Телефон</label>` (a11y: скринридер должен корректно ассоциировать подпись с полем; клик по подписи должен фокусировать input).

**Факт:** В HTML лендинга (`/`) для поля Телефон используется конструкция `<div class="field-title">Телефон</div>` вместо `<label for="phone">`. У всех остальных полей (name, preferred_time, comment) — `<label for>` присутствуют. Элемент `label[for=phone]` отсутствует в DOM (`count = 0`).

**Влияние:**
- TC-JTPZ-40-FE-002 падает (assertion `expect(label[for=phone]).to_have_count(1)` → 0).
- Нарушение a11y: скринридеры не озвучивают связь подпись→поле для Телефон.

**Evidence:**
- `curl http://localhost:5000/` → строка `<div class="field-title">Телефон</div>` вместо `<label for="phone">Телефон</label>`.

**Рекомендация:** Заменить `<div class="field-title">Телефон</div>` на `<label for="phone">Телефон</label>` в `templates/index.html` (или аналог).

---

### DISC-UI-002: BUG_UI_BEHAVIOR_MISMATCH — Placeholder'ы полей не соответствуют контракту (BUG_CREATED)

**Решение (2026-05-10):** БАГ — Дефект подтверждён, создан [JTPZ-59](https://jira.xyzcorp.com/browse/JTPZ-59). Тест TC-JTPZ-40-FE-003 помечен `xfail` со ссылкой на Jira-задачу.


**Источник:** test-automation-ui, Phase 2 — debug
**Тип:** BUG_UI_BEHAVIOR_MISMATCH
**Требование/TC:** F-JTPZ-40-FE-05/06/08 — placeholder'ы конкретно: Имя="Иван Иванов", Телефон="+7 900 123 45 67", Комментарий="Например: удобно звонить после обеда". TC-JTPZ-40-FE-003.
**Severity:** LOW

**Ожидаемое:**
- `<input id="name">` — `placeholder="Иван Иванов"`.
- `<input id="phone">` — `placeholder="+7 900 123 45 67"`.
- `<textarea id="comment">` — `placeholder="Например: удобно звонить после обеда"`.

**Факт (HTML лендинга):**
- `<input id="name">` — placeholder атрибут ОТСУТСТВУЕТ.
- `<input id="phone">` — `placeholder="+7XXXXXXXXXX"`.
- `<textarea id="comment">` — `placeholder="Опишите, что вас интересует"`.

**Влияние:** TC-JTPZ-40-FE-003 падает.

**Evidence:** `curl http://localhost:5000/` показывает фактические значения placeholder'ов в HTML.

**Рекомендация:** Привести placeholder'ы к контрактным значениям в шаблоне формы.

---

### DISC-UI-003: TEXT_MISMATCH — На /success используется "позваним" вместо "позвоним" (BUG_CREATED)

**Решение (2026-05-10):** БАГ — Опечатка подтверждена, создан [JTPZ-60](https://jira.xyzcorp.com/browse/JTPZ-60). Тест TC-JTPZ-40-FE-018 помечен `xfail` со ссылкой на Jira-задачу.


**Источник:** test-automation-ui, Phase 2 — debug
**Тип:** TEXT_MISMATCH
**Требование/TC:** F-JTPZ-40-FE-18 / AC-JTPZ-40-FE-12 — на странице /success виден текст "Спасибо, мы позвоним вам в выбранное время". TC-JTPZ-40-FE-018.
**Severity:** LOW

**Ожидаемое:** `<p class="success-text">Спасибо, мы позвоним вам в выбранное время</p>`.

**Факт:** `<p class="success-text">Спасибо, мы позваним вам в выбранное время</p>` — орфографическая опечатка "позваним".

**Влияние:**
- TC-JTPZ-40-FE-018 падает (точная проверка текста).
- Видимый дефект качества (низкая severity, но броский для пользователя).

**Evidence:** `curl http://localhost:5000/success` → буквально "позваним".

**Рекомендация:** Исправить опечатку в `templates/success.html`.

---

### DISC-UI-004: BUG_UI_BEHAVIOR_MISMATCH — Карточка формы на мобильном viewport не растягивается / padding ≠ 16px (BUG_CREATED)

**Решение (2026-05-10):** БАГ — Отсутствие media-query подтверждено, создан [JTPZ-61](https://jira.xyzcorp.com/browse/JTPZ-61). Тест TC-JTPZ-40-FE-019 помечен `xfail` со ссылкой на Jira-задачу.


**Источник:** test-automation-ui, Phase 2 — debug
**Тип:** BUG_UI_BEHAVIOR_MISMATCH
**Требование/TC:** NF-JTPZ-40-FE-09 / AC-JTPZ-40-FE-16 — на viewport <600px форма занимает всю ширину контейнера, padding=16px. TC-JTPZ-40-FE-019.
**Severity:** LOW

**Ожидаемое:** На `375x812` карточка `.form-card` имеет computed `padding=16px` и ширина приближена к viewport (не ограничена 480px).

**Факт:** CSS `.form-card { width: 480px; padding: 32px; }` — фиксированная ширина 480px, что больше viewport 375px, и фиксированный padding 32px. Media-query для <600px отсутствует в `styles.css`.

**Влияние:** TC-JTPZ-40-FE-019 падает. На мобильных устройствах форма выходит за рамки viewport либо требует horizontal scroll.

**Evidence:** `curl http://localhost:5000/static/css/styles.css` — отсутствие `@media (max-width: 600px)` правил.

**Рекомендация:** Добавить media query `@media (max-width: 600px) { .form-card { width: auto; max-width: 100%; padding: 16px; } }`.

---

### DISC-UI-005: BUG_UI_BEHAVIOR_MISMATCH — .form-card использует width:480px и padding:32px вместо max-width:480px / padding:24px (BUG_CREATED)

**Решение (2026-05-10):** БАГ — Несоответствие CSS контракту подтверждено, создан [JTPZ-62](https://jira.xyzcorp.com/browse/JTPZ-62). Тест TC-JTPZ-40-FE-020 помечен `xfail` со ссылкой на Jira-задачу.


**Источник:** test-automation-ui, Phase 2 — debug
**Тип:** BUG_UI_BEHAVIOR_MISMATCH
**Требование/TC:** NF-JTPZ-40-FE-01/04 / AC-JTPZ-40-FE-14 — карточка формы имеет `max-width: 480px` и `padding: 24px` на десктопе. TC-JTPZ-40-FE-020.
**Severity:** LOW

**Ожидаемое:** Computed `max-width=480px`, `padding=24px`.

**Факт:** `.form-card { width: 480px; padding: 32px; }`. Computed `max-width: none`, `padding: 32px`.

**Влияние:** TC-JTPZ-40-FE-020 падает. Поведение при изменении контента (большой контент) и адаптивная верстка не соответствуют макету.

**Evidence:** `curl http://localhost:5000/static/css/styles.css` → `.form-card { ... padding: 32px; width: 480px; }`.

**Рекомендация:** Заменить `width: 480px` → `max-width: 480px; width: 100%;`. Изменить `padding: 32px` → `padding: 24px`.

---

### DISC-UI-006: BUG_UI_BEHAVIOR_MISMATCH — Кнопка submit имеет высоту 41px и border-radius 6px (вместо 48px / 8px) (BUG_CREATED)

**Решение (2026-05-10):** БАГ — Несоответствие высоты/скругления контракту подтверждено, создан [JTPZ-63](https://jira.xyzcorp.com/browse/JTPZ-63). Тест TC-JTPZ-40-FE-021 помечен `xfail` со ссылкой на Jira-задачу.


**Источник:** test-automation-ui, Phase 2 — debug
**Тип:** BUG_UI_BEHAVIOR_MISMATCH
**Требование/TC:** NF-JTPZ-40-FE-06 / AC-JTPZ-40-FE-15 — кнопка submit: высота 48px, фон #2563eb, скругление 8px. TC-JTPZ-40-FE-021.
**Severity:** LOW

**Ожидаемое:** Computed `height=48px`, `border-radius=8px`, `background-color=rgb(37, 99, 235)`, `color=rgb(255, 255, 255)`.

**Факт:** `#submit-btn { padding: 12px 20px; border-radius: 6px; ... }` → computed `height=41px`, `border-radius=6px`. Фон/цвет — корректны.

**Влияние:** TC-JTPZ-40-FE-021 падает (height + border-radius).

**Evidence:** CSS `styles.css` строки `#submit-btn`.

**Рекомендация:** Изменить CSS: `padding` (или явная `height: 48px`) + `border-radius: 8px`.

---

### DISC-UI-007: BUG_UI_BEHAVIOR_MISMATCH — Disabled-кнопка submit не имеет opacity 0.5 (BUG_CREATED)

**Решение (2026-05-10):** БАГ — Отсутствие opacity 0.5 в disabled-состоянии подтверждено, создан [JTPZ-64](https://jira.xyzcorp.com/browse/JTPZ-64). Тест TC-JTPZ-40-FE-022 помечен `xfail` со ссылкой на Jira-задачу.


**Источник:** test-automation-ui, Phase 2 — debug
**Тип:** BUG_UI_BEHAVIOR_MISMATCH
**Требование/TC:** NF-JTPZ-40-FE-07 / AC-JTPZ-40-FE-15 — disabled-кнопка имеет opacity 50%, cursor not-allowed. TC-JTPZ-40-FE-022.
**Severity:** LOW

**Ожидаемое:** При `disabled` атрибуте: `opacity ≈ 0.5`, `cursor: not-allowed`.

**Факт:** `#submit-btn:disabled { background: #9db4e8; cursor: not-allowed; }` — `cursor` корректный, но `opacity` остаётся `1.0` (CSS меняет только цвет фона).

**Влияние:** TC-JTPZ-40-FE-022 падает (opacity).

**Evidence:** CSS `#submit-btn:disabled` правило.

**Рекомендация:** Добавить `opacity: 0.5;` в правило `#submit-btn:disabled`.

---

### DISC-UI-008: BUG_UI_BEHAVIOR_MISMATCH — Глобальное правило `*:focus { outline: none }` убирает focus-outline у всех интерактивных элементов (BUG_CREATED)

**Решение (2026-05-10):** БАГ — Нарушение a11y (WCAG 2.4.7) подтверждено, создан [JTPZ-65](https://jira.xyzcorp.com/browse/JTPZ-65). Тест TC-JTPZ-40-FE-023 помечен `xfail` со ссылкой на Jira-задачу.


**Источник:** test-automation-ui, Phase 2 — debug
**Тип:** BUG_UI_BEHAVIOR_MISMATCH
**Требование/TC:** NF-JTPZ-40-FE-10 / AC-JTPZ-40-FE-17 — все интерактивные элементы (input/select/textarea/button) имеют видимый focus-outline при фокусе с клавиатуры (a11y). TC-JTPZ-40-FE-023.
**Severity:** MEDIUM

**Ожидаемое:** При фокусе с клавиатуры (Tab) на каждом интерактивном элементе видна обводка: `outline-style != none`, `outline-width > 0`.

**Факт:** В `styles.css` первое правило — `*:focus { outline: none; }`. Глобально отключает focus-outline у всех элементов. Computed `outline-style: none` на всех интерактивных элементах.

**Влияние:**
- TC-JTPZ-40-FE-023 падает.
- Серьёзное нарушение a11y (WCAG 2.1 Success Criterion 2.4.7 Focus Visible): пользователи клавиатуры не видят, какой элемент в фокусе.

**Evidence:** CSS `styles.css` строка 1-3: `*:focus { outline: none; }`.

**Рекомендация:** Удалить глобальное правило `*:focus { outline: none }` или заменить на кастомную видимую обводку для каждого интерактивного элемента (`button:focus, input:focus, select:focus, textarea:focus { outline: 2px solid #2563eb; outline-offset: 2px; }`).
