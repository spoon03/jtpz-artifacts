# Test Run Report (UI): JTPZ-40

**Дата прогона:** 2026-05-10
**Стенд:** http://localhost:5000 (CallMeBack, локальный dev)
**Mode:** automator (test-automation-ui)
**Pipeline level:** ui

---

## UI Tests

### Сводка

| Metric | Value |
|--------|-------|
| Всего автоматизировано | 28 |
| PASSED | 18 |
| xfailed (известные баги) | 10 |
| FAILED | 0 |
| SKIPPED | 0 |

### Результаты по TC

| TC ID | Suite | Type | Result | DISC | Notes |
|-------|-------|------|--------|------|-------|
| TC-JTPZ-40-FE-001 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-002 | landing_ui | isolated | XFAILED | DISC-UI-001 | label[for=phone] отсутствует |
| TC-JTPZ-40-FE-003 | landing_ui | isolated | XFAILED | DISC-UI-002 | placeholder'ы не соответствуют контракту |
| TC-JTPZ-40-FE-004 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-005 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-006 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-007 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-008 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-009 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-010 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-011 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-012 | landing_ui | isolated (mock) | PASSED | — | route() мок 201 |
| TC-JTPZ-40-FE-013 | landing_ui | isolated (mock) | PASSED | — | route() мок + capture |
| TC-JTPZ-40-FE-014 | landing_ui | isolated (mock) | PASSED | — | route() мок 201 |
| TC-JTPZ-40-FE-015 | landing_ui | isolated (mock) | PASSED | — | route() мок 400 |
| TC-JTPZ-40-FE-016 | landing_ui | isolated (mock) | PASSED | — | route() мок 429 |
| TC-JTPZ-40-FE-017 | landing_ui | isolated (mock) | PASSED | — | route.abort() |
| TC-JTPZ-40-FE-018 | landing_ui | isolated | XFAILED | DISC-UI-003 | опечатка "позваним" |
| TC-JTPZ-40-FE-019 | landing_ui | isolated | XFAILED | DISC-UI-004 | mobile viewport: padding/width |
| TC-JTPZ-40-FE-020 | landing_ui | isolated | XFAILED | DISC-UI-005 | max-width:none, padding:32px |
| TC-JTPZ-40-FE-021 | landing_ui | isolated | XFAILED | DISC-UI-006 | height=41px, border-radius=6px |
| TC-JTPZ-40-FE-022 | landing_ui | isolated | XFAILED | DISC-UI-007 | opacity=1.0 (не 0.5) |
| TC-JTPZ-40-FE-023 | landing_ui | isolated | XFAILED | DISC-UI-008 | глобальный `*:focus { outline: none }` |
| TC-JTPZ-40-FE-024 | landing_ui | isolated (mock) | PASSED | — | XSS защита подтверждена |
| TC-JTPZ-40-FE-025 | landing_ui | isolated | PASSED | — | — |
| TC-JTPZ-40-FE-026 | landing_ui | manualOnly | EXCLUDED | — | VISUAL_SUBJECTIVE — manual only |
| TC-US-E2E-001 | e2e | e2e | PASSED | — | happy-path full cycle |
| TC-US-E2E-002 | e2e | e2e | XFAILED | DISC-API-011 | backend не валидирует name на спецсимволы |
| TC-US-E2E-003 | e2e | e2e | XFAILED | DISC-API-014 | rate-limit не реализован в backend |

### Финальная команда

```bash
cd testing/auto/JTPZ-40/_repo_ui/
pytest tests/JTPZ-40/ -v --tb=line
# ======================= 18 passed, 10 xfailed in 48.11s =======================
```

### Артефакты

- Тесты: `testing/auto/JTPZ-40/_repo_ui/tests/JTPZ-40/test_suite_landing_ui.py`,
  `testing/auto/JTPZ-40/_repo_ui/tests/JTPZ-40/test_suite_e2e.py`
- Отчёты: `testing/auto/JTPZ-40/ui/AUTOMATION_REPORT.md`,
  `testing/auto/JTPZ-40/ui/DEBUG_REPORT.md`
- Расхождения UI: `testing/scenarios/JTPZ-40/ERRORS_DISCREPANCIES_UI.md`
- Расхождения тест-данных UI: `testing/scenarios/JTPZ-40/ERRORS_TEST-DATA_UI.md`
- Прогресс: `testing/auto/JTPZ-40/_repo_ui/_automation_progress.json`
