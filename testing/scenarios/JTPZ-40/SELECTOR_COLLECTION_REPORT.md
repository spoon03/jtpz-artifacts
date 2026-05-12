# Selector Collection Report: JTPZ-40

**Date:** 2026-05-10
**Mode:** bootstrap (SINGLE-AGENT, sequential)
**Base URL:** http://localhost:5000
**SUT:** callmeback (Flask + HTML/JS, ai-rnd/qa-benchmark-callmeback)

## Summary

| Status | Count |
|--------|-------|
| Collected (new) | 15 |
| Validated (existing) | 0 |
| Unchanged | 0 |
| Failed | 0 |
| **Total** | **15** |

## Источники

- UI сценарии: `testing/scenarios/JTPZ-40/TASK-JTPZ-40-01-SC-UI.json`, `US-JTPZ-40-SC-E2E.json`
- Placeholder-расчёт: 15 уникальных `${selector:...}` ссылок (`landing.*` + `success.*`)
- DOM-инспекция: live-сессия Playwright по двум страницам (`/`, `/success`)

## Решения по проектированию селекторов

- Все form-поля и кнопка submit имеют уникальные `id` — используем id-селекторы (`#name`, `#phone`, `#preferred_time`, `#comment`, `#submit-btn`).
- Поле-ошибки уже разделены на `#name-error`, `#phone-error`, `#preferred_time-error`, `#comment-error` (per-field) + общий `#form-error` (для rate-limit/network).
- `landing.error.rate_limit` и `landing.error.network` оба маппятся на `#form-error` — это shared контейнер, текст отличает их (определяется по содержимому из `ui_messages` в Global Context).
- `landing.consent_text` соответствует `<p class="privacy-note">` (не было класса `consent`).
- `landing.form_card` = `.form-card` (uniq контейнер формы).
- `success.order_again_button` = `a.btn-link` (ссылка-кнопка, `href="/"`).

## Новые селекторы (все 15)

### landing (`/`)

| Element | Selector | Type | matchCount |
|---------|----------|------|------------|
| h1.title | `h1` | css | 1 |
| subtitle | `.subtitle` | class | 1 |
| form_card | `.form-card` | class | 1 |
| consent_text | `.privacy-note` | class | 1 |
| input.name | `#name` | id | 1 |
| input.phone | `#phone` | id | 1 |
| select.preferred_time | `#preferred_time` | id | 1 |
| textarea.comment | `#comment` | id | 1 |
| submit_button | `#submit-btn` | id | 1 |
| error.name | `#name-error` | id | 1 |
| error.phone | `#phone-error` | id | 1 |
| error.rate_limit | `#form-error` | id | 1 |
| error.network | `#form-error` | id | 1 |

### success (`/success`)

| Element | Selector | Type | matchCount |
|---------|----------|------|------------|
| thank_you_text | `.success-text` | class | 1 |
| order_again_button | `a.btn-link` | css | 1 |

## Validated Selectors

Все 15 селекторов проверены живым Playwright-запросом (`page.locator(sel).count() == 1`).

## Failed Elements

Нет.

## Screenshots

- `screenshots/selectors/landing.png` — главная страница со свежей формой
- `screenshots/selectors/landing_after_submit_empty.png` — submit отключён при пустой форме (кнопка `disabled`, JS-валидация не пропускает submit)
- `screenshots/selectors/landing_bad_phone.png` — невалидный телефон, отображение `#phone-error` и `#preferred_time-error`
- `screenshots/selectors/success.png` — страница успеха `/success`

## Замечания

- Submit-кнопка изначально `disabled` — для UI-тестов важна предзаливка валидных полей перед кликом.
- `#form-error` используется одновременно для rate-limit-сообщения (HTTP 429: "Слишком много запросов. Попробуйте позже") и network-ошибки (fetch fail: "Нет связи с сервером"). Тексты приведены в Global Context (`ui_messages` в `test_data.yaml`); в тестах ассертится `inner_text()` после триггера соответствующего сценария.
- `preferred_time-error` (placeholder `landing.error.preferred_time`) в сценариях не используется как именованный плейсхолдер, поэтому не добавлен в SELECTORS.json (incremental-принцип — собираем только то, на что ссылаются сценарии).
- `comment-error` также не упоминается в сценариях — не добавлен.
