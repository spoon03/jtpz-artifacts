# Debug Report: JTPZ-40 (UI, automator mode)

**Дата:** 2026-05-10
**Стенд:** http://localhost:5000

## Summary

| Metric | Value |
|--------|-------|
| Total Tests | 28 |
| Passed on First Run (после применения известных xfail) | 18 |
| Required Fixes (исправления в коде тестов) | 1 (e2e: безопасный захват response.text() ДО assertion) |
| Real Discrepancies (UI) | 8 (DISC-UI-001..008) |
| Real Discrepancies (Backend, отражены при e2e) | 2 (DISC-API-011, DISC-API-014) — уже известны |
| Mutation Validation | пропущено (mode: automator) — выполнит mutator-агент |

## Discovery Process

1. SUT-проверка: `GET /` → 200, форма рендерится. Реальная разметка прочитана через `curl`, JS — через `static/js/form.js`. CSS — через `static/css/styles.css`. Все 8 UI-расхождений выявлены сравнением фактической разметки/стилей с контрактом сценариев.
2. После прогона 4 теста стилей упали "по-настоящему" (TC-020, 021, 022, 023). Все 4 переведены в `xfail` со ссылкой на новые DISC-UI-005..008.
3. E2E TC-002 и TC-003 упали из-за backend-багов (200 вместо 400/429). Помечены `xfail` со ссылкой на существующие DISC-API-011/014 (см. ERRORS_DISCREPANCIES_API.md).

## Debug Log

### TC-JTPZ-40-FE-020: Desktop form card
| Run | Status | Error | Fix Applied |
|-----|--------|-------|-------------|
| 1 | FAIL | `max-width: 'none'`; ожидалось `'480px'` | Подтверждено фактом в CSS (`.form-card { width: 480px }`). Заведена DISC-UI-005, тест переведён в xfail. |

### TC-JTPZ-40-FE-021: Submit button style
| Run | Status | Error | Fix Applied |
|-----|--------|-------|-------------|
| 1 | FAIL | height=41px (ожидалось 48px), border-radius=6px (ожидалось 8px) | Подтверждено фактом в CSS. Заведена DISC-UI-006, тест переведён в xfail. |

### TC-JTPZ-40-FE-022: Disabled button style
| Run | Status | Error | Fix Applied |
|-----|--------|-------|-------------|
| 1 | FAIL | opacity=1.0 (ожидалось 0.5) | Подтверждено в CSS (`#submit-btn:disabled` меняет только background/cursor). Заведена DISC-UI-007, xfail. |

### TC-JTPZ-40-FE-023: Focus-outline
| Run | Status | Error | Fix Applied |
|-----|--------|-------|-------------|
| 1 | FAIL | outline-style='none' на `#name` (и далее) | Подтверждено: глобальное правило `*:focus { outline: none }` в `styles.css:1`. DISC-UI-008, xfail. |

### TC-US-E2E-002: Server validation
| Run | Status | Error | Fix Applied |
|-----|--------|-------|-------------|
| 1 | FAIL | Playwright Error в формировании сообщения: `Response.text: Protocol error (No resource with given identifier found)` | Исправлен код теста — текст ответа теперь захватывается ДО assertion в try/except. |
| 2 | FAIL | status=200 (ожидалось 400) — backend не валидирует name="<>" | Согласуется с DISC-API-011 (отсутствие trim/spec-char validation). xfail со ссылкой. |

### TC-US-E2E-003: Rate-limit
| Run | Status | Error | Fix Applied |
|-----|--------|-------|-------------|
| 1 | FAIL | Playwright Error при формировании сообщения | Исправлен код теста (try/except для response.text()). |
| 2 | FAIL | second_response.status=200 (ожидалось 429) — rate-limit не реализован | Согласуется с DISC-API-014. xfail со ссылкой. |

## Selector Recovery

Не потребовалось. Master `SELECTORS.json` валиден (15 элементов на 2 страницах,
все `validated=true`). Все `sel("landing.<key>")` / `sel("success.<key>")` корректно
разрешаются конфтест-фикстурой `sel`.

## Mutation Validation

**Дата запуска:** 2026-05-11 15:48 UTC  
**Режим:** mutator (паралельно с automator)  
**Источник прогресса:** `_repo_ui/_automation_progress.json`

### Сводка

| Метрика | Значение |
|---------|----------|
| Всего PASSED тестов на момент мутации | 18 |
| Мутации применены и проверены | 18 |
| Мутации пойманы (тест упал — assertion работает) | 18 (100%) |
| Мутации пропущены (слабый ассерт) | 0 |
| XFAILED тестов (не подлежат мутации, помечены not_applicable) | 10 |

### Детали по тестам (PASSED)

| TC ID | Test Function | Original Assertion | Mutated To | Mutated Run | Post-Revert | Caught |
|-------|---------------|--------------------|-----------|--------------|--------------|--------|
| TC-JTPZ-40-FE-001 | `test_tc_jtpz_40_fe_001_render_landing` | `expect(page.locator("textarea[name=comment]")).to_be_visible()` | `expect(page.locator("textarea[name=comment]")).not_to_be_visible()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-004 | `test_tc_jtpz_40_fe_004_select_options` | `expect(options).to_have_count(5)` | `expect(options).to_have_count(782)` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-005 | `test_tc_jtpz_40_fe_005_submit_disabled_by_default` | `expect(submit).to_be_disabled()` | `expect(submit).to_be_enabled()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-006 | `test_tc_jtpz_40_fe_006_submit_enables_when_valid` | `expect(submit).to_be_enabled()` | `expect(submit).to_be_disabled()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-007 | `test_tc_jtpz_40_fe_007_name_1_char_disabled` | `expect(page.locator(sel("landing.submit_button"))).to_be_disabled()` | `expect(page.locator(sel("landing.submit_button"))).to_be_enabled()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-008 | `test_tc_jtpz_40_fe_008_name_2_chars_enabled` | `expect(page.locator(sel("landing.submit_button"))).to_be_enabled()` | `expect(page.locator(sel("landing.submit_button"))).to_be_disabled()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-009 | `test_tc_jtpz_40_fe_009_name_50_chars_enabled` | `expect(page.locator(sel("landing.submit_button"))).to_be_enabled()` | `expect(page.locator(sel("landing.submit_button"))).to_be_disabled()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-010 | `test_tc_jtpz_40_fe_010_invalid_phone_disabled` | `expect(submit).to_be_disabled()` | `expect(submit).to_be_enabled()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-011 | `test_tc_jtpz_40_fe_011_preferred_time_placeholder_disabled` | `expect(page.locator(sel("landing.submit_button"))).to_be_disabled()` | `expect(page.locator(sel("landing.submit_button"))).to_be_enabled()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-012 | `test_tc_jtpz_40_fe_012_submit_by_enter` | `expect(page.locator(sel("landing.submit_button"))).to_be_enabled()` | `expect(page.locator(sel("landing.submit_button"))).to_be_disabled()` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-013 | `test_tc_jtpz_40_fe_013_post_body_and_content_type` | `assert req["post_data_json"] == expected_payload, f"Body mismatch: {req['post_da` | `assert req["post_data_json"] == "MUTATION_WRONG_VAL_XYZ_DO_NOT_LEAVE"  # mutated` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-014 | `test_tc_jtpz_40_fe_014_201_redirects_to_success` | `expect(page).to_have_url(re.compile(r".*/success$"))` | `expect(page).to_have_url(re.compile(".*/MUTATION_NEVER_MATCHES_XYZ$/"))` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-015 | `test_tc_jtpz_40_fe_015_400_inline_errors` | `expect(page.locator(sel("landing.error.name"))).to_have_text("too short")` | `expect(page.locator(sel("landing.error.name"))).to_have_text("MUTATION_WRONG_TEX` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-016 | `test_tc_jtpz_40_fe_016_429_rate_limit_message` | `expect(page.locator(sel("landing.error.rate_limit"))).to_have_text(td["expected_` | `expect(page.locator(sel("landing.error.rate_limit"))).to_have_text("MUTATION_WRO` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-017 | `test_tc_jtpz_40_fe_017_network_error_message` | `expect(page.locator(sel("landing.error.network"))).to_have_text(td["expected_net` | `expect(page.locator(sel("landing.error.network"))).to_have_text("MUTATION_WRONG_` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-024 | `test_tc_jtpz_40_fe_024_xss_protection` | `expect(page.locator(sel("landing.error.name"))).to_have_text(xss_payload)` | `expect(page.locator(sel("landing.error.name"))).to_have_text("MUTATION_WRONG_TEX` | FAIL | PASS | YES |
| TC-JTPZ-40-FE-025 | `test_tc_jtpz_40_fe_025_comment_500_chars` | `expect(page.locator(sel("landing.submit_button"))).to_be_enabled()` | `expect(page.locator(sel("landing.submit_button"))).to_be_disabled()` | FAIL | PASS | YES |
| TC-US-E2E-001 | `test_tc_us_e2e_001_happy_path` | `expect(page.locator(sel("landing.submit_button"))).to_be_disabled()` | `expect(page.locator(sel("landing.submit_button"))).to_be_enabled()` | FAIL | PASS | YES |

### Не применялась (XFAILED)

TC-JTPZ-40-FE-002, TC-JTPZ-40-FE-003, TC-JTPZ-40-FE-018, TC-JTPZ-40-FE-019, TC-JTPZ-40-FE-020, TC-JTPZ-40-FE-021, TC-JTPZ-40-FE-022, TC-JTPZ-40-FE-023, TC-US-E2E-002, TC-US-E2E-003

### Целостность файлов
После всех мутаций выполнен `grep MUTATION_WRONG|MUTATION_NEVER_MATCHES|MUTATION_WRONG_ATTR|MUTATION_WRONG_VAL_XYZ` по `_repo_ui/` — **совпадений не найдено**. Все мутации откатаны.

Финальный прогон полного UI-сьюита: **18 passed, 10 xfailed, 0 failed** (48.36s).
