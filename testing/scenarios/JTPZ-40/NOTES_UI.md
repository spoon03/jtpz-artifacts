# Notes (UI): JTPZ-40

---
## Test Run: 2026-05-10 (UI, automator mode)

- Environment: http://localhost:5000 (CallMeBack локальный dev)
- Executed: 28 тестов (26 isolated UI + 3 E2E, 1 manualOnly исключён)
- Results: 18 PASSED / 0 FAILED / 0 BLOCKED / 10 XFAILED
- Postconditions: для e2e — уникальный phone генерируется на лету (не cleanup, а unique-key suffix)
- Selector recovery: не потребовался; master SELECTORS.json (15 элементов) валиден

## Findings

### Новые UI-расхождения (DISC-UI-001..008)
1. **DISC-UI-001 (MEDIUM)** — поле "Телефон" без `<label for=phone>` (a11y).
2. **DISC-UI-002 (LOW)** — placeholder'ы name/phone/comment не соответствуют контракту.
3. **DISC-UI-003 (LOW)** — опечатка "позваним" на /success.
4. **DISC-UI-004 (LOW)** — карточка формы на mobile viewport: фиксированный width/padding, без media query.
5. **DISC-UI-005 (LOW)** — `.form-card`: `width:480px` + `padding:32px` (контракт: max-width:480px + padding:24px).
6. **DISC-UI-006 (LOW)** — submit-кнопка: height=41px, border-radius=6px (контракт: 48px, 8px).
7. **DISC-UI-007 (LOW)** — disabled submit: opacity=1.0 (контракт: 0.5).
8. **DISC-UI-008 (MEDIUM)** — глобальный `*:focus { outline: none }` нарушает a11y.

### Известные дефекты (Jira, заведены 2026-05-10)

| DISC | Jira | Severity | TC |
|------|------|----------|----|
| DISC-UI-001 | [JTPZ-58](https://jira.xyzcorp.com/browse/JTPZ-58) | Medium (a11y) | TC-JTPZ-40-FE-002 (xfail) |
| DISC-UI-002 | [JTPZ-59](https://jira.xyzcorp.com/browse/JTPZ-59) | Low (visual) | TC-JTPZ-40-FE-003 (xfail) |
| DISC-UI-003 | [JTPZ-60](https://jira.xyzcorp.com/browse/JTPZ-60) | Low (visual) | TC-JTPZ-40-FE-018 (xfail) |
| DISC-UI-004 | [JTPZ-61](https://jira.xyzcorp.com/browse/JTPZ-61) | Low (visual) | TC-JTPZ-40-FE-019 (xfail) |
| DISC-UI-005 | [JTPZ-62](https://jira.xyzcorp.com/browse/JTPZ-62) | Low (visual) | TC-JTPZ-40-FE-020 (xfail) |
| DISC-UI-006 | [JTPZ-63](https://jira.xyzcorp.com/browse/JTPZ-63) | Low (visual) | TC-JTPZ-40-FE-021 (xfail) |
| DISC-UI-007 | [JTPZ-64](https://jira.xyzcorp.com/browse/JTPZ-64) | Low (visual) | TC-JTPZ-40-FE-022 (xfail) |
| DISC-UI-008 | [JTPZ-65](https://jira.xyzcorp.com/browse/JTPZ-65) | Medium (a11y, WCAG 2.4.7) | TC-JTPZ-40-FE-023 (xfail) |

### Backend-баги, отражённые в e2e (уже известны)
- DISC-API-011 — backend не валидирует name на спецсимволы / не делает trim. Виден через TC-US-E2E-002.
- DISC-API-014 — rate-limit не реализован. Виден через TC-US-E2E-003.

## Warnings

- Финальный прогон без WARN/ERR в логах. Pyytest предупреждений нет.
- `pytest --collect-only --strict-markers` exit 0 — все маркеры зарегистрированы.

## Mutation Validation

Пропущено в режиме `automator`. Будет выполнено паред-агентом `mutator` через polling
`_automation_progress.json`. `mutation_status=pending` проставлен для 18 PASSED тестов.
