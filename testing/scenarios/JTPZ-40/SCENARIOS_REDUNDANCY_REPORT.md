---
stage: scenarios
issue_id: JTPZ-40
timestamp: 2026-05-10T00:00:00Z
mode: auto
applied: true
before: 59
after: 59
reduction_pct: 0.0
actions:
  DELETE: 0
  MERGE: 0
  SIMPLIFY: 0
aliases_normalized: 0
orphans: 0
needs_review: 8
---

# SCENARIOS_REDUNDANCY_REPORT: JTPZ-40

**Дата:** 2026-05-10
**Сценариев до:** 59 | **Сценариев после:** 59 | **Сокращение:** 0 (0%)
**Алиасов нормализовано:** 0 | **orphan_requirement:** 0

---

## Сводка действий

| # | TC ID | Действие | Целевой TC | Категория | Причина |
|---|-------|----------|------------|-----------|---------|
| — | — | — | — | — | Auto-safe действий не применено |

В режиме `--auto` ни одной авто-безопасной правки не выполнено. Подробности — в анализе по категориям ниже.

---

## Анализ по категориям

### pyramid_misplacement

Прямых случаев `pyramid_misplacement` с DELETE-действием **не найдено**. Все TC, у которых классификатор предположил backend-goal на UI/E2E уровне, относятся к подкатегории `backend_goal_in_ui` (см. ниже) и в `--auto` не применяются.

### backend_goal_in_ui (требует решения — open_questions)

Категория Ask-only: в `--auto` не применяется. Перенесена в `open_questions` манифеста и в раздел «Открытые вопросы» ниже. Все перечисленные TC по содержанию шагов (рендер страницы, обработка ответа в UI, e2e-цепочка с реальным backend) — корректные UI/E2E-тесты. Триггеры классификатора (упоминание `/api/`, кодов `201/400/429`) дают ложно-положительные срабатывания. Решение по каждому — за человеком.

| TC ID | Уровень | Причина срабатывания триггера | Реальная ценность TC |
|---|---|---|---|
| TC-JTPZ-40-FE-001 | ui_isolated | Mock precondition упоминает `/api/requests` | UI-rendering лендинга (h1, subtitle, форма) |
| TC-JTPZ-40-FE-012 | ui_isolated | Mock на `/api/` в precondition | UI-interaction: submit формы по Enter (a11y) |
| TC-JTPZ-40-FE-013 | ui_isolated | Проверка тела/Content-Type fetch-запроса | client_validation контракта: как UI строит запрос |
| TC-JTPZ-40-FE-014 | ui_isolated | Mock возвращает 201 → проверка редиректа | ui_navigation: обработка 201 в UI |
| TC-JTPZ-40-FE-015 | ui_isolated | Mock возвращает 400 → inline-ошибки | client_validation: рендер inline-ошибок |
| TC-JTPZ-40-FE-016 | ui_isolated | Mock 429 → общее сообщение | ui_rendering: rate-limit message |
| TC-JTPZ-40-FE-018 | ui_isolated | Mock на `/api/` в precondition | ui_rendering: страница `/success` |
| TC-JTPZ-40-FE-024 | ui_isolated | 400 + XSS-payload в response.fields | client_validation/security: textContent escape |
| TC-US-E2E-001 | e2e | POST/201/redirect | integration: реальный happy-path с БД |
| TC-US-E2E-002 | e2e | POST/400 | integration: gap клиент-vs-сервер валидации |
| TC-US-E2E-003 | e2e | POST/201/POST/429 | integration: реальный rate-limit и UI-cleanup |

**Рекомендация:** оставить все эти TC как есть. У каждого есть уникальная UI/E2E-ценность (рендер, навигация, реальный backend-flow), которая не покрывается API-тестами.

### excessive_granularity

Найдена одна группа из 3 TC на одно требование:

| Требование | TC IDs | Pairwise Jaccard (max) | Действие |
|---|---|---|---|
| F-JTPZ-40-FE-05 + F-JTPZ-40-FE-11 | TC-JTPZ-40-FE-007, TC-JTPZ-40-FE-008, TC-JTPZ-40-FE-009 | 0.68 | KEEP |

Это граничные значения длины имени (1, 2, 50 символов). Pairwise Jaccard < 0.80 → шаги достаточно различаются. Это валидное boundary-покрытие, не дубль. **MERGE не выполняется.**

### e2e_step_overlap

| Пара | Jaccard | Действие |
|---|---|---|
| TC-US-E2E-001 ↔ TC-US-E2E-002 | 0.10 | KEEP |
| TC-US-E2E-001 ↔ TC-US-E2E-003 | 0.09 | KEEP |
| TC-US-E2E-002 ↔ TC-US-E2E-003 | 0.17 | KEEP |

Все пары < 0.70 — пересечений шагов нет, упрощать нечего.

### orphan_requirement

Не найдено. Все ссылки на `requirementIds`/`acceptanceCriteria` из TC резолвятся в canonical ID из `_index.json`. Алиасы из `_index.json.aliases` в TC не используются (генератор уже выдал canonical IDs).

---

## Открытые вопросы (open_questions)

8 уникальных TC попали в категорию `backend_goal_in_ui` (3 из 11 строк выше — 003 не считаем, FE-001/012 — false positives на mock-precondition). Реально требуют ручного review при `validation_before_automation`:

1. **TC-JTPZ-40-FE-013** — переклассифицировать goal как `client_validation` (проверка построения запроса в UI). Решение: KEEP.
2. **TC-JTPZ-40-FE-014** — переклассифицировать как `ui_navigation`. KEEP.
3. **TC-JTPZ-40-FE-015** — переклассифицировать как `client_validation`. KEEP.
4. **TC-JTPZ-40-FE-016** — переклассифицировать как `ui_rendering`. KEEP.
5. **TC-JTPZ-40-FE-018** — переклассифицировать как `ui_rendering`. KEEP.
6. **TC-JTPZ-40-FE-024** — переклассифицировать как `client_validation`/security UI-rendering. KEEP.
7. **TC-US-E2E-002** — оставить как `business_value`/integration (gap клиент-сервер). KEEP.
8. **TC-US-E2E-003** — оставить как `integration_persistence` (rate-limit реальный). KEEP.

Все рекомендованные решения — **KEEP**. Удаление не предлагается ни по одному.

---

## Статистика

| Уровень | До | После | DELETE | MERGE | SIMPLIFY |
|---------|----|-------|--------|-------|----------|
| API     | 30 | 30    | 0      | 0     | 0        |
| UI      | 26 | 26    | 0      | 0     | 0        |
| E2E     | 3  | 3     | 0      | 0     | 0        |
| ИТОГО   | 59 | 59    | 0      | 0     | 0        |

## Покрытие требований

| Требование | До | После | Статус |
|---|---|---|---|
| Все 53 referenced canonical IDs | покрыты | покрыты | OK |

**Потерянные требования:** 0 | **orphan_requirement:** 0

---

## Safety-инварианты

- I1 (нет потери покрытия): соблюдён — действий 0, coverage_before == coverage_after.
- I2 (manual сохраняется): TC-JTPZ-40-FE-026 (VISUAL_SUBJECTIVE) присутствует в `*-SC-UI.json` без изменений.
- I3 (destructive E2E): не применимо — destructive-сценариев нет.
- I4 (CROSS_LEVEL_PAIRED): не применимо — действий не было.
- I7 (backup): не требовался — файлы не модифицировались.
- I8 (идемпотентность): повторный прогон даст 0 действий.
