"""Root conftest — shared fixtures for all API tests."""
import logging
import os
from pathlib import Path

import pytest
import requests
import yaml

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent / ".env", override=False)
except ImportError:
    pass


ROOT = Path(__file__).parent
CONFIG_PATH = ROOT / "config.yaml"
TEST_DATA_PATH = ROOT / "test_data.yaml"


class TestConfig:
    """Lightweight container for runtime config."""

    def __init__(self, data: dict):
        self._data = data
        self.base_url = os.environ.get("API_BASE_URL", data.get("base_url", "http://localhost:5000"))
        self.timeout = int(os.environ.get("API_TIMEOUT", data.get("timeout", 30)))
        self.retry_count = int(data.get("retry_count", 1))
        self.admin = data.get("admin", {})

    def __getitem__(self, key):
        if key == "base_url":
            return self.base_url
        return self._data[key]


@pytest.fixture(scope="session")
def config() -> TestConfig:
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    return TestConfig(data)


@pytest.fixture(scope="session")
def test_data() -> dict:
    with open(TEST_DATA_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


@pytest.fixture(scope="session")
def logger():
    log = logging.getLogger("api-tests")
    if not log.handlers:
        h = logging.StreamHandler()
        h.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
        log.addHandler(h)
    log.setLevel(logging.INFO)
    return log


@pytest.fixture(scope="session")
def api_client(config):
    """Session-scoped requests.Session with base_url helpers."""
    session = requests.Session()

    def _post(path: str, **kwargs):
        url = config.base_url + path if path.startswith("/") else path
        return session.post(url, timeout=config.timeout, **kwargs)

    def _get(path: str, **kwargs):
        url = config.base_url + path if path.startswith("/") else path
        return session.get(url, timeout=config.timeout, **kwargs)

    session.post_api = _post  # type: ignore[attr-defined]
    session.get_api = _get  # type: ignore[attr-defined]
    return session


# ===== JTPZ-40: CallMeBack-specific fixtures =====

@pytest.fixture
def cleanup_phones():
    """Track phones created in the test; cleanup after."""
    from helpers import delete_requests_by_phone
    phones: list[str] = []
    yield phones
    for ph in phones:
        try:
            delete_requests_by_phone(ph)
        except Exception:
            pass


@pytest.fixture
def cleanup_ids():
    """Track ids created in the test; cleanup after."""
    from helpers import delete_request_by_id
    ids: list[int] = []
    yield ids
    for rid in ids:
        try:
            delete_request_by_id(rid)
        except Exception:
            pass
