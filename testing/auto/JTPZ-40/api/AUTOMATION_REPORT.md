# AUTOMATION_REPORT: JTPZ-40 (API)

**Дата:** 2026-05-10
**Режим:** automator
**Источник сценариев:** `testing/scenarios/JTPZ-40/TASK-JTPZ-40-02-SC-API.json`
**Целевой репозиторий:** `testing/auto/JTPZ-40/_repo_api/`

## Покрытие

- В сценарии: 30 TC + 1 sub-case (018b) = **31 TC**
- Автоматизировано: **31 (100%)**
- Manual-only исключено: 0
- Blocked в сценарии: 0
- Skipped в коде: 0
- Xfailed (открытые баги): 27
- Passed: 6 (из 33 фактически выполненных; TC-022 deselected для скорости)

## Automated Tests

| TC ID | Test function | File | Markers |
|-------|---------------|------|---------|
| TC-JTPZ-40-BE-001 | test_tc_jtpz_40_be_001_create_minimal_body | tests/JTPZ-40/test_suite_post_requests.py | JTPZ_40, api, positive, smoke, xfail |
| TC-JTPZ-40-BE-002 | test_tc_jtpz_40_be_002_create_full_body | … | api, positive, xfail |
| TC-JTPZ-40-BE-003 | test_tc_jtpz_40_be_003_all_preferred_time_values (×4) | … | api, positive, boundary, xfail |
| TC-JTPZ-40-BE-004 | test_tc_jtpz_40_be_004_name_min_boundary | … | api, positive, boundary, xfail |
| TC-JTPZ-40-BE-005 | test_tc_jtpz_40_be_005_name_max_boundary | … | api, positive, boundary, xfail |
| TC-JTPZ-40-BE-006 | test_tc_jtpz_40_be_006_name_trimmed | … | api, positive, xfail |
| TC-JTPZ-40-BE-007 | test_tc_jtpz_40_be_007_missing_name | … | api, negative |
| TC-JTPZ-40-BE-008 | test_tc_jtpz_40_be_008_name_too_short | … | api, negative, boundary |
| TC-JTPZ-40-BE-009 | test_tc_jtpz_40_be_009_name_too_long | … | api, negative, boundary |
| TC-JTPZ-40-BE-010 | test_tc_jtpz_40_be_010_name_spaces_only | … | api, negative, boundary, xfail |
| TC-JTPZ-40-BE-011 | test_tc_jtpz_40_be_011_missing_phone | … | api, negative |
| TC-JTPZ-40-BE-012 | test_tc_jtpz_40_be_012_phone_too_short | … | api, negative, boundary, xfail |
| TC-JTPZ-40-BE-013 | test_tc_jtpz_40_be_013_phone_with_spaces | … | api, negative, xfail |
| TC-JTPZ-40-BE-014 | test_tc_jtpz_40_be_014_phone_too_long | … | api, negative, boundary, xfail |
| TC-JTPZ-40-BE-015 | test_tc_jtpz_40_be_015_phone_normalized_in_db | … | api, positive, xfail |
| TC-JTPZ-40-BE-016 | test_tc_jtpz_40_be_016_missing_preferred_time | … | api, negative |
| TC-JTPZ-40-BE-017 | test_tc_jtpz_40_be_017_preferred_time_out_of_enum | … | api, negative |
| TC-JTPZ-40-BE-018 | test_tc_jtpz_40_be_018_comment_missing_saved_as_empty | … | api, positive, xfail |
| TC-JTPZ-40-BE-018b | test_tc_jtpz_40_be_018b_comment_null_saved_as_empty | … | api, positive, boundary, xfail |
| TC-JTPZ-40-BE-019 | test_tc_jtpz_40_be_019_comment_500_chars_ok | … | api, positive, boundary, xfail |
| TC-JTPZ-40-BE-020 | test_tc_jtpz_40_be_020_comment_501_chars_400 | … | api, negative, boundary, xfail |
| TC-JTPZ-40-BE-021 | test_tc_jtpz_40_be_021_rate_limit_immediate_duplicate | … | api, negative, smoke, serial, xfail |
| TC-JTPZ-40-BE-022 | test_tc_jtpz_40_be_022_rate_limit_after_window_succeeds | … | api, positive, serial, xfail |
| TC-JTPZ-40-BE-023 | test_tc_jtpz_40_be_023_rate_limit_different_comment_not_blocked | … | api, positive, serial, xfail |
| TC-JTPZ-40-BE-024 | test_tc_jtpz_40_be_024_content_type_on_success | … | api, positive, xfail |
| TC-JTPZ-40-BE-025 | test_tc_jtpz_40_be_025_content_type_on_validation_error | … | api, negative, xfail |
| TC-JTPZ-40-BE-026 | test_tc_jtpz_40_be_026_created_at_iso_format | … | api, positive, xfail |
| TC-JTPZ-40-BE-027 | test_tc_jtpz_40_be_027_public_endpoint_no_auth | … | api, positive, security, xfail |
| TC-JTPZ-40-BE-028 | test_tc_jtpz_40_be_028_sql_injection_safe | … | api, positive, security, xfail |
| TC-JTPZ-40-BE-029 | test_tc_jtpz_40_be_029_response_time_under_500ms | … | api, positive, xfail |
| TC-JTPZ-40-BE-030 | test_tc_jtpz_40_be_030_db_status_new | … | api, positive, xfail |

## Skipped Tests

_Не применяется._ Skip-маркеров (pytest.mark.skip / pytest.mark.skipif) в коде нет —
ни один TC не помечен как `blocked` в сценарии, и нет недостающих тестовых данных.

| TC ID | Reason |
|-------|--------|
| _(нет)_ | _(нет)_ |

## xfail Tests

| TC ID | DISC | Jira | Reason |
|-------|------|------|--------|
| TC-JTPZ-40-BE-001 | DISC-API-008, DISC-API-009 | JTPZ-40 | SUT 200 vs 201; created_at absent |
| TC-JTPZ-40-BE-002 | DISC-API-008, DISC-API-009 | JTPZ-40 | SUT 200 vs 201; created_at absent |
| TC-JTPZ-40-BE-003 (×4) | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-004 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-005 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-006 | DISC-API-008, DISC-API-011 | JTPZ-40 | name not trimmed |
| TC-JTPZ-40-BE-010 | DISC-API-011 | JTPZ-40 | name not trimmed (spaces accepted) |
| TC-JTPZ-40-BE-012 | DISC-API-012 | JTPZ-40 | phone format not validated (short) |
| TC-JTPZ-40-BE-013 | DISC-API-012 | JTPZ-40 | phone format not validated (with spaces) |
| TC-JTPZ-40-BE-014 | DISC-API-012 | JTPZ-40 | phone format not validated (long) |
| TC-JTPZ-40-BE-015 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-018 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-018b | DISC-API-016 | JTPZ-40 | comment=null rejected (must be string) |
| TC-JTPZ-40-BE-019 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-020 | DISC-API-013 | JTPZ-40 | comment maxLength not enforced |
| TC-JTPZ-40-BE-021 | DISC-API-014, DISC-API-008 | JTPZ-40 | rate-limit not implemented |
| TC-JTPZ-40-BE-022 | DISC-API-008, DISC-API-014 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-023 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-024 | DISC-API-008, DISC-API-010 | JTPZ-40 | SUT 200; CT lacks charset |
| TC-JTPZ-40-BE-025 | DISC-API-010 | JTPZ-40 | CT lacks charset |
| TC-JTPZ-40-BE-026 | DISC-API-008, DISC-API-009 | JTPZ-40 | created_at absent |
| TC-JTPZ-40-BE-027 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-028 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |
| TC-JTPZ-40-BE-029 | DISC-API-008, DISC-API-015 | JTPZ-40 | response time > 500 ms (sleep 1.5) |
| TC-JTPZ-40-BE-030 | DISC-API-008 | JTPZ-40 | SUT 200 vs 201 |

## Discrepancies

Все 9 DISC задокументированы в `testing/scenarios/JTPZ-40/ERRORS_DISCREPANCIES_API.md`:
- DISC-API-008 — BUG_BACKEND — POST возвращает 200 вместо 201 (HIGH)
- DISC-API-009 — RESPONSE_FIELD_MISSING — нет `created_at` в ответе (HIGH)
- DISC-API-010 — TEXT_MISMATCH — Content-Type без `charset=utf-8` (MEDIUM)
- DISC-API-011 — BUG_MISSING_VALIDATION — `name` не trim'ится (HIGH)
- DISC-API-012 — BUG_MISSING_VALIDATION — `phone` без regex `^\+7\d{10}$` (HIGH)
- DISC-API-013 — BUG_MISSING_VALIDATION — `comment` не ограничен 500 chars (HIGH)
- DISC-API-014 — BUG_BACKEND — rate-limit не реализован (HIGH)
- DISC-API-015 — BUG_BACKEND — `time.sleep(1.5)` в handler (HIGH, perf)
- DISC-API-016 — BUG_BACKEND — `comment: null` → 400 вместо 201 (MEDIUM)

## Артефакты

- `testing/auto/JTPZ-40/_repo_api/` — клон с bootstrap-инфраструктурой + тесты
- `testing/auto/JTPZ-40/_repo_api/_automation_progress.json` — прогресс для mutator
- `testing/auto/JTPZ-40/api/DEBUG_REPORT.md`
- `testing/auto/JTPZ-40/api/AUTOMATION_REPORT.md` (этот файл)
- `testing/scenarios/JTPZ-40/ERRORS_DISCREPANCIES_API.md`
- `testing/scenarios/JTPZ-40/ERRORS_TEST-DATA_API.md`
- `testing/scenarios/JTPZ-40/TEST_RUN_REPORT_API.md`
- `testing/scenarios/JTPZ-40/NOTES_API.md`

## Следующий шаг

Запустить `test-automation-api --mode mutator` для валидации 6 PASSED тестов
(или test-mr-creator для отправки изменений в репо).
