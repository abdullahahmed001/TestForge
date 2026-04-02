from __future__ import annotations

from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from framework.config import get_settings


class BrowserManager:
    def __init__(self):
        self.settings = get_settings()
        self.playwright: Playwright | None = None
        self.browser: Browser | None = None
        self.context: BrowserContext | None = None
        self.page: Page | None = None

    def start(self) -> Page:
        self.playwright = sync_playwright().start()
        browser_launcher = getattr(self.playwright, self.settings.browser)
        self.browser = browser_launcher.launch(headless=self.settings.headless)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.page.set_default_timeout(self.settings.timeout_seconds * 1000)
        return self.page

    def stop(self) -> None:
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

