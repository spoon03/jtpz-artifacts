# NOTES: JTPZ-40 (API scope)

**Дата:** 2026-05-10
**Источник:** test-scenarios-generator (subagent, API scope only — TASK-JTPZ-40-02)

## Открытые вопросы

Открытых вопросов не осталось. См. `ERRORS_TEST-DATA.md` — все пункты переведены в статус CLOSED либо DEFERRED_TO_LEVEL_API/UI (резолв на этапе автоматизации).

### Перенесено в test-automation-api (--level api / conftest.py)
1. **TD-001:** доступ к SQLite БД из тестов (sqlite3-fixture, путь из `DB_PATH`).
2. **TD-002:** очистка in-memory rate-limit (serial-сьют для TC-021..023 + уникальные данные для остальных).
3. **TD-004:** уникальные phone/comment per-test для параллельного прогона.

### Перенесено в test-automation-ui (--level ui)
4. **TD-005:** SELECTORS.json — генерируется `test-selectors-collector` (Stage 2.5).
5. **TD-006:** Playwright `page.route()` — mock-fixture'ы.
6. **TD-007:** `route.abort('failed')` для имитации сетевой ошибки.

## Решённые вопросы

1. ✅ **Источник client_ip для rate-limit (DISC-001, 2026-05-10).** Принят `request.remote_addr` (Flask default) как baseline; X-Forwarded-For не учитывается (локальный dev без reverse proxy).

2. ✅ **Поведение при невалидном `Content-Type` / битом JSON (DISC-002, 2026-05-10).** Принято поведение Flask по умолчанию (400 без специфицированного формата); OUT_OF_SCOPE текущей задачи.

3. ✅ **Семантика `comment: null` (DISC-003, 2026-05-10).** OpenAPI принят как источник правды: `null` эквивалентен отсутствию → 201, БД=`''`. Добавлен TC-JTPZ-40-BE-018b.

4. ✅ **Текст inline-ошибок 400 на UI (DISC-004, 2026-05-10).** Принято: фронт использует значение `fields[name]` как готовый текст без локализационного маппинга (`form.js: setError(k, msg)`).

5. ✅ **Текст 429 / сетевой ошибки на UI (DISC-005, 2026-05-10).** Приняты фактические тексты реализации: 429 → «Слишком много запросов. Попробуйте позже»; network → «Нет связи с сервером».

6. ✅ **Стратегия XSS-защиты на UI (DISC-006, 2026-05-10).** Принят `textContent` (никакого innerHTML с raw-значениями), автотестируемый критерий — отсутствие тегов из payload в DOM.

7. ✅ **Семантика «Заказать ещё» на /success (DISC-007, 2026-05-10).** Допустимы оба варианта (`<a>` или `<button>`); ключевой критерий — клик ведёт на `/`.

8. ✅ **TD-003: Базовый URL сервиса (2026-05-10) [AUTO].** `API_BASE_URL` env, default `http://localhost:5000` (из services_endpoints.yaml). Зафиксировано в test_data.yaml `runtime.api_base_url`.

9. ✅ **TD-008: UI-тексты network/rate-limit (2026-05-10) [AUTO].** Тексты подтверждены, зафиксированы в test_data.yaml `ui_messages`. expectedResult в TC-FE-016/017, TC-US-E2E-003 уже обновлены на discrepancies-fix.

10. ✅ **TD-009: Cleanup E2E-заявок (2026-05-10) [AUTO].** Изоляция через уникальные phone (TD-004) + cleanup через прямое SQL-удаление (общий sqlite3-fixture). Зафиксировано в test_data.yaml `test_isolation.e2e_cleanup`.

## Технические замечания

- Все mock-зависимости проверены против `api_callmeback.yaml` — внешних сервисов нет, поэтому `mockDependencies = []` в API-сьюте.
- E2E (US) и UI (Frontend) сценарии в этом запуске не генерируются — они производятся параллельным UI-агентом (`US-JTPZ-40-SC-E2E.json` уже создан другим агентом до начала этого запуска; не трогался).
- Поле `created_at` ожидается в часовом поясе Europe/Moscow (`+03:00`); это критично для assertion'ов — рекомендуется не использовать строгое сравнение всей строки, а только regex / timezone-aware parse.
- Для тестов с `unique` ограничением (если в реализации появится) — текущая схема `call_requests` не содержит UNIQUE индексов на `(phone, preferred_time)`, дубли допустимы на уровне БД (защита только через rate-limit).

## Оптимизация сценариев (2026-05-10)

Удалено 0 избыточных TC, объединено 0 TC, упрощено 0 TC.
Алиасов нормализовано: 0. orphan_requirement: 0.
Сокращение: 59 → 59 TC (0%).
Auto-safe действий не было: все потенциальные срабатывания относятся к категории `backend_goal_in_ui` (Ask-only), которая в `--auto` не применяется. 8 пунктов вынесено в `open_questions` манифеста для ревью на стадии `validation_before_automation`.
Подробности: SCENARIOS_REDUNDANCY_REPORT.md
