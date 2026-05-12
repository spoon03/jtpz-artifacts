# NOTES JTPZ-40

## Оптимизация требований (2026-05-10)

- Применено: MERGE: 0, DELETE_WITH_LINK: 45, MOVE: 0, LINK: 3, CLARIFY: 0
- Подробности: см. `REQUIREMENTS_REDUNDANCY_REPORT.md` и `optimization-manifest.json`
- Открытые вопросы: отсутствуют (все автоматические оптимизации применены без необходимости решений PO).

### Что было сделано

- 12 функциональных, 9 нефункциональных и 25 acceptance criteria из US были перенесены на канонические уровни TASK_FE / TASK_BE через `DELETE_WITH_LINK`.
- На US оставлены только end-to-end-критерии бизнес-сценария: 1 F (общий happy-path) + 5 AC (активация кнопки → POST → 201 → /success → «Заказать ещё»).
- Между серверной валидацией (TASK_BE) и UI-фидбеком (TASK_FE) добавлены `CROSS_LEVEL_PAIRED` cross-link комментарии в формулировки требований:
  - F-JTPZ-40-BE-05 ↔ F-JTPZ-40-FE-15 (валидация имени → inline-ошибка)
  - F-JTPZ-40-BE-06 ↔ F-JTPZ-40-FE-15 (валидация телефона → inline-ошибка)
  - F-JTPZ-40-BE-11 ↔ F-JTPZ-40-FE-16 (rate-limit 429 → UI-сообщение «Похоже, заявка уже отправлена»)

### Покрытие

Потерянных требований нет — все исходные ID разрешимы через секцию `aliases` в `_index.json` и `optimization-manifest.json`.
