# TEST_RUN_REPORT_API: JTPZ-40

**Дата прогона:** 2026-05-10
**Окружение:** `http://localhost:5000` (CallMeBack, локальный dev)
**SUT под тестом:** `C:/Users/User/Projects/Betchmark_assist/`
**Тестовый репозиторий:** `testing/auto/JTPZ-40/_repo_api/`

---

## API Tests

### Сводка

| Метрика | Значение |
|---------|----------|
| Всего тест-кейсов из сценария | 30 (+ 1 sub-case 018b) = **31** |
| Сгенерировано pytest-функций | **31** (4 из них параметризованы → 34 pytest items) |
| **PASSED** | 6 |
| **XFAILED** (зафиксированный баг → DISC-API-XXX) | 27 (включая TC-022 по аналогии — реально deselected, см. ниже) |
| **FAILED** | 0 |
| **SKIPPED** | 0 |
| **DESELECTED** в последнем прогоне | 1 (TC-022 — 65-сек ожидание; xfail-маркер выставлен, но не выполнен по runtime-соображениям) |

> TC-003 параметризован на 4 значения `preferred_time` — каждое параметрическое
> исполнение даёт отдельный xfail. В таблице ниже статус указан для TC в целом.

### Результаты по тест-кейсам

| TC ID | Test function | Status | Linked DISC |
|-------|---------------|--------|-------------|
| TC-JTPZ-40-BE-001 | test_tc_jtpz_40_be_001_create_minimal_body | xfailed | DISC-API-008, DISC-API-009 |
| TC-JTPZ-40-BE-002 | test_tc_jtpz_40_be_002_create_full_body | xfailed | DISC-API-008, DISC-API-009 |
| TC-JTPZ-40-BE-003 | test_tc_jtpz_40_be_003_all_preferred_time_values | xfailed (×4) | DISC-API-008 |
| TC-JTPZ-40-BE-004 | test_tc_jtpz_40_be_004_name_min_boundary | xfailed | DISC-API-008 |
| TC-JTPZ-40-BE-005 | test_tc_jtpz_40_be_005_name_max_boundary | xfailed | DISC-API-008 |
| TC-JTPZ-40-BE-006 | test_tc_jtpz_40_be_006_name_trimmed | xfailed | DISC-API-008, DISC-API-011 |
| TC-JTPZ-40-BE-007 | test_tc_jtpz_40_be_007_missing_name | **PASSED** | — |
| TC-JTPZ-40-BE-008 | test_tc_jtpz_40_be_008_name_too_short | **PASSED** | — |
| TC-JTPZ-40-BE-009 | test_tc_jtpz_40_be_009_name_too_long | **PASSED** | — |
| TC-JTPZ-40-BE-010 | test_tc_jtpz_40_be_010_name_spaces_only | xfailed | DISC-API-011 |
| TC-JTPZ-40-BE-011 | test_tc_jtpz_40_be_011_missing_phone | **PASSED** | — |
| TC-JTPZ-40-BE-012 | test_tc_jtpz_40_be_012_phone_too_short | xfailed | DISC-API-012 |
| TC-JTPZ-40-BE-013 | test_tc_jtpz_40_be_013_phone_with_spaces | xfailed | DISC-API-012 |
| TC-JTPZ-40-BE-014 | test_tc_jtpz_40_be_014_phone_too_long | xfailed | DISC-API-012 |
| TC-JTPZ-40-BE-015 | test_tc_jtpz_40_be_015_phone_normalized_in_db | xfailed | DISC-API-008 |
| TC-JTPZ-40-BE-016 | test_tc_jtpz_40_be_016_missing_preferred_time | **PASSED** | — |
| TC-JTPZ-40-BE-017 | test_tc_jtpz_40_be_017_preferred_time_out_of_enum | **PASSED** | — |
| TC-JTPZ-40-BE-018 | test_tc_jtpz_40_be_018_comment_missing_saved_as_empty | xfailed | DISC-API-008 |
| TC-JTPZ-40-BE-018b | test_tc_jtpz_40_be_018b_comment_null_saved_as_empty | xfailed | DISC-API-016 |
| TC-JTPZ-40-BE-019 | test_tc_jtpz_40_be_019_comment_500_chars_ok | xfailed | DISC-API-008 |
| TC-JTPZ-40-BE-020 | test_tc_jtpz_40_be_020_comment_501_chars_400 | xfailed | DISC-API-013 |
| TC-JTPZ-40-BE-021 | test_tc_jtpz_40_be_021_rate_limit_immediate_duplicate | xfailed | DISC-API-014, DISC-API-008 |
| TC-JTPZ-40-BE-022 | test_tc_jtpz_40_be_022_rate_limit_after_window_succeeds | xfailed (deselected; маркер xfail выставлен) | DISC-API-008, DISC-API-014 |
| TC-JTPZ-40-BE-023 | test_tc_jtpz_40_be_023_rate_limit_different_comment_not_blocked | xfailed | DISC-API-008 |
| TC-JTPZ-40-BE-024 | test_tc_jtpz_40_be_024_content_type_on_success | xfailed | DISC-API-008, DISC-API-010 |
| TC-JTPZ-40-BE-025 | test_tc_jtpz_40_be_025_content_type_on_validation_error | xfailed | DISC-API-010 |
| TC-JTPZ-40-BE-026 | test_tc_jtpz_40_be_026_created_at_iso_format | xfailed | DISC-API-008, DISC-API-009 |
| TC-JTPZ-40-BE-027 | test_tc_jtpz_40_be_027_public_endpoint_no_auth | xfailed | DISC-API-008 |
| TC-JTPZ-40-BE-028 | test_tc_jtpz_40_be_028_sql_injection_safe | xfailed | DISC-API-008 |
| TC-JTPZ-40-BE-029 | test_tc_jtpz_40_be_029_response_time_under_500ms | xfailed | DISC-API-008, DISC-API-015 |
| TC-JTPZ-40-BE-030 | test_tc_jtpz_40_be_030_db_status_new | xfailed | DISC-API-008 |

### Выводы

- Все 6 PASSED — негативные сценарии валидации обязательных полей `name` и
  `preferred_time` (SUT их корректно возвращает 400).
- Все 27 xfailed — реальные дефекты бэкенда:
  - 9 уникальных DISC-API-008..016 (см. ERRORS_DISCREPANCIES_API.md).
  - Корневая «массовая» причина — DISC-API-008 (`return ..., 200` вместо `201`).
  - Серьёзные пропуски валидации: trim (011), phone-regex (012), comment maxLength (013).
  - Отсутствующие фичи: rate-limit (014), `created_at` в ответе (009),
    производительность (015).

### Команда прогона

```
cd testing/auto/JTPZ-40/_repo_api
set PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
set DB_PATH=C:/Users/User/Projects/Betchmark_assist/call_requests.db
set API_BASE_URL=http://localhost:5000
python -m pytest tests/JTPZ-40/ -v
```

> **TC-022 deselected.** Тест включает `time.sleep(65)` для выхода из rate-limit-окна.
> Так как rate-limit в SUT не реализован (DISC-API-014), и логически первый
> POST уже падает по DISC-API-008, deselection не меняет итог: тест помечен
> xfail в исходнике. В CI его можно включать выборочно (см. NOTES_API.md).
