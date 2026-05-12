"""
JTPZ-40 — UI tests for the CallMeBack landing form (isolated, with Playwright route() mocks).

Test cases generated from
testing/scenarios/JTPZ-40/TASK-JTPZ-40-01-SC-UI.json (26 TC, 1 manualOnly excluded).

All expectedResults verified against the contract (TASK-JTPZ-40-01 + AC list).
Real UI/contract mismatches surface as test failures and are tracked as DISC-UI-XXX
in testing/scenarios/JTPZ-40/ERRORS_DISCREPANCIES_UI.md.
"""
import re
import pytest
from playwright.sync_api import Page, expect


# ---------- Helpers ----------

def _fill_valid(page: Page, sel, name: str, phone: str, preferred_time: str, comment: str = ""):
    """Fill all required fields with valid data."""
    page.locator(sel("landing.input.name")).fill(name)
    page.locator(sel("landing.input.phone")).fill(phone)
    page.locator(sel("landing.select.preferred_time")).select_option(preferred_time)
    if comment:
        page.locator(sel("landing.textarea.comment")).fill(comment)


# ====================================================================
# TC-JTPZ-40-FE-001: Рендер лендинга
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.smoke
@pytest.mark.TC_JTPZ_40_FE_001
def test_tc_jtpz_40_fe_001_render_landing(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-001: Landing renders with h1, subtitle, form_card, consent text."""
    td = test_data["JTPZ-40"]
    response = page.goto(f"{config.FRONTEND_URL}/")
    assert response is not None
    assert response.status == 200, f"Expected 200, got {response.status}"
    assert "text/html" in (response.headers.get("content-type") or "").lower()

    expect(page.locator(sel("landing.h1.title"))).to_have_text(td["expected_h1_text"])
    expect(page.locator(sel("landing.subtitle"))).to_have_text(td["expected_subtitle_text"])
    expect(page.locator(sel("landing.form_card"))).to_be_visible()

    # 4 form fields inside the card
    expect(page.locator("input[name=name]")).to_be_visible()
    expect(page.locator("input[type=tel][name=phone]")).to_be_visible()
    expect(page.locator("select[name=preferred_time]")).to_be_visible()
    expect(page.locator("textarea[name=comment]")).to_be_visible()

    expect(page.locator(sel("landing.consent_text"))).to_have_text(td["expected_consent_text"])


# ====================================================================
# TC-JTPZ-40-FE-002: Каждое поле формы имеет связанный <label for=...>
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_002
@pytest.mark.DISC_UI_001
@pytest.mark.xfail(
    reason="BUG: DISC-UI-001 — поле 'Телефон' использует <div class='field-title'>, а не <label for='phone'>. Нарушает a11y и AC-JTPZ-40-FE-02. Jira: JTPZ-58",
    strict=False,
)
def test_tc_jtpz_40_fe_002_labels_for_each_field(page: Page, config):
    """TC-JTPZ-40-FE-002: every form input has an associated <label for=...> with correct text."""
    page.goto(f"{config.FRONTEND_URL}/")

    # Имя
    name_label = page.locator("label[for=name]")
    expect(name_label).to_have_count(1)
    expect(name_label).to_have_text("Имя")

    # Телефон — ожидаем label[for=phone] (Контракт AC-JTPZ-40-FE-02)
    phone_label = page.locator("label[for=phone]")
    expect(phone_label).to_have_count(1)
    expect(phone_label).to_have_text("Телефон")

    # Удобное время
    pt_label = page.locator("label[for=preferred_time]")
    expect(pt_label).to_have_count(1)
    expect(pt_label).to_have_text("Удобное время")

    # Комментарий
    cm_label = page.locator("label[for=comment]")
    expect(cm_label).to_have_count(1)
    expect(cm_label).to_have_text("Комментарий")


# ====================================================================
# TC-JTPZ-40-FE-003: Placeholder'ы полей соответствуют требованиям
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_003
@pytest.mark.DISC_UI_002
@pytest.mark.xfail(
    reason="BUG: DISC-UI-002 — placeholder поля 'Имя' отсутствует, у 'Телефон' и 'Комментарий' — иной текст, чем требует контракт. Jira: JTPZ-59",
    strict=False,
)
def test_tc_jtpz_40_fe_003_placeholders(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-003: each field placeholder matches the requirement."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    expect(page.locator(sel("landing.input.name"))).to_have_attribute("placeholder", td["expected_name_placeholder"])
    expect(page.locator(sel("landing.input.phone"))).to_have_attribute("type", "tel")
    expect(page.locator(sel("landing.input.phone"))).to_have_attribute("placeholder", td["expected_phone_placeholder"])

    first_option = page.locator(f"{sel('landing.select.preferred_time')} option").first
    expect(first_option).to_have_text(td["expected_select_placeholder_text"])
    first_value = first_option.get_attribute("value")
    assert first_value in (None, "") or first_value not in td["preferred_time_values"], \
        f"First option value should not be in {td['preferred_time_values']}, got {first_value!r}"

    expect(page.locator(sel("landing.textarea.comment"))).to_have_attribute("placeholder", td["expected_comment_placeholder"])


# ====================================================================
# TC-JTPZ-40-FE-004: Select содержит 4 опции + placeholder
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_004
def test_tc_jtpz_40_fe_004_select_options(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-004: preferred_time select has placeholder + 4 valid options with correct labels."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    select_loc = page.locator(sel("landing.select.preferred_time"))
    options = select_loc.locator("option")
    expect(options).to_have_count(5)

    # First — placeholder
    expect(options.nth(0)).to_have_text(td["expected_select_placeholder_text"])

    # Remaining four options
    labels = td["preferred_time_labels"]
    expected = [
        ("within_hour", labels["within_hour"]),
        ("today_until_18", labels["today_until_18"]),
        ("tomorrow", labels["tomorrow"]),
        ("any", labels["any"]),
    ]
    for idx, (value, label) in enumerate(expected, start=1):
        opt = options.nth(idx)
        assert opt.get_attribute("value") == value, f"option {idx} value mismatch: expected {value!r}, got {opt.get_attribute('value')!r}"
        expect(opt).to_have_text(label)


# ====================================================================
# TC-JTPZ-40-FE-005: Submit disabled by default
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_005
def test_tc_jtpz_40_fe_005_submit_disabled_by_default(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-005: submit button is disabled on initial load and has correct text."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")
    submit = page.locator(sel("landing.submit_button"))
    expect(submit).to_be_disabled()
    expect(submit).to_have_text(td["expected_submit_text"])


# ====================================================================
# TC-JTPZ-40-FE-006: Submit activates after valid required fields
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_006
def test_tc_jtpz_40_fe_006_submit_enables_when_valid(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-006: submit becomes enabled after all required fields are validly filled."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    submit = page.locator(sel("landing.submit_button"))
    expect(submit).to_be_disabled()

    page.locator(sel("landing.input.name")).fill(td["valid_name"])
    expect(submit).to_be_disabled()

    page.locator(sel("landing.input.phone")).fill(td["valid_phone"])
    expect(submit).to_be_disabled()

    page.locator(sel("landing.select.preferred_time")).select_option("any")
    expect(submit).to_be_enabled()


# ====================================================================
# TC-JTPZ-40-FE-007: Boundary — имя 1 символ — disabled
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.boundary
@pytest.mark.TC_JTPZ_40_FE_007
def test_tc_jtpz_40_fe_007_name_1_char_disabled(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-007: name length 1 keeps submit disabled."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    page.locator(sel("landing.input.name")).fill(td["short_name_1"])
    page.locator(sel("landing.input.phone")).fill(td["valid_phone"])
    page.locator(sel("landing.select.preferred_time")).select_option("tomorrow")

    expect(page.locator(sel("landing.submit_button"))).to_be_disabled()


# ====================================================================
# TC-JTPZ-40-FE-008: Boundary — имя 2 символа — enabled
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.TC_JTPZ_40_FE_008
def test_tc_jtpz_40_fe_008_name_2_chars_enabled(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-008: name length 2 enables submit."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    _fill_valid(page, sel, name=td["boundary_name_2"], phone=td["valid_phone"], preferred_time="any")
    expect(page.locator(sel("landing.submit_button"))).to_be_enabled()


# ====================================================================
# TC-JTPZ-40-FE-009: Boundary — имя 50 символов — enabled
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.TC_JTPZ_40_FE_009
def test_tc_jtpz_40_fe_009_name_50_chars_enabled(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-009: name length 50 enables submit, full text accepted."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")
    name_input = page.locator(sel("landing.input.name"))

    name_input.fill(td["boundary_name_50"])
    expect(name_input).to_have_value(td["boundary_name_50"])
    assert len(name_input.input_value()) == 50

    page.locator(sel("landing.input.phone")).fill(td["valid_phone"])
    page.locator(sel("landing.select.preferred_time")).select_option("any")

    expect(page.locator(sel("landing.submit_button"))).to_be_enabled()


# ====================================================================
# TC-JTPZ-40-FE-010: Boundary — невалидный телефон — disabled
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.boundary
@pytest.mark.TC_JTPZ_40_FE_010
def test_tc_jtpz_40_fe_010_invalid_phone_disabled(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-010: invalid phone format keeps submit disabled."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    page.locator(sel("landing.input.name")).fill(td["valid_name"])
    page.locator(sel("landing.select.preferred_time")).select_option("tomorrow")
    submit = page.locator(sel("landing.submit_button"))
    phone_input = page.locator(sel("landing.input.phone"))

    for bad_phone in (td["invalid_phone_no_prefix"], td["invalid_phone_letters"], td["invalid_phone_short"]):
        phone_input.fill("")
        phone_input.fill(bad_phone)
        # Trigger validation
        phone_input.blur()
        expect(submit).to_be_disabled()


# ====================================================================
# TC-JTPZ-40-FE-011: preferred_time = placeholder — disabled
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.TC_JTPZ_40_FE_011
def test_tc_jtpz_40_fe_011_preferred_time_placeholder_disabled(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-011: preferred_time left on placeholder keeps submit disabled."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    page.locator(sel("landing.input.name")).fill(td["valid_name"])
    page.locator(sel("landing.input.phone")).fill(td["valid_phone"])
    # NOT changing preferred_time — leaves placeholder selected
    expect(page.locator(sel("landing.submit_button"))).to_be_disabled()


# ====================================================================
# TC-JTPZ-40-FE-012: Submit by Enter
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_012
def test_tc_jtpz_40_fe_012_submit_by_enter(page: Page, config, sel, test_data, mock_api):
    """TC-JTPZ-40-FE-012: pressing Enter in any field submits the form on valid data."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    mock_api.mock_response(
        page,
        url_pattern="**/api/requests",
        method="POST",
        status=201,
        body={"id": 1, "status": "accepted", "created_at": "2026-04-23T10:15:00+03:00"},
    )

    _fill_valid(page, sel, name=td["valid_name"], phone=td["valid_phone"], preferred_time="tomorrow")
    expect(page.locator(sel("landing.submit_button"))).to_be_enabled()

    page.locator(sel("landing.input.name")).focus()
    page.keyboard.press("Enter")

    page.wait_for_url(re.compile(r".*/success$"))
    expect(page).to_have_url(re.compile(r".*/success$"))


# ====================================================================
# TC-JTPZ-40-FE-013: POST request body + Content-Type
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_013
def test_tc_jtpz_40_fe_013_post_body_and_content_type(page: Page, config, sel, test_data, mock_api):
    """TC-JTPZ-40-FE-013: Verify POST /api/requests body and Content-Type header."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    captured: list = []
    mock_api.mock_response(
        page,
        url_pattern="**/api/requests",
        method="POST",
        status=201,
        body={"id": 1, "status": "accepted", "created_at": "2026-04-23T10:15:00+03:00"},
        capture=captured,
    )

    expected_payload = {
        "name": td["valid_name"],
        "phone": td["valid_phone"],
        "preferred_time": "within_hour",
        "comment": "Удобно после обеда",
    }

    _fill_valid(page, sel, **{**expected_payload, "comment": expected_payload["comment"]})
    page.locator(sel("landing.submit_button")).click()

    page.wait_for_url(re.compile(r".*/success$"))

    assert len(captured) == 1, f"Expected exactly 1 captured request, got {len(captured)}"
    req = captured[0]
    assert req["method"] == "POST"
    assert req["url"].endswith("/api/requests"), f"Unexpected URL: {req['url']}"
    ct = req["headers"].get("content-type", "").lower()
    assert "application/json" in ct, f"Content-Type missing or wrong: {ct!r}"
    assert req["post_data_json"] == expected_payload, f"Body mismatch: {req['post_data_json']}"


# ====================================================================
# TC-JTPZ-40-FE-014: 201 → redirect /success
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.smoke
@pytest.mark.TC_JTPZ_40_FE_014
def test_tc_jtpz_40_fe_014_201_redirects_to_success(page: Page, config, sel, test_data, mock_api):
    """TC-JTPZ-40-FE-014: 201 response redirects to /success."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    mock_api.mock_response(
        page,
        url_pattern="**/api/requests",
        method="POST",
        status=201,
        body={"id": 1, "status": "accepted", "created_at": "2026-04-23T10:15:00+03:00"},
    )

    _fill_valid(page, sel, name=td["valid_name"], phone=td["valid_phone"], preferred_time="tomorrow")
    page.locator(sel("landing.submit_button")).click()
    page.wait_for_url(re.compile(r".*/success$"))
    expect(page).to_have_url(re.compile(r".*/success$"))


# ====================================================================
# TC-JTPZ-40-FE-015: 400 → inline errors
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.TC_JTPZ_40_FE_015
def test_tc_jtpz_40_fe_015_400_inline_errors(page: Page, config, sel, test_data, mock_api):
    """TC-JTPZ-40-FE-015: 400 validation_failed → inline errors under fields."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    mock_api.mock_response(
        page,
        url_pattern="**/api/requests",
        method="POST",
        status=400,
        body={"error": "validation_failed", "fields": {"phone": "invalid format", "name": "too short"}},
    )

    _fill_valid(page, sel, name=td["valid_name"], phone=td["valid_phone"], preferred_time="tomorrow")
    initial_url = page.url
    page.locator(sel("landing.submit_button")).click()

    expect(page.locator(sel("landing.error.phone"))).to_have_text("invalid format")
    expect(page.locator(sel("landing.error.name"))).to_have_text("too short")
    assert page.url == initial_url, f"URL should not change on 400, got {page.url}"


# ====================================================================
# TC-JTPZ-40-FE-016: 429 → общее сообщение
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.TC_JTPZ_40_FE_016
def test_tc_jtpz_40_fe_016_429_rate_limit_message(page: Page, config, sel, test_data, mock_api):
    """TC-JTPZ-40-FE-016: 429 displays the rate-limit message near submit, URL unchanged."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    mock_api.mock_response(
        page,
        url_pattern="**/api/requests",
        method="POST",
        status=429,
        body={"error": "rate_limited"},
    )

    _fill_valid(page, sel, name=td["valid_name"], phone=td["valid_phone"], preferred_time="tomorrow")
    initial_url = page.url
    page.locator(sel("landing.submit_button")).click()

    expect(page.locator(sel("landing.error.rate_limit"))).to_have_text(td["expected_rate_limit_text"])
    assert page.url == initial_url


# ====================================================================
# TC-JTPZ-40-FE-017: Network error → inline message
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.TC_JTPZ_40_FE_017
def test_tc_jtpz_40_fe_017_network_error_message(page: Page, config, sel, test_data, mock_api):
    """TC-JTPZ-40-FE-017: fetch reject (route.abort) → inline 'Нет связи с сервером'."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")

    mock_api.mock_abort(page, "**/api/requests", error_code="connectionrefused")

    _fill_valid(page, sel, name=td["valid_name"], phone=td["valid_phone"], preferred_time="tomorrow")
    initial_url = page.url
    page.locator(sel("landing.submit_button")).click()

    expect(page.locator(sel("landing.error.network"))).to_have_text(td["expected_network_error_text"])
    assert page.url == initial_url


# ====================================================================
# TC-JTPZ-40-FE-018: /success page content + back to /
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_018
@pytest.mark.DISC_UI_003
@pytest.mark.xfail(
    reason="BUG: DISC-UI-003 — /success содержит текст 'позваним' (опечатка) вместо контрактного 'позвоним'. Jira: JTPZ-60",
    strict=False,
)
def test_tc_jtpz_40_fe_018_success_page(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-018: /success page renders thank-you text and 'Заказать ещё' button → back to /."""
    td = test_data["JTPZ-40"]
    response = page.goto(f"{config.FRONTEND_URL}/success")
    assert response is not None
    assert response.status == 200
    assert "text/html" in (response.headers.get("content-type") or "").lower()

    expect(page.locator(sel("success.thank_you_text"))).to_have_text(td["expected_success_text"])
    order_again = page.locator(sel("success.order_again_button"))
    expect(order_again).to_have_text(td["expected_order_again_text"])

    order_again.click()
    page.wait_for_url(re.compile(r"^https?://[^/]+/$"))
    expect(page).to_have_url(re.compile(r"^https?://[^/]+/$"))


# ====================================================================
# TC-JTPZ-40-FE-019: Мобильный viewport — full width, padding 16
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_019
@pytest.mark.DISC_UI_004
@pytest.mark.xfail(
    reason="BUG: DISC-UI-004 — на мобильном viewport (<600px) карточка формы имеет padding != 16px либо ширина выходит за ожидаемые рамки. Jira: JTPZ-61",
    strict=False,
)
def test_tc_jtpz_40_fe_019_mobile_form_card(browser, config, sel, test_data):
    """TC-JTPZ-40-FE-019: viewport <600px — form card padding 16px, near full width."""
    td = test_data["JTPZ-40"]
    context = browser.new_context(viewport=config.viewport_mobile)
    page = context.new_page()
    try:
        page.goto(f"{config.FRONTEND_URL}/")
        card = page.locator(sel("landing.form_card"))
        padding = card.evaluate("el => getComputedStyle(el).padding")
        assert "16px" in padding, f"Expected padding 16px, got {padding!r}"

        card_width = card.evaluate("el => el.getBoundingClientRect().width")
        # Карточка приближена к ширине viewport (375), не ограничена 480px
        assert card_width <= config.viewport_mobile["width"], f"Card width {card_width} exceeds viewport"
        assert card_width >= config.viewport_mobile["width"] * 0.5, f"Card width {card_width} too small for mobile"
    finally:
        context.close()


# ====================================================================
# TC-JTPZ-40-FE-020: Desktop — max-width 480px, padding 24
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_020
@pytest.mark.DISC_UI_005
@pytest.mark.xfail(
    reason="BUG: DISC-UI-005 — .form-card имеет width:480px и max-width:none (вместо max-width:480px); padding=32px (вместо 24px). Jira: JTPZ-62",
    strict=False,
)
def test_tc_jtpz_40_fe_020_desktop_form_card(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-020: desktop viewport — form card max-width 480px, padding 24px."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")
    card = page.locator(sel("landing.form_card"))
    max_width = card.evaluate("el => getComputedStyle(el).maxWidth")
    padding = card.evaluate("el => getComputedStyle(el).padding")
    assert "480px" in max_width, f"Expected max-width 480px, got {max_width!r}"
    assert "24px" in padding, f"Expected padding 24px, got {padding!r}"


# ====================================================================
# TC-JTPZ-40-FE-021: Submit button style
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_021
@pytest.mark.DISC_UI_006
@pytest.mark.xfail(
    reason="BUG: DISC-UI-006 — кнопка submit: height=41px (вместо 48px), border-radius=6px (вместо 8px). Контракт NF-JTPZ-40-FE-06. Jira: JTPZ-63",
    strict=False,
)
def test_tc_jtpz_40_fe_021_submit_button_style(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-021: submit button height=48px, bg=#2563eb, border-radius=8px."""
    td = test_data["JTPZ-40"]
    page.goto(f"{config.FRONTEND_URL}/")
    _fill_valid(page, sel, name=td["valid_name"], phone=td["valid_phone"], preferred_time="any")
    submit = page.locator(sel("landing.submit_button"))
    expect(submit).to_be_enabled()

    style = submit.evaluate(
        "el => { var s = getComputedStyle(el); return {height: s.height, bg: s.backgroundColor, br: s.borderRadius, color: s.color}; }"
    )
    assert style["height"] == f"{td['expected_submit_height_px']}px", f"Height mismatch: {style['height']}"
    assert style["bg"] == td["expected_submit_bg_rgb"], f"Background mismatch: {style['bg']}"
    assert style["br"] == f"{td['expected_submit_radius_px']}px", f"Border-radius mismatch: {style['br']}"
    # Color should be close to white
    assert style["color"] in ("rgb(255, 255, 255)", "rgba(255, 255, 255, 1)"), f"Color mismatch: {style['color']}"


# ====================================================================
# TC-JTPZ-40-FE-022: Disabled button — opacity 0.5, cursor not-allowed
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_022
@pytest.mark.DISC_UI_007
@pytest.mark.xfail(
    reason="BUG: DISC-UI-007 — disabled submit имеет opacity=1.0 (контракт NF-JTPZ-40-FE-07: 50%). CSS меняет только background и cursor. Jira: JTPZ-64",
    strict=False,
)
def test_tc_jtpz_40_fe_022_disabled_button_style(page: Page, config, sel):
    """TC-JTPZ-40-FE-022: disabled submit — opacity ≈ 0.5, cursor not-allowed."""
    page.goto(f"{config.FRONTEND_URL}/")
    submit = page.locator(sel("landing.submit_button"))
    expect(submit).to_be_disabled()
    style = submit.evaluate(
        "el => { var s = getComputedStyle(el); return {opacity: s.opacity, cursor: s.cursor}; }"
    )
    opacity = float(style["opacity"])
    assert abs(opacity - 0.5) < 0.05, f"Opacity {opacity} not close to 0.5"
    assert style["cursor"] == "not-allowed", f"Cursor mismatch: {style['cursor']!r}"


# ====================================================================
# TC-JTPZ-40-FE-023: Focus-outline on interactive elements (a11y)
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.TC_JTPZ_40_FE_023
@pytest.mark.DISC_UI_008
@pytest.mark.xfail(
    reason="BUG: DISC-UI-008 — глобальное правило '*:focus { outline: none }' убирает focus-outline у всех интерактивных элементов. Нарушает a11y (NF-JTPZ-40-FE-10). Jira: JTPZ-65",
    strict=False,
)
def test_tc_jtpz_40_fe_023_focus_outline(page: Page, config, sel):
    """TC-JTPZ-40-FE-023: focus outline visible on each interactive control."""
    page.goto(f"{config.FRONTEND_URL}/")
    targets = [
        sel("landing.input.name"),
        sel("landing.input.phone"),
        sel("landing.select.preferred_time"),
        sel("landing.textarea.comment"),
        sel("landing.submit_button"),
    ]
    for selector_str in targets:
        page.locator(selector_str).focus()
        style = page.locator(selector_str).evaluate(
            "el => { var s = getComputedStyle(el); return {style: s.outlineStyle, width: s.outlineWidth}; }"
        )
        assert style["style"] != "none", f"Outline style 'none' for {selector_str!r}"
        # Strip 'px', parse
        width_val = float(re.sub(r"[^0-9.]", "", style["width"]) or "0")
        assert width_val > 0, f"Outline width 0 for {selector_str!r}: got {style['width']!r}"


# ====================================================================
# TC-JTPZ-40-FE-024: XSS защита
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.security
@pytest.mark.TC_JTPZ_40_FE_024
def test_tc_jtpz_40_fe_024_xss_protection(page: Page, config, sel, test_data, mock_api):
    """TC-JTPZ-40-FE-024: error message rendered as textContent — no XSS execution."""
    td = test_data["JTPZ-40"]
    xss_payload = "<img src=x onerror=alert('xss')>"

    dialog_fired: list = []
    page.on("dialog", lambda d: (dialog_fired.append(d.message), d.dismiss()))

    page.goto(f"{config.FRONTEND_URL}/")
    mock_api.mock_response(
        page,
        url_pattern="**/api/requests",
        method="POST",
        status=400,
        body={"error": "validation_failed", "fields": {"name": xss_payload}},
    )

    _fill_valid(page, sel, name="Иван", phone=td["valid_phone"], preferred_time="any")
    page.locator(sel("landing.submit_button")).click()

    expect(page.locator(sel("landing.error.name"))).to_have_text(xss_payload)
    assert dialog_fired == [], f"Unexpected alert/dialog fired: {dialog_fired}"

    # No injected <img> in error container
    img_count = page.locator(f"{sel('landing.error.name')} img").count()
    assert img_count == 0, f"Found {img_count} <img> tags inside name-error — XSS detected"


# ====================================================================
# TC-JTPZ-40-FE-025: Boundary — комментарий 500 символов
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.TC_JTPZ_40_FE_025
def test_tc_jtpz_40_fe_025_comment_500_chars(page: Page, config, sel, test_data):
    """TC-JTPZ-40-FE-025: comment exactly 500 chars accepted, submit stays enabled."""
    td = test_data["JTPZ-40"]
    comment_500 = "*" * 500
    page.goto(f"{config.FRONTEND_URL}/")

    page.locator(sel("landing.input.name")).fill("Иван")
    page.locator(sel("landing.input.phone")).fill(td["valid_phone"])
    page.locator(sel("landing.select.preferred_time")).select_option("any")
    textarea = page.locator(sel("landing.textarea.comment"))
    textarea.fill(comment_500)
    expect(textarea).to_have_value(comment_500)
    assert len(textarea.input_value()) == 500

    expect(page.locator(sel("landing.submit_button"))).to_be_enabled()
