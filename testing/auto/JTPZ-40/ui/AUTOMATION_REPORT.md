# Automation Report: JTPZ-40 (UI)

**Дата:** 2026-05-10
**Mode:** automator
**Источник сценариев:** testing/scenarios/JTPZ-40/TASK-JTPZ-40-01-SC-UI.json, US-JTPZ-40-SC-E2E.json

## Summary

| Metric | Value |
|--------|-------|
| Total Test Cases (в сценариях) | 29 (26 isolated + 3 E2E) |
| Manual-only исключено | 1 (TC-JTPZ-40-FE-026 — VISUAL_SUBJECTIVE) |
| Automatable | 28 |
| Сгенерировано тестов | 28 |
| Прошло (passed) | 18 |
| xfail (известные баги) | 10 |
| Skipped (blocked) | 0 |
| Failed | 0 |
| Mutation Validated | пропущено (mode: automator) |
| Coverage (auto-генерация / automatable) | 28/28 (100%) |

## Files

| Артефакт | Путь |
|----------|------|
| Suite (isolated UI) | testing/auto/JTPZ-40/_repo_ui/tests/JTPZ-40/test_suite_landing_ui.py |
| Suite (E2E) | testing/auto/JTPZ-40/_repo_ui/tests/JTPZ-40/test_suite_e2e.py |
| Conftest | testing/auto/JTPZ-40/_repo_ui/conftest.py |
| Pytest config | testing/auto/JTPZ-40/_repo_ui/pytest.ini |
| Test data | testing/auto/JTPZ-40/_repo_ui/test_data.yaml |
| Config | testing/auto/JTPZ-40/_repo_ui/config.yaml |
| .env | testing/auto/JTPZ-40/_repo_ui/.env (FOLDER_NAME=AutomationExercise-ui) |
| Selectors | testing/auto/JTPZ-40/_repo_ui/SELECTORS.json (15 элементов, 2 страницы) |

## Automated Tests

| TC ID | Name | Type | File | Marker |
|-------|------|------|------|--------|
| TC-JTPZ-40-FE-001 | Рендер лендинга | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-002 | Связанный label для каждого поля (a11y) | isolated | test_suite_landing_ui.py | xfail (DISC-UI-001) |
| TC-JTPZ-40-FE-003 | Placeholder'ы полей | isolated | test_suite_landing_ui.py | xfail (DISC-UI-002) |
| TC-JTPZ-40-FE-004 | Select содержит 4 опции + placeholder | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-005 | Submit disabled по умолчанию | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-006 | Submit активируется при валидном заполнении | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-007 | Boundary: имя 1 символ — disabled | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-008 | Boundary: имя 2 символа — enabled | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-009 | Boundary: имя 50 символов | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-010 | Boundary: невалидный телефон | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-011 | preferred_time placeholder — disabled | isolated | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-012 | Submit по Enter | isolated (mock) | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-013 | POST body + Content-Type | isolated (mock) | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-014 | 201 → /success | isolated (mock) | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-015 | 400 → inline errors | isolated (mock) | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-016 | 429 → общее сообщение | isolated (mock) | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-017 | Network error → inline | isolated (mock route.abort) | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-018 | /success содержимое + кнопка | isolated | test_suite_landing_ui.py | xfail (DISC-UI-003) |
| TC-JTPZ-40-FE-019 | Mobile viewport | isolated | test_suite_landing_ui.py | xfail (DISC-UI-004) |
| TC-JTPZ-40-FE-020 | Desktop max-width 480, padding 24 | isolated | test_suite_landing_ui.py | xfail (DISC-UI-005) |
| TC-JTPZ-40-FE-021 | Submit стили: 48px, #2563eb, 8px | isolated | test_suite_landing_ui.py | xfail (DISC-UI-006) |
| TC-JTPZ-40-FE-022 | Disabled submit: opacity 0.5 | isolated | test_suite_landing_ui.py | xfail (DISC-UI-007) |
| TC-JTPZ-40-FE-023 | Focus-outline на всех элементах | isolated | test_suite_landing_ui.py | xfail (DISC-UI-008) |
| TC-JTPZ-40-FE-024 | XSS защита | isolated (mock) | test_suite_landing_ui.py | passed |
| TC-JTPZ-40-FE-025 | Boundary: комментарий 500 | isolated | test_suite_landing_ui.py | passed |
| TC-US-E2E-001 | Happy-path | e2e | test_suite_e2e.py | passed |
| TC-US-E2E-002 | Server validation → inline | e2e | test_suite_e2e.py | xfail (DISC-API-011) |
| TC-US-E2E-003 | Rate-limit при дублировании | e2e | test_suite_e2e.py | xfail (DISC-API-014) |

## Skipped Tests

| TC ID | Reason |
|-------|--------|
| — | Skipped тестов в финальном прогоне нет. Manual-only TC (TC-JTPZ-40-FE-026) исключён на этапе чтения сценариев, не попал в генерацию. |

## xfail Tests (Known Bugs)

| TC ID | DISC | Jira | Reason |
|-------|------|------|--------|
| TC-JTPZ-40-FE-002 | DISC-UI-001 | — | Поле "Телефон" использует `<div class="field-title">` вместо `<label for="phone">`. Нарушение a11y. |
| TC-JTPZ-40-FE-003 | DISC-UI-002 | — | Placeholder'ы полей name (отсутствует), phone и comment отличаются от контракта. |
| TC-JTPZ-40-FE-018 | DISC-UI-003 | — | Опечатка на /success: "позваним" вместо "позвоним". |
| TC-JTPZ-40-FE-019 | DISC-UI-004 | — | Карточка формы на mobile viewport не растягивается (фиксированный width:480px, padding:32px). |
| TC-JTPZ-40-FE-020 | DISC-UI-005 | — | .form-card имеет width:480px (вместо max-width) и padding:32px (вместо 24px). |
| TC-JTPZ-40-FE-021 | DISC-UI-006 | — | Submit-кнопка: height=41px (вместо 48px), border-radius=6px (вместо 8px). |
| TC-JTPZ-40-FE-022 | DISC-UI-007 | — | Disabled submit имеет opacity=1.0 (вместо 0.5). |
| TC-JTPZ-40-FE-023 | DISC-UI-008 | — | Глобальный `*:focus { outline: none }` убирает focus-outline. Нарушение a11y. |
| TC-US-E2E-002 | DISC-API-011 | — | Backend не валидирует name на спецсимволы / не делает trim. Возвращает 200 вместо 400. |
| TC-US-E2E-003 | DISC-API-014 | — | Rate-limit не реализован в backend. Возвращает 200 вместо 429. |

## Manual-Only (excluded)

| TC ID | Reason |
|-------|--------|
| TC-JTPZ-40-FE-026 | VISUAL_SUBJECTIVE — субъективная визуальная сверка макета. Численные параметры покрыты TC-019/020/021. |

## Build Verification

- `pytest --collect-only --strict-markers` → exit 0, 28 tests collected.
- Все маркеры (`TC_*`, `DISC_UI_*`, custom) зарегистрированы в `pytest.ini`.

## Final Run

```
pytest tests/JTPZ-40/ -v --tb=line
======================= 18 passed, 10 xfailed in 48.11s =======================
```

## Mode-Specific Notes

- Режим: `automator`. Mutation testing пропущен — будет выполнен паред-агентом `mutator`
  через polling `_automation_progress.json`.
- Файл прогресса: `testing/auto/JTPZ-40/_repo_ui/_automation_progress.json` со статусом
  `automator_status=done`, `tests` для каждого TC, `mutation_status=pending` для PASSED.
- Селекторы пересобирались (recovery) в процессе генерации? — НЕТ. Master SELECTORS.json
  валиден (15 элементов validated), recovery не потребовался.
