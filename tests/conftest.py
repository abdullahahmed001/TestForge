from __future__ import annotations

import pytest

from framework.api import ApiClient
from framework.config import get_settings
from framework.core import BrowserManager
from framework.utils import get_logger


logger = get_logger("test-framework")


def pytest_configure(config):
    config.addinivalue_line("markers", "api: API tests")
    config.addinivalue_line("markers", "ui: UI tests")
    config.addinivalue_line("markers", "smoke: Smoke tests")
    config.addinivalue_line("markers", "regression: Regression tests")


def pytest_runtest_setup(item):
    logger.info("Starting test: %s", item.name)


def pytest_runtest_teardown(item):
    logger.info("Finished test: %s", item.name)


@pytest.fixture(scope="session")
def settings():
    return get_settings()


@pytest.fixture(scope="session")
def api_client(settings):
    return ApiClient(settings.api_base_url)


@pytest.fixture
def browser_page():
    manager = BrowserManager()
    page = manager.start()
    yield page
    manager.stop()


