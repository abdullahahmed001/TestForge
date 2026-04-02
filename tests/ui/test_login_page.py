from __future__ import annotations

import pytest

from framework.pages import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_invalid_login_shows_error(browser_page, settings):
    login_page = LoginPage(browser_page)
    login_page.visit(settings.base_url)
    login_page.login("locked_out_user", "wrong-password")

    assert "Epic sadface" in login_page.get_error_text()

