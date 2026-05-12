# ERRORS_TEST-DATA_UI: JTPZ-40

**Дата:** 2026-05-10
**Источник:** test-automation-ui, Phase 2 — debug (mode: automator)

---

## Сводка

Открытых пунктов: 0.

В ходе генерации и отладки UI-автотестов недостающих тестовых данных не выявлено.
Все данные (имена, телефоны, тексты, ожидаемые значения placeholder'ов и стилей)
получены из контракта (`testing/requirements/JTPZ-40/`) и сценариев
(`testing/scenarios/JTPZ-40/*-SC-*.json`), нормированы и сохранены в
`testing/auto/JTPZ-40/_repo_ui/test_data.yaml` под ключом `JTPZ-40:`.

Известные ограничения окружения:

- E2E TC-US-E2E-003 (rate-limit) использует уникальный телефон на каждом запуске
  через time-based suffix (`_unique_phone()`) для соблюдения rate-limit правила
  `(client_ip, name, phone, preferred_time, comment) уникален в окне 60 секунд`.
  Это не пробел в данных, а реализация требования сценария к окружению.
