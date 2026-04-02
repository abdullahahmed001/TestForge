from __future__ import annotations

from framework.pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    def login(self, username: str, password: str) -> None:
        self.locator(self.USERNAME).fill(username)
        self.locator(self.PASSWORD).fill(password)
        self.locator(self.LOGIN_BUTTON).click()

    def get_error_text(self) -> str:
        return self.locator(self.ERROR_MESSAGE).inner_text()

