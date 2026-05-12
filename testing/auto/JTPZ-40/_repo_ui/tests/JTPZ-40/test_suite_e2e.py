"""
JTPZ-40 — E2E tests for the CallMeBack flow (real backend, no mocks).

Test cases generated from
testing/scenarios/JTPZ-40/US-JTPZ-40-SC-E2E.json (3 TC).

Each test exercises the real chain UI -> POST /api/requests -> SQLite -> /success.
Tests serialized via @pytest.mark.serial; rate-limit and unique-key constraints
require unique phones across runs.
"""
import re
import time
import pytest
from playwright.sync_api import Page, expect


def _unique_phone(seed: str = "") -> str:
    """Generate a unique phone matching ^\\+7\\d{10}$ using time-based suffix.

    The /api/requests endpoint rate-limits on (client_ip, name, phone, preferred_time, comment)
    within 60 seconds. Using a unique phone per test guarantees a clean 201.
    """
    suffix = str(int(time.time() * 1000))[-10:]
    return "+7" + suffix


# ====================================================================
# TC-US-E2E-001: happy-path full cycle
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.e2e
@pytest.mark.smoke
@pytest.mark.positive
@pytest.mark.serial
@pytest.mark.TC_US_E2E_001
def test_tc_us_e2e_001_happy_path(page: Page, config, sel, test_data):
    """TC-US-E2E-001: submit valid form -> POST 201 -> /success -> back to /."""
    td = test_data["JTPZ-40"]
    phone = _unique_phone("e2e-001")
    name = td["valid_name"]
    comment = "Удобно после обеда"

    # Step 1
    page.goto(f"{config.FRONTEND_URL}/")
    expect(page.locator(sel("landing.h1.title"))).to_have_text(td["expected_h1_text"])
    expect(page.locator(sel("landing.subtitle"))).to_have_text(td["expected_subtitle_text"])
    submit = page.locator(sel("landing.submit_button"))
    expect(submit).to_be_disabled()

    # Step 2
    page.locator(sel("landing.input.name")).fill(name)
    expect(page.locator(sel("landing.input.name"))).to_have_value(name)
    expect(submit).to_be_disabled()

    # Step 3
    page.locator(sel("landing.input.phone")).fill(phone)
    expect(page.locator(sel("landing.input.phone"))).to_have_value(phone)
    expect(submit).to_be_disabled()

    # Step 4
    page.locator(sel("landing.select.preferred_time")).select_option("within_hour")
    expect(page.locator(sel("landing.select.preferred_time"))).to_have_value("within_hour")
    expect(submit).to_be_enabled()

    # Step 5
    page.locator(sel("landing.textarea.comment")).fill(comment)
    expect(page.locator(sel("landing.textarea.comment"))).to_have_value(comment)
    expect(submit).to_be_enabled()

    # Step 6: click submit, intercept request to verify body via Network event
    with page.expect_response(re.compile(r".*/api/requests")) as resp_info:
        submit.click()
    response = resp_info.value
    assert response.request.method == "POST"
    assert "application/json" in (response.request.headers.get("content-type", "").lower())
    assert response.status in (200, 201), f"Expected 200/201, got {response.status}: {response.text()}"

    # Step 7
    page.wait_for_url(re.compile(r".*/success$"))
    expect(page).to_have_url(re.compile(r".*/success$"))
    expect(page.locator(sel("success.thank_you_text"))).to_be_visible()
    expect(page.locator(sel("success.order_again_button"))).to_have_text(td["expected_order_again_text"])

    # Step 8
    page.locator(sel("success.order_again_button")).click()
    page.wait_for_url(re.compile(r"^https?://[^/]+/$"))
    expect(page).to_have_url(re.compile(r"^https?://[^/]+/$"))
    expect(page.locator(sel("landing.submit_button"))).to_be_disabled()


# ====================================================================
# TC-US-E2E-002: server-side validation 400 → inline error
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.e2e
@pytest.mark.negative
@pytest.mark.serial
@pytest.mark.TC_US_E2E_002
@pytest.mark.xfail(
    reason="BUG: DISC-API-011 (см. ERRORS_DISCREPANCIES_API.md) — backend не валидирует name на спецсимволы / не делает trim, возвращает 200 вместо 400 validation_failed.",
    strict=False,
)
def test_tc_us_e2e_002_server_validation_inline_error(page: Page, config, sel, test_data):
    """TC-US-E2E-002: client validation passes special-chars name but backend returns 400 -> inline error."""
    td = test_data["JTPZ-40"]
    phone = _unique_phone("e2e-002")
    page.goto(f"{config.FRONTEND_URL}/")

    # Step 1
    # Note: name "<" length is 1, which the client-side rule (>=2) would reject.
    # The contract says client must pass on this kind of name where backend rejects.
    # We use "<>" (2 chars) so client passes but backend rejects by special-char rule.
    page.locator(sel("landing.input.name")).fill("<>")
    page.locator(sel("landing.input.phone")).fill(phone)
    page.locator(sel("landing.select.preferred_time")).select_option("any")
    submit = page.locator(sel("landing.submit_button"))
    expect(submit).to_be_enabled()

    # Step 2 + 3
    initial_url = page.url
    with page.expect_response(re.compile(r".*/api/requests")) as resp_info:
        submit.click()
    response = resp_info.value
    actual_status = response.status
    # Capture body BEFORE any assertion (response body becomes unavailable after navigation)
    try:
        actual_body = response.text()
    except Exception:
        actual_body = "<body unavailable>"
    assert actual_status == 400, f"Expected 400 from backend on invalid name, got {actual_status}: {actual_body}"

    # URL should not change
    assert page.url == initial_url

    # Inline error under name field
    expect(page.locator(sel("landing.error.name"))).not_to_have_text("")
    # Other field values preserved
    expect(page.locator(sel("landing.input.phone"))).to_have_value(phone)
    expect(page.locator(sel("landing.select.preferred_time"))).to_have_value("any")


# ====================================================================
# TC-US-E2E-003: rate-limit on duplicate submission
# ====================================================================
@pytest.mark.JTPZ_40
@pytest.mark.ui
@pytest.mark.e2e
@pytest.mark.negative
@pytest.mark.serial
@pytest.mark.TC_US_E2E_003
@pytest.mark.xfail(
    reason="BUG: DISC-API-014 (см. ERRORS_DISCREPANCIES_API.md) — rate-limit не реализован в backend; повторный POST возвращает 200 вместо 429.",
    strict=False,
)
def test_tc_us_e2e_003_rate_limit(page: Page, config, sel, test_data):
    """TC-US-E2E-003: same data submitted twice within 60s → second attempt receives 429."""
    td = test_data["JTPZ-40"]
    name = "Пётр Петров"
    phone = _unique_phone("e2e-003")

    page.goto(f"{config.FRONTEND_URL}/")

    # First submission
    page.locator(sel("landing.input.name")).fill(name)
    page.locator(sel("landing.input.phone")).fill(phone)
    page.locator(sel("landing.select.preferred_time")).select_option("tomorrow")
    submit = page.locator(sel("landing.submit_button"))
    expect(submit).to_be_enabled()

    with page.expect_response(re.compile(r".*/api/requests")) as resp_info:
        submit.click()
    first_response = resp_info.value
    try:
        first_body = first_response.text()
    except Exception:
        first_body = "<body unavailable>"
    assert first_response.status in (200, 201), f"First request expected 200/201, got {first_response.status}: {first_body}"

    # Redirect to /success
    page.wait_for_url(re.compile(r".*/success$"))
    expect(page).to_have_url(re.compile(r".*/success$"))

    # Click "Заказать ещё"
    page.locator(sel("success.order_again_button")).click()
    page.wait_for_url(re.compile(r"^https?://[^/]+/$"))

    # Second submission with the same data
    page.locator(sel("landing.input.name")).fill(name)
    page.locator(sel("landing.input.phone")).fill(phone)
    page.locator(sel("landing.select.preferred_time")).select_option("tomorrow")
    submit = page.locator(sel("landing.submit_button"))
    expect(submit).to_be_enabled()

    initial_url = page.url
    with page.expect_response(re.compile(r".*/api/requests")) as resp_info:
        submit.click()
    second_response = resp_info.value
    actual_status = second_response.status
    try:
        second_body = second_response.text()
    except Exception:
        second_body = "<body unavailable>"
    assert actual_status == 429, f"Second request expected 429, got {actual_status}: {second_body}"
    assert page.url == initial_url, f"URL should not change on 429, got {page.url}"

    expect(page.locator(sel("landing.error.rate_limit"))).to_have_text(td["expected_rate_limit_text"])
