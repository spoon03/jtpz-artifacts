# ERRORS_TEST-DATA_API: JTPZ-40

**Дата:** 2026-05-10
**Источник:** test-automation-api (Phase 1–3)
**Задача:** JTPZ-40 — Посетитель оставляет заявку на обратный звонок

## Сводка

| ID | Тестовые данные | Статус | Где использовано |
|----|-----------------|--------|------------------|
| TD-001 | Способ доступа к SQLite БД из тестов | **RESOLVED** | TC-001..006, 015, 018, 028, 030 |
| TD-002 | Способ очистки in-memory rate-limit кэша между тестами | **RESOLVED** | TC-021, 022, 023 |
| TD-004 | Уникальные данные для параллельного прогона | **RESOLVED** | Все TC |

**Открытых пунктов на этапе автоматизации API: 0** — все DEFERRED_TO_LEVEL_API
закрыты в `conftest.py` / `helpers.py`.

---

## TD-001 (RESOLVED): SQLite access

**Решение:** прямое подключение через `sqlite3.connect(DB_PATH)`.
- `DB_PATH` берётся из env (`.env` файла), default — `call_requests.db`.
- Реализация — модуль `helpers.py`: контекстный менеджер `db_connection()`,
  функции `select_request_by_id(id)`, `count_requests_by(**fields)`,
  `delete_request_by_id(id)`, `delete_requests_by_phone(phone)`.
- В тестах используются через прямой импорт из `helpers` (`from helpers import ...`).
- Cleanup-фикстуры `cleanup_ids` и `cleanup_phones` объявлены в `conftest.py`.

## TD-002 (RESOLVED): Rate-limit cache reset

**Решение:** комбинация двух стратегий.
- **Уникальные данные** (через `helpers.unique_phone()` + `helpers.unique_comment()`)
  — для большинства тестов гарантируется уникальный rate-limit-ключ, поэтому
  кэш SUT не мешает.
- **Маркер `@pytest.mark.serial`** для прицельных rate-limit-тестов
  (TC-021/022/023). Эти тесты используют ОДИН фиксированный phone в трёх
  последовательных запросах, что и составляет суть теста. Запуск только
  последовательный (`-p no:xdist` или без xdist).

> **Замечание:** на момент прогона rate-limit в SUT не реализован
> (DISC-API-014), поэтому стратегия очистки кэша де-факто не понадобилась,
> но осталась корректной для будущего фикса.

## TD-004 (RESOLVED): Unique data for parallel runs

**Решение:** factory `unique_phone()` (формат `+79` + 9 случайных цифр) и
`unique_comment()` (`prefix-uuid4hex12`) в `helpers.py`. Все тесты, кроме
явно проверяющих формат phone (TC-012/013/014/015 — фиксированные значения)
и rate-limit (TC-021/022/023 — общий фиксированный phone по дизайну),
используют unique-payload через `unique_phone()/unique_comment()`. Это
обеспечивает изоляцию даже при параллельном прогоне.
