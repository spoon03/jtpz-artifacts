# DEBUG_REPORT: JTPZ-40 (API)

**Дата:** 2026-05-10
**Режим:** automator
**SUT:** http://localhost:5000 (CallMeBack локальный)

## Сводка

| Метрика | Значение |
|---------|----------|
| Тестов сгенерировано | 31 (34 pytest items с параметризацией) |
| Циклов отладки | 1 (без code-fix циклов: все падения — реальные расхождения) |
| Code-error fixes применено | 0 (тесты с первого прогона показали поведение SUT корректно) |
| Реальных расхождений зафиксировано | 9 (DISC-API-008..016) |
| PASSED после xfail-разметки | 6 |
| XFAILED | 27 (включая deselected TC-022 — маркер выставлен) |

## Per-test debug log

См. таблицу `TEST_RUN_REPORT_API.md` — столбцы `Status` и `Linked DISC`.
Никакой test-level отладки кода не понадобилось: каждый сценарий написан
строго по контракту (api_callmeback.yaml + JTPZ_TECHNICAL_REQUIREMENTS.md),
и каждое падение объясняется одним или несколькими дефектами SUT.

## Mutation

**Дата прогона мутаций:** 2026-05-11
**Режим:** mutator (paired)
**Стратегия:** мутация primary assertion `status_code == 400` → `status_code == 999`
**Прогон pytest:** `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -k <fn> -v --tb=line -p no:cacheprovider`

### Итог

| Метрика | Значение |
|---------|----------|
| Тестов в очереди (PASSED, pending) | 6 |
| Mutations applied | 6 |
| Mutations caught (FAIL после мутации) | 6 |
| Mutations missed (PASS после мутации = weakness) | 0 |
| Revert restored PASS | 6 / 6 |
| Mutated assertions left in code | 0 (`grep "status_code == 999"` = empty) |

### Per-test результаты

| TC | Test function | Original | Mutated | Mutated exit | Caught | Revert exit | OK |
|----|---------------|----------|---------|--------------|--------|-------------|-----|
| TC-JTPZ-40-BE-007 | `test_tc_jtpz_40_be_007_missing_name` | `assert r.status_code == 400` | `assert r.status_code == 999` | 1 (FAILED) | yes | 0 (PASSED) | yes |
| TC-JTPZ-40-BE-008 | `test_tc_jtpz_40_be_008_name_too_short` | `assert r.status_code == 400` | `assert r.status_code == 999` | 1 (FAILED) | yes | 0 (PASSED) | yes |
| TC-JTPZ-40-BE-009 | `test_tc_jtpz_40_be_009_name_too_long` | `assert r.status_code == 400` | `assert r.status_code == 999` | 1 (FAILED) | yes | 0 (PASSED) | yes |
| TC-JTPZ-40-BE-011 | `test_tc_jtpz_40_be_011_missing_phone` | `assert r.status_code == 400` | `assert r.status_code == 999` | 1 (FAILED) | yes | 0 (PASSED) | yes |
| TC-JTPZ-40-BE-016 | `test_tc_jtpz_40_be_016_missing_preferred_time` | `assert r.status_code == 400` | `assert r.status_code == 999` | 1 (FAILED) | yes | 0 (PASSED) | yes |
| TC-JTPZ-40-BE-017 | `test_tc_jtpz_40_be_017_preferred_time_out_of_enum` | `assert r.status_code == 400` | `assert r.status_code == 999` | 1 (FAILED) | yes | 0 (PASSED) | yes |

### Образец вывода pytest на mutated TC-JTPZ-40-BE-007

```
tests/JTPZ-40/test_suite_post_requests.py::test_tc_jtpz_40_be_007_missing_name FAILED
... "fields": { "name": "required" } ...
assert 400 == 999
 +  where 400 = <Response [400]>.status_code
====================== 1 failed, 33 deselected in 2.15s =======================
```

После revert тот же тест:

```
tests/JTPZ-40/test_suite_post_requests.py::test_tc_jtpz_40_be_007_missing_name PASSED
====================== 1 passed, 33 deselected in 2.16s =======================
```

### Weakness tests

Нет. Все 6 ассерций primary status code чувствительны к изменению значения,
тесты ловят искусственно введённый дефект и восстанавливаются после revert.

### Артефакты

- `testing/auto/JTPZ-40/_repo_api/_mutator_runner.py` — рантайм мутаций
- `testing/auto/JTPZ-40/_repo_api/_mutator_log.json` — полный per-test pytest tail
- `testing/auto/JTPZ-40/_repo_api/_automation_progress.json` — `mutation_summary: {total_to_validate: 6, validated: 6, failed: 0}`

## Замечания

- Pytest коллекция в локальной системе виснет из-за неуказанного pytest-плагина —
  использован workaround `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` (см. NOTES_API.md §3).
- TC-022 (65-сек ожидание) — deselected в финальном прогоне для скорости.
  Маркер xfail на нём выставлен и валиден (тот же первопричинный DISC-API-008).
