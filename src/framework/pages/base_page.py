from __future__ import annotations

from playwright.sync_api import Locator, Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def visit(self, url: str) -> None:
        self.page.goto(url)

    def locator(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def title(self) -> str:
        return self.page.title()

