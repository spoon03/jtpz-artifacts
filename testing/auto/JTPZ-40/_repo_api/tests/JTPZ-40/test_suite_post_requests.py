"""
JTPZ-40 — POST /api/requests (CallMeBack public endpoint).

Test cases generated from
testing/scenarios/JTPZ-40/TASK-JTPZ-40-02-SC-API.json (31 TC).

All expectedResults verified against the contract (api_callmeback.yaml +
JTPZ_TECHNICAL_REQUIREMENTS.md), NOT against the current SUT implementation —
real discrepancies must be observed as test failures and recorded.
"""
import re
import sys
import time
from pathlib import Path

import pytest
import requests

# Make root-level helpers.py importable
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from helpers import (
    count_requests_by,
    delete_request_by_id,
    delete_requests_by_phone,
    select_request_by_id,
    unique_comment,
    unique_phone,
)


ENDPOINT = "/api/requests"
ISO_PLUS3_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+03:00$")


# ---------- Positive ----------

@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.smoke
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49); DISC-API-009 — created_at absent in response (Jira: JTPZ-50)", strict=False)
def test_tc_jtpz_40_be_001_create_minimal_body(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-001: successful creation with minimal valid body (no comment)."""
    phone = unique_phone()
    payload = {"name": "Иван", "phone": phone, "preferred_time": "within_hour"}
    r = api_client.post_api(ENDPOINT, json=payload)

    # Step 1 expectations
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    assert r.headers.get("Content-Type", "").lower() == "application/json; charset=utf-8"
    body = r.json()
    assert isinstance(body.get("id"), int)
    assert body.get("status") == "accepted"
    assert "created_at" in body
    assert ISO_PLUS3_RE.match(body["created_at"]), f"created_at format mismatch: {body.get('created_at')}"

    rid = body["id"]
    cleanup_ids.append(rid)

    # Step 2: verify DB row
    row = select_request_by_id(rid)
    assert row is not None
    assert row["name"] == "Иван"
    assert row["phone"] == phone
    assert row["preferred_time"] == "within_hour"
    assert row["comment"] == ""
    assert row["status"] == "new"
    assert row["created_at"]


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49); DISC-API-009 — created_at absent (Jira: JTPZ-50)", strict=False)
def test_tc_jtpz_40_be_002_create_full_body(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-002: successful creation with full body (incl. comment)."""
    phone = unique_phone()
    payload = {
        "name": "Иван Иванов",
        "phone": phone,
        "preferred_time": "today_until_18",
        "comment": "Удобно после 18:00",
    }
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    body = r.json()
    assert isinstance(body["id"], int)
    assert body["status"] == "accepted"
    assert ISO_PLUS3_RE.match(body["created_at"]), f"bad created_at: {body['created_at']}"

    rid = body["id"]
    cleanup_ids.append(rid)
    row = select_request_by_id(rid)
    assert row["comment"] == "Удобно после 18:00"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
@pytest.mark.parametrize(
    "preferred_time",
    ["within_hour", "today_until_18", "tomorrow", "any"],
    ids=["within_hour", "today_until_18", "tomorrow", "any"],
)
def test_tc_jtpz_40_be_003_all_preferred_time_values(api_client, cleanup_ids, preferred_time):
    """TC-JTPZ-40-BE-003: all valid preferred_time values are accepted."""
    payload = {
        "name": "Иван",
        "phone": unique_phone(),
        "preferred_time": preferred_time,
        "comment": unique_comment(),
    }
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"preferred_time={preferred_time}: expected 201, got {r.status_code}; body={r.text}"
    cleanup_ids.append(r.json()["id"])


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_004_name_min_boundary(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-004: name length = 2 (minimum boundary) → 201."""
    payload = {"name": "Ян", "phone": unique_phone(), "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    body = r.json()
    assert isinstance(body["id"], int)
    assert body["status"] == "accepted"
    cleanup_ids.append(body["id"])


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_005_name_max_boundary(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-005: name length = 50 (maximum boundary) → 201."""
    payload = {"name": "A" * 50, "phone": unique_phone(), "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    cleanup_ids.append(r.json()["id"])


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.xfail(reason="BUG: DISC-API-008 — 200 instead of 201 (Jira: JTPZ-49); DISC-API-011 — name not trimmed before save (Jira: JTPZ-52)", strict=False)
def test_tc_jtpz_40_be_006_name_trimmed(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-006: name is trimmed before save."""
    payload = {"name": "  Пётр  ", "phone": unique_phone(), "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    rid = r.json()["id"]
    cleanup_ids.append(rid)
    row = select_request_by_id(rid)
    assert row["name"] == "Пётр", f"Expected trimmed name 'Пётр', got '{row['name']}'"


# ---------- Negative — name ----------

@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
def test_tc_jtpz_40_be_007_missing_name(api_client):
    """TC-JTPZ-40-BE-007: missing 'name' → 400 validation_failed."""
    phone = unique_phone()
    payload = {"phone": phone, "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    body = r.json()
    assert body.get("error") == "validation_failed"
    assert "fields" in body and "name" in body["fields"]
    # Verify no record was created
    assert count_requests_by(phone=phone, preferred_time="any") == 0


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.boundary
def test_tc_jtpz_40_be_008_name_too_short(api_client):
    """TC-JTPZ-40-BE-008: name shorter than 2 chars → 400."""
    payload = {"name": "A", "phone": unique_phone(), "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    body = r.json()
    assert body.get("error") == "validation_failed"
    assert "name" in body.get("fields", {})


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.boundary
def test_tc_jtpz_40_be_009_name_too_long(api_client):
    """TC-JTPZ-40-BE-009: name longer than 50 chars → 400."""
    payload = {"name": "A" * 51, "phone": unique_phone(), "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    assert "name" in r.json().get("fields", {})


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-011 — SUT does not trim name; spaces-only string accepted as valid (Jira: JTPZ-52)", strict=False)
def test_tc_jtpz_40_be_010_name_spaces_only(api_client):
    """TC-JTPZ-40-BE-010: name with only spaces → trim → < 2 → 400."""
    payload = {"name": "   ", "phone": unique_phone(), "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    assert "name" in r.json().get("fields", {})


# ---------- Negative — phone ----------

@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
def test_tc_jtpz_40_be_011_missing_phone(api_client):
    """TC-JTPZ-40-BE-011: missing 'phone' → 400."""
    payload = {"name": "Иван", "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    body = r.json()
    assert body.get("error") == "validation_failed"
    assert "phone" in body.get("fields", {})


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-012 — SUT does not validate phone format ^\\+7\\d{10}$ (Jira: JTPZ-53)", strict=False)
def test_tc_jtpz_40_be_012_phone_too_short(api_client):
    """TC-JTPZ-40-BE-012: phone too short (+7900123) → 400 invalid format."""
    payload = {"name": "Иван", "phone": "+7900123", "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400 for short phone, got {r.status_code}; body={r.text}"
    fields = r.json().get("fields", {})
    assert "phone" in fields
    assert fields["phone"] == "invalid format"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.xfail(reason="BUG: DISC-API-012 — SUT does not validate phone format (Jira: JTPZ-53)", strict=False)
def test_tc_jtpz_40_be_013_phone_with_spaces(api_client):
    """TC-JTPZ-40-BE-013: phone with spaces, no +7 → 400 invalid format."""
    payload = {"name": "Иван", "phone": "8 900 123 45 67", "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400 for unformatted phone, got {r.status_code}; body={r.text}"
    fields = r.json().get("fields", {})
    assert fields.get("phone") == "invalid format"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-012 — SUT does not validate phone format (Jira: JTPZ-53)", strict=False)
def test_tc_jtpz_40_be_014_phone_too_long(api_client):
    """TC-JTPZ-40-BE-014: phone longer than 12 chars (+790012345678) → 400."""
    payload = {"name": "Иван", "phone": "+790012345678", "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400 for long phone, got {r.status_code}; body={r.text}"
    fields = r.json().get("fields", {})
    assert fields.get("phone") == "invalid format"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_015_phone_normalized_in_db(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-015: valid phone +79001234567 saved in DB in normalized form."""
    phone = "+79001234567"
    payload = {"name": "Иван", "phone": phone, "preferred_time": "any", "comment": unique_comment()}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    rid = r.json()["id"]
    cleanup_ids.append(rid)
    row = select_request_by_id(rid)
    assert row["phone"] == "+79001234567"


# ---------- Negative — preferred_time ----------

@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
def test_tc_jtpz_40_be_016_missing_preferred_time(api_client):
    """TC-JTPZ-40-BE-016: missing preferred_time → 400."""
    payload = {"name": "Иван", "phone": unique_phone()}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    assert "preferred_time" in r.json().get("fields", {})


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
def test_tc_jtpz_40_be_017_preferred_time_out_of_enum(api_client):
    """TC-JTPZ-40-BE-017: preferred_time='next_week' (not in enum) → 400."""
    payload = {"name": "Иван", "phone": unique_phone(), "preferred_time": "next_week"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    assert "preferred_time" in r.json().get("fields", {})


# ---------- comment ----------

@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_018_comment_missing_saved_as_empty(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-018: missing comment → 201, in DB comment=''."""
    payload = {"name": "Иван", "phone": unique_phone(), "preferred_time": "any"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    rid = r.json()["id"]
    cleanup_ids.append(rid)
    row = select_request_by_id(rid)
    assert row["comment"] == ""


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-016 — SUT rejects comment=null with 400 (must be string); per OpenAPI nullable:true must be accepted (Jira: JTPZ-57)", strict=False)
def test_tc_jtpz_40_be_018b_comment_null_saved_as_empty(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-018b: comment=null → 201, in DB comment=''."""
    payload = {"name": "Иван", "phone": unique_phone(), "preferred_time": "any", "comment": None}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    rid = r.json()["id"]
    cleanup_ids.append(rid)
    row = select_request_by_id(rid)
    assert row["comment"] == ""


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_019_comment_500_chars_ok(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-019: comment of exactly 500 chars → 201."""
    payload = {
        "name": "Иван",
        "phone": unique_phone(),
        "preferred_time": "any",
        "comment": "*" * 500,
    }
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    cleanup_ids.append(r.json()["id"])


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.boundary
@pytest.mark.xfail(reason="BUG: DISC-API-013 — SUT does not enforce 500-char comment limit (accepts up to 10000) (Jira: JTPZ-54)", strict=False)
def test_tc_jtpz_40_be_020_comment_501_chars_400(api_client):
    """TC-JTPZ-40-BE-020: comment longer than 500 chars → 400."""
    payload = {
        "name": "Иван",
        "phone": unique_phone(),
        "preferred_time": "any",
        "comment": "*" * 501,
    }
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    assert "comment" in r.json().get("fields", {})


# ---------- Rate limit ----------

@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.smoke
@pytest.mark.serial
@pytest.mark.xfail(reason="BUG: DISC-API-014 — SUT does not implement rate-limit (Jira: JTPZ-55); DISC-API-008 — 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_021_rate_limit_immediate_duplicate(api_client):
    """TC-JTPZ-40-BE-021: same body within 60 sec → 429 rate_limited."""
    phone = unique_phone()
    body = {"name": "Иван", "phone": phone, "preferred_time": "any", "comment": "тест"}
    try:
        r1 = api_client.post_api(ENDPOINT, json=body)
        assert r1.status_code == 201, f"First request must succeed; got {r1.status_code}"
        id1 = r1.json()["id"]

        r2 = api_client.post_api(ENDPOINT, json=body)
        assert r2.status_code == 429, f"Expected 429 on duplicate, got {r2.status_code}; body={r2.text}"
        assert r2.json().get("error") == "rate_limited"

        # Only one DB record
        assert count_requests_by(phone=phone) == 1
    finally:
        delete_requests_by_phone(phone)


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.serial
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49); rate-limit window not enforced either — DISC-API-014 (Jira: JTPZ-55)", strict=False)
def test_tc_jtpz_40_be_022_rate_limit_after_window_succeeds(api_client):
    """TC-JTPZ-40-BE-022: after 60 sec, same body succeeds again (201)."""
    phone = unique_phone()
    body = {"name": "Иван", "phone": phone, "preferred_time": "any", "comment": "rl-test"}
    try:
        r1 = api_client.post_api(ENDPOINT, json=body)
        assert r1.status_code == 201, f"First request failed: {r1.status_code} {r1.text}"
        id1 = r1.json()["id"]
        # Wait 65 sec to exit rate-limit window
        time.sleep(65)
        r2 = api_client.post_api(ENDPOINT, json=body)
        assert r2.status_code == 201, f"After-window request failed: {r2.status_code} {r2.text}"
        id2 = r2.json()["id"]
        assert id2 != id1
    finally:
        delete_requests_by_phone(phone)


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.serial
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_023_rate_limit_different_comment_not_blocked(api_client):
    """TC-JTPZ-40-BE-023: same name+phone+preferred_time but different comment → 201."""
    phone = unique_phone()
    body1 = {"name": "Иван", "phone": phone, "preferred_time": "any", "comment": "first"}
    body2 = {"name": "Иван", "phone": phone, "preferred_time": "any", "comment": "second"}
    try:
        r1 = api_client.post_api(ENDPOINT, json=body1)
        assert r1.status_code == 201, f"First failed: {r1.status_code} {r1.text}"
        r2 = api_client.post_api(ENDPOINT, json=body2)
        assert r2.status_code == 201, f"Second (diff comment) must not be blocked; got {r2.status_code}"
        assert r2.json()["id"] != r1.json()["id"]
    finally:
        delete_requests_by_phone(phone)


# ---------- Headers / content-type ----------

@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.xfail(reason="BUG: DISC-API-008 — 200 instead of 201 (Jira: JTPZ-49); DISC-API-010 — Content-Type lacks charset=utf-8 (Jira: JTPZ-51)", strict=False)
def test_tc_jtpz_40_be_024_content_type_on_success(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-024: response Content-Type: application/json; charset=utf-8 on success."""
    payload = {"name": "Иван", "phone": unique_phone(), "preferred_time": "any", "comment": unique_comment("hdr")}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    cleanup_ids.append(r.json()["id"])
    ct = r.headers.get("Content-Type", "").lower()
    assert ct == "application/json; charset=utf-8", f"Content-Type mismatch: {ct}"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.negative
@pytest.mark.xfail(reason="BUG: DISC-API-010 — Content-Type lacks charset=utf-8 (Jira: JTPZ-51)", strict=False)
def test_tc_jtpz_40_be_025_content_type_on_validation_error(api_client):
    """TC-JTPZ-40-BE-025: response Content-Type: application/json; charset=utf-8 on 400."""
    payload = {"name": "X", "phone": "bad", "preferred_time": "none"}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}; body={r.text}"
    ct = r.headers.get("Content-Type", "").lower()
    assert ct == "application/json; charset=utf-8", f"Content-Type mismatch: {ct}"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.xfail(reason="BUG: DISC-API-008 — 200 instead of 201 (Jira: JTPZ-49); DISC-API-009 — created_at absent in response (Jira: JTPZ-50)", strict=False)
def test_tc_jtpz_40_be_026_created_at_iso_format(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-026: created_at must match YYYY-MM-DDTHH:MM:SS+03:00."""
    payload = {"name": "Иван", "phone": unique_phone(), "preferred_time": "any", "comment": unique_comment("ts")}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    rid = r.json()["id"]
    cleanup_ids.append(rid)
    ts = r.json().get("created_at")
    assert ts and ISO_PLUS3_RE.match(ts), f"created_at format mismatch: {ts!r}"


# ---------- Security ----------

@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.security
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_027_public_endpoint_no_auth(cleanup_ids):
    """TC-JTPZ-40-BE-027: no Basic Auth / no cookies → 201, no Set-Cookie."""
    # Use fresh session without any auth/cookies
    url = "http://localhost:5000/api/requests"  # noqa — preflight only; replaced below
    import os
    base = os.environ.get("API_BASE_URL", "http://localhost:5000")
    fresh = requests.Session()
    r = fresh.post(
        base + "/api/requests",
        json={"name": "Иван", "phone": unique_phone(), "preferred_time": "any", "comment": unique_comment("noauth")},
        timeout=30,
    )
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    cleanup_ids.append(r.json()["id"])
    assert r.status_code != 401
    # No Set-Cookie with session token (no Set-Cookie at all is fine)
    set_cookie = r.headers.get("Set-Cookie", "")
    assert "session" not in set_cookie.lower(), f"Unexpected session cookie: {set_cookie}"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.security
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_028_sql_injection_safe(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-028: SQL payload in name is saved as literal, table not dropped."""
    payload_name = "a'); DROP TABLE call_requests;--"
    payload = {
        "name": payload_name,
        "phone": unique_phone(),
        "preferred_time": "any",
        "comment": "sqli",
    }
    r = api_client.post_api(ENDPOINT, json=payload)
    # Either 201 (length ≤ 50) or 400 (length > 50). For this payload (33 chars) → 201 expected.
    assert r.status_code in (201, 400), f"Unexpected: {r.status_code}; body={r.text}"

    # Table must still exist
    assert count_requests_by() >= 0  # If this raises -> table dropped

    if r.status_code == 201:
        rid = r.json()["id"]
        cleanup_ids.append(rid)
        row = select_request_by_id(rid)
        assert row["name"] == payload_name, f"Name not stored as literal; got: {row['name']!r}"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.xfail(reason="BUG: DISC-API-008 — 200 instead of 201 (Jira: JTPZ-49); DISC-API-015 — response time > 500 ms (handler uses sleep(1.5)) (Jira: JTPZ-56)", strict=False)
def test_tc_jtpz_40_be_029_response_time_under_500ms(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-029: full response time < 500 ms."""
    payload = {"name": "Иван", "phone": unique_phone(), "preferred_time": "any", "comment": unique_comment("perf")}
    t0 = time.perf_counter()
    r = api_client.post_api(ENDPOINT, json=payload)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    cleanup_ids.append(r.json()["id"])
    assert elapsed_ms < 500, f"Response time {elapsed_ms:.1f} ms exceeds 500 ms threshold"


@pytest.mark.JTPZ_40
@pytest.mark.api
@pytest.mark.positive
@pytest.mark.xfail(reason="BUG: DISC-API-008 — SUT returns 200 instead of 201 (Jira: JTPZ-49)", strict=False)
def test_tc_jtpz_40_be_030_db_status_new(api_client, cleanup_ids):
    """TC-JTPZ-40-BE-030: created row has status = 'new'."""
    payload = {"name": "Иван", "phone": unique_phone(), "preferred_time": "any", "comment": unique_comment("status")}
    r = api_client.post_api(ENDPOINT, json=payload)
    assert r.status_code == 201, f"Expected 201, got {r.status_code}; body={r.text}"
    rid = r.json()["id"]
    cleanup_ids.append(rid)
    row = select_request_by_id(rid)
    assert row["status"] == "new"
