"""Root conftest — shared fixtures for all UI tests (Playwright)."""
import json
import logging
import os
from pathlib import Path

import pytest
import yaml

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent / ".env", override=False)
except ImportError:
    pass

from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page


ROOT = Path(__file__).parent
CONFIG_PATH = ROOT / "config.yaml"
TEST_DATA_PATH = ROOT / "test_data.yaml"
SELECTORS_PATH = ROOT / "SELECTORS.json"


class TestConfig:
    """Lightweight container for runtime config."""

    def __init__(self, data: dict):
        self._data = data
        self.BASE_URL = os.environ.get("BASE_URL", data.get("base_url", "http://localhost:5000"))
        self.FRONTEND_URL = os.environ.get("FRONTEND_URL", data.get("frontend_url", self.BASE_URL))
        self.base_url = self.BASE_URL  # alias
        self.frontend_url = self.FRONTEND_URL  # alias
        self.timeout = int(os.environ.get("UI_TIMEOUT", data.get("timeout", 30000)))
        self.viewport_desktop = data.get("viewport", {}).get("desktop", {"width": 1280, "height": 800})
        self.viewport_mobile = data.get("viewport", {}).get("mobile", {"width": 375, "height": 812})
        env_headless = os.environ.get("HEADLESS", "").lower()
        if env_headless in ("true", "1", "yes"):
            self.headless = True
        elif env_headless in ("false", "0", "no"):
            self.headless = False
        else:
            self.headless = bool(data.get("headless", True))

    def __getitem__(self, key):
        if key == "base_url":
            return self.BASE_URL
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
def selectors() -> dict:
    """Load SELECTORS.json once per session."""
    with open(SELECTORS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="session")
def logger():
    log = logging.getLogger("ui-tests")
    if not log.handlers:
        h = logging.StreamHandler()
        h.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
        log.addHandler(h)
    log.setLevel(logging.INFO)
    return log


# ===== JTPZ-40: Playwright browser fixtures =====

@pytest.fixture(scope="session")
def playwright_instance():
    """Session-scoped Playwright instance."""
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance, config) -> Browser:
    """Session-scoped Chromium browser."""
    br = playwright_instance.chromium.launch(headless=config.headless)
    yield br
    br.close()


@pytest.fixture
def browser_context(browser, config) -> BrowserContext:
    """Function-scoped browser context with default desktop viewport."""
    context = browser.new_context(
        viewport=config.viewport_desktop,
        ignore_https_errors=True,
    )
    yield context
    context.close()


@pytest.fixture
def page(browser_context) -> Page:
    """Function-scoped Page on default desktop viewport."""
    pg = browser_context.new_page()
    yield pg


def get_selector(selectors: dict, key: str) -> str:
    """Lookup selector by 'page.element' key (e.g. 'landing.input.name').

    Supports dotted element names like 'input.name' or 'error.phone'.
    """
    parts = key.split(".", 1)
    if len(parts) != 2:
        raise KeyError(f"Selector key must be 'page.element', got: {key!r}")
    page_name, element_key = parts
    pages = selectors.get("pages", {})
    if page_name not in pages:
        raise KeyError(f"Page '{page_name}' not found in SELECTORS.json")
    elements = pages[page_name].get("elements", {})
    if element_key not in elements:
        raise KeyError(f"Element '{element_key}' not found on page '{page_name}' in SELECTORS.json")
    sel = elements[element_key].get("selector")
    if not sel:
        raise KeyError(f"Selector value missing for '{key}' in SELECTORS.json")
    return sel


@pytest.fixture
def sel(selectors):
    """Convenience: callable wrapper returning selector by 'page.element' key."""
    def _lookup(key: str) -> str:
        return get_selector(selectors, key)
    return _lookup


# ===== JTPZ-40: API mocks via Playwright route() =====

class MockApi:
    """Helper to register Playwright route() handlers for stubbing API responses."""

    @staticmethod
    def mock_response(page: Page, url_pattern: str, method: str = "POST", status: int = 200,
                       body: dict | str = None, content_type: str = "application/json",
                       capture: list | None = None) -> None:
        """Register a route stub returning a JSON or text body.

        If capture is a list, captures the request dict (url, method, headers, post_data_json) into it.
        """
        def handler(route, request):
            if request.method.upper() != method.upper():
                route.continue_()
                return
            if capture is not None:
                try:
                    post_json = request.post_data_json
                except Exception:
                    post_json = None
                capture.append({
                    "url": request.url,
                    "method": request.method,
                    "headers": dict(request.headers),
                    "post_data": request.post_data,
                    "post_data_json": post_json,
                })
            if isinstance(body, (dict, list)):
                payload = json.dumps(body, ensure_ascii=False)
            else:
                payload = body or ""
            route.fulfill(
                status=status,
                content_type=content_type,
                body=payload,
            )

        page.route(url_pattern, handler)

    @staticmethod
    def mock_abort(page: Page, url_pattern: str, error_code: str = "failed") -> None:
        """Register a route that aborts the network request (simulates fetch reject)."""
        def handler(route, request):
            route.abort(error_code)
        page.route(url_pattern, handler)


@pytest.fixture
def mock_api():
    return MockApi
