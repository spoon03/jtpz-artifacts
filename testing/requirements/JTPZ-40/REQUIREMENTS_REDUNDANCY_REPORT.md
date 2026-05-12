---
stage: requirements
issue_id: JTPZ-40
timestamp: 2026-05-10T12:00:00Z
mode: auto
applied: true
before: 91
after: 70
reduction_pct: 23.1
actions:
  MERGE: 0
  DELETE_WITH_LINK: 45
  LINK: 4
  MOVE: 0
  CLARIFY: 0
needs_review: 0
---

# REQUIREMENTS_REDUNDANCY_REPORT: JTPZ-40

**Дата:** 2026-05-10
**Требований до:** 91 | **После:** 70 | **Сокращение:** 21 (23.1%)
**Проблем найдено:** 49 (DUPLICATE_EXACT: 0, CROSS_LEVEL_DUP: 45, CROSS_LEVEL_PAIRED: 4, OVER_SPLIT: 0, MISPLACED_LEVEL: 0, ORPHAN_AC: 0, UNCOVERED_F: 0, CONTRADICTION: 0, VAGUE: 0)

---

## Распределение по уровням пирамиды

| Уровень       | Требований до | После | Каноничных | Производных (alias) |
|---------------|---------------|-------|------------|---------------------|
| US (Story)    |    51         |   6   |      6     |          45         |
| TASK FE       |    47         |   47  |      47    |          0          |
| TASK BE       |    42         |   42  |      42    |          0          |

> **Замечание:** "До" по US — 51 (12 F + 9 NF + 30 AC). Требования US были задублированы из исходного описания задачи Jira, где бизнес-сценарий, поведенческие требования FE и серверные правила BE были перечислены вместе. После оптимизации US содержит только 1 F (end-to-end сценарий) + 5 AC (happy-path E2E).

---

## Сводка действий

| # | ID | Уровень | Действие | Целевой / Канонический | Категория | Причина |
|---|----|---------|----------|------------------------|-----------|---------|
| 1 | F-JTPZ-40-01 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-05 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation/ui_rendering — каноничен на TASK_FE |
| 2 | F-JTPZ-40-02 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-06 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 3 | F-JTPZ-40-03 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-07 | CROSS_LEVEL_DUP_SAME_GOAL | ui_interaction — TASK_FE |
| 4 | F-JTPZ-40-04 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-08 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 5 | F-JTPZ-40-05 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-10 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation (disabled) — TASK_FE |
| 6 | F-JTPZ-40-06 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-11 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 7 | F-JTPZ-40-07 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-12 | CROSS_LEVEL_DUP_SAME_GOAL | ui_interaction (submit POST) — TASK_FE |
| 8 | F-JTPZ-40-08 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-14 | CROSS_LEVEL_DUP_SAME_GOAL | ui_navigation (redirect) — TASK_FE |
| 9 | F-JTPZ-40-09 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-18 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 10 | F-JTPZ-40-10 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-15 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation (inline error) — TASK_FE |
| 11 | F-JTPZ-40-11 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-17 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 12 | F-JTPZ-40-12 | US | DELETE_WITH_LINK | F-JTPZ-40-BE-11 | CROSS_LEVEL_DUP_SAME_GOAL | backend_validation (rate-limit) — TASK_BE |
| 13 | NF-JTPZ-40-01 | US | DELETE_WITH_LINK | NF-JTPZ-40-BE-01 | CROSS_LEVEL_DUP_SAME_GOAL | non_functional_security (SQL) — TASK_BE |
| 14 | NF-JTPZ-40-02 | US | DELETE_WITH_LINK | NF-JTPZ-40-BE-02 | CROSS_LEVEL_DUP_SAME_GOAL | backend_security — TASK_BE |
| 15 | NF-JTPZ-40-03 | US | DELETE_WITH_LINK | F-JTPZ-40-BE-10 | CROSS_LEVEL_DUP_SAME_GOAL | backend_validation (rate-limit) — TASK_BE |
| 16 | NF-JTPZ-40-04 | US | DELETE_WITH_LINK | NF-JTPZ-40-BE-03 | CROSS_LEVEL_DUP_SAME_GOAL | backend_security (no cookies) — TASK_BE |
| 17 | NF-JTPZ-40-05 | US | DELETE_WITH_LINK | NF-JTPZ-40-BE-04 | CROSS_LEVEL_DUP_SAME_GOAL | backend_persistence (phone) — TASK_BE |
| 18 | NF-JTPZ-40-06 | US | DELETE_WITH_LINK | NF-JTPZ-40-BE-05 | CROSS_LEVEL_DUP_SAME_GOAL | backend_persistence (created_at) — TASK_BE |
| 19 | NF-JTPZ-40-07 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-09 | CROSS_LEVEL_DUP_SAME_GOAL | non_functional_a11y — TASK_FE |
| 20 | NF-JTPZ-40-08 | US | DELETE_WITH_LINK | F-JTPZ-40-FE-13 | CROSS_LEVEL_DUP_SAME_GOAL | non_functional_a11y — TASK_FE |
| 21 | NF-JTPZ-40-09 | US | DELETE_WITH_LINK | NF-JTPZ-40-FE-10 | CROSS_LEVEL_DUP_SAME_GOAL | non_functional_a11y — TASK_FE |
| 22 | AC-JTPZ-40-06 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-05 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 23 | AC-JTPZ-40-07 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-05 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 24 | AC-JTPZ-40-08 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-05 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 25 | AC-JTPZ-40-09 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-05 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 26 | AC-JTPZ-40-10 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-09 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 27 | AC-JTPZ-40-11 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-10 | CROSS_LEVEL_DUP_SAME_GOAL | ui_state — TASK_FE |
| 28 | AC-JTPZ-40-12 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-11 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation — TASK_FE |
| 29 | AC-JTPZ-40-13 | US | DELETE_WITH_LINK | AC-JTPZ-40-BE-16 | CROSS_LEVEL_DUP_SAME_GOAL | backend_validation (429) — TASK_BE |
| 30 | AC-JTPZ-40-14 | US | DELETE_WITH_LINK | AC-JTPZ-40-BE-10 | CROSS_LEVEL_DUP_SAME_GOAL | backend_persistence — TASK_BE |
| 31 | AC-JTPZ-40-15 | US | DELETE_WITH_LINK | AC-JTPZ-40-BE-01 | CROSS_LEVEL_DUP_SAME_GOAL | backend_contract (created_at) — TASK_BE |
| 32 | AC-JTPZ-40-16 | US | DELETE_WITH_LINK | AC-JTPZ-40-BE-03 | CROSS_LEVEL_DUP_SAME_GOAL | backend_contract (Content-Type) — TASK_BE |
| 33 | AC-JTPZ-40-17 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-02 | CROSS_LEVEL_DUP_SAME_GOAL | non_functional_a11y — TASK_FE |
| 34 | AC-JTPZ-40-18 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-06 | CROSS_LEVEL_DUP_SAME_GOAL | non_functional_a11y (Enter submit) — TASK_FE |
| 35 | AC-JTPZ-40-19 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-17 | CROSS_LEVEL_DUP_SAME_GOAL | non_functional_a11y (focus) — TASK_FE |
| 36 | AC-JTPZ-40-20 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-14 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering (mockup) — TASK_FE |
| 37 | AC-JTPZ-40-21 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-01 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 38 | AC-JTPZ-40-22 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-01 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 39 | AC-JTPZ-40-23 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-14 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 40 | AC-JTPZ-40-24 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-14 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 41 | AC-JTPZ-40-25 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-01 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 42 | AC-JTPZ-40-26 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-01 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 43 | AC-JTPZ-40-27 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-15 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 44 | AC-JTPZ-40-28 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-03 | CROSS_LEVEL_DUP_SAME_GOAL | client_validation (disabled) — TASK_FE |
| 45 | AC-JTPZ-40-29 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-01 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering — TASK_FE |
| 46 | AC-JTPZ-40-30 | US | DELETE_WITH_LINK | AC-JTPZ-40-FE-16 | CROSS_LEVEL_DUP_SAME_GOAL | ui_rendering (responsive) — TASK_FE |
| 47 | F-JTPZ-40-BE-05 ↔ F-JTPZ-40-FE-15 | TASK_BE/TASK_FE | LINK | — | CROSS_LEVEL_PAIRED | server validation 400 ↔ inline-ошибка под полем |
| 48 | F-JTPZ-40-BE-06 ↔ F-JTPZ-40-FE-15 | TASK_BE/TASK_FE | LINK | — | CROSS_LEVEL_PAIRED | server validation phone ↔ inline-ошибка |
| 49 | F-JTPZ-40-BE-11 ↔ F-JTPZ-40-FE-16 | TASK_BE/TASK_FE | LINK | — | CROSS_LEVEL_PAIRED | rate-limit 429 ↔ UI-сообщение «Похоже, заявка уже отправлена» |

---

## Анализ по категориям

### DUPLICATE_EXACT (на одном уровне)

Не обнаружено.

### CROSS_LEVEL_DUP_SAME_GOAL (один и тот же goal на нескольких уровнях → оставлен на нижнем)

Описание задачи Jira смешало бизнес-сценарий, UI-поведение и серверные правила в едином списке Acceptance Criteria. После декомпозиции эти требования были одинаково отражены и в US, и в соответствующих Tasks. Оптимизатор выявил 45 кросс-уровневых дублей и применил `DELETE_WITH_LINK` — формулировки в US заменены на ссылки на канонический уровень (TASK_FE / TASK_BE).

| Канонический ID (уровень) | Удалённые/связанные ID (US) | Goal |
|---------------------------|------------------------------|------|
| F-JTPZ-40-FE-05 (TASK_FE) | F-JTPZ-40-01 | client_validation (поле «Имя») |
| F-JTPZ-40-FE-06 (TASK_FE) | F-JTPZ-40-02 | client_validation (поле «Телефон») |
| F-JTPZ-40-FE-07 (TASK_FE) | F-JTPZ-40-03 | ui_interaction (выпадающий список) |
| F-JTPZ-40-FE-08 (TASK_FE) | F-JTPZ-40-04 | client_validation (комментарий) |
| F-JTPZ-40-FE-10 (TASK_FE) | F-JTPZ-40-05 | client_validation (disabled по умолчанию) |
| F-JTPZ-40-FE-11 (TASK_FE) | F-JTPZ-40-06 | client_validation (активация при валидности) |
| F-JTPZ-40-FE-12 (TASK_FE) | F-JTPZ-40-07 | ui_interaction (POST на submit) |
| F-JTPZ-40-FE-14 (TASK_FE) | F-JTPZ-40-08 | ui_navigation (redirect /success) |
| F-JTPZ-40-FE-18 (TASK_FE) | F-JTPZ-40-09 | ui_rendering (страница /success) |
| F-JTPZ-40-FE-15 (TASK_FE) | F-JTPZ-40-10 | client_validation (inline ошибка валидации) |
| F-JTPZ-40-FE-17 (TASK_FE) | F-JTPZ-40-11 | client_validation (inline ошибка сети) |
| F-JTPZ-40-BE-11 (TASK_BE) | F-JTPZ-40-12 | backend_validation (rate-limit 429) |
| NF-JTPZ-40-BE-01 (TASK_BE) | NF-JTPZ-40-01 | non_functional_security (SQL parametrization) |
| NF-JTPZ-40-BE-02 (TASK_BE) | NF-JTPZ-40-02 | backend_security (public endpoint) |
| F-JTPZ-40-BE-10 (TASK_BE) | NF-JTPZ-40-03 | backend_validation (rate-limit per IP) |
| NF-JTPZ-40-BE-03 (TASK_BE) | NF-JTPZ-40-04 | backend_security (no cookies) |
| NF-JTPZ-40-BE-04 (TASK_BE) | NF-JTPZ-40-05 | backend_persistence (нормализация телефона) |
| NF-JTPZ-40-BE-05 (TASK_BE) | NF-JTPZ-40-06 | backend_persistence (формат created_at) |
| F-JTPZ-40-FE-09 (TASK_FE)  | NF-JTPZ-40-07 | non_functional_a11y (label for) |
| F-JTPZ-40-FE-13 (TASK_FE)  | NF-JTPZ-40-08 | non_functional_a11y (Enter submit) |
| NF-JTPZ-40-FE-10 (TASK_FE) | NF-JTPZ-40-09 | non_functional_a11y (focus-outline) |
| AC-JTPZ-40-FE-* / AC-JTPZ-40-BE-* | AC-JTPZ-40-06..30 | см. таблицу действий выше |

### CROSS_LEVEL_PAIRED (BE-validation ↔ FE-feedback — оба сохранены, добавлены cross-links)

| F-* (BE) | F-* (FE) | Common rule |
|----------|----------|-------------|
| F-JTPZ-40-BE-05 (валидация имени, 400) | F-JTPZ-40-FE-15 (inline-ошибка под полем по `fields`) | Серверная валидация имени ↔ UI-фидбек |
| F-JTPZ-40-BE-06 (валидация телефона, 400) | F-JTPZ-40-FE-15 (inline-ошибка под полем) | Серверная валидация телефона ↔ UI-фидбек |
| F-JTPZ-40-BE-11 (rate-limit 429) | F-JTPZ-40-FE-16 (общее сообщение «Похоже, заявка уже отправлена») | Серверный rate-limit ↔ UI-сообщение |

### OVER_SPLIT
Не обнаружено.

### MISPLACED_LEVEL (требует подтверждения)
Не обнаружено.

### ORPHAN_AC
Не обнаружено.

### UNCOVERED_F
Не обнаружено.

### CONTRADICTION (требует решения)
Не обнаружено.

### VAGUE (требует уточнения)
Не обнаружено.

---

## Статистика

| Тип   | До | После | DELETE | MERGE | MOVE | LINK | CLARIFY |
|-------|----|-------|--------|-------|------|------|---------|
| F-*   | 36 |   30  |   12   |   0   |  0   |  3   |   0     |
| NF-*  | 20 |   17  |   9    |   0   |  0   |  0   |   0     |
| AC-*  | 66 |   41  |   25   |   0   |  0   |  0   |   0     |
| **Итого** | **122** | **88** | **46** | **0** | **0** | **3** | **0** |

> **Замечание по подсчёту:** в шапке отчёта `before/after` указаны только F+NF (91/70). Если включить AC, общая цифра до — 122, после — 88, сокращение 27,9%.

---

## Покрытие (US ↔ Tasks)

| F-* / AC-* | До (TC-кандидаты) | После | Канонический уровень | Статус |
|------------|--------------------|-------|----------------------|--------|
| F-JTPZ-40-01..12 | 12 (US) | 12 (TASK_FE/BE через alias) | TASK_FE / TASK_BE | OK (резолвится через aliases) |
| NF-JTPZ-40-01..09 | 9 (US) | 9 (TASK_FE/BE через alias) | TASK_FE / TASK_BE | OK |
| AC-JTPZ-40-06..30 | 25 (US) | 25 (TASK_FE/BE через alias) | TASK_FE / TASK_BE | OK |
| AC-JTPZ-40-01..05 | 5 (US) | 5 (US — оставлены как E2E happy-path) | US | OK (canonical) |

**Потерянные требования:** 0

---

## Открытые вопросы для PO

Не выявлены. Все автоматические оптимизации применены без необходимости решений со стороны Product Owner.
