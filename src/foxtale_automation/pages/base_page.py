from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

from foxtale_automation.config import settings
from foxtale_automation.utils.waits import wait_for_page_ready


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.page.set_default_timeout(settings.default_timeout_ms)
        self.page.set_default_navigation_timeout(settings.navigation_timeout_ms)

    def goto(self, path: str = "/") -> None:
        self.page.goto(f"{settings.base_url.rstrip('/')}{path}", wait_until="domcontentloaded")
        wait_for_page_ready(self.page)

    def click_and_wait(self, locator: Locator) -> None:
        with self.page.expect_navigation(wait_until="domcontentloaded"):
            locator.click()
        wait_for_page_ready(self.page)

    def assert_url_contains(self, expected: str) -> None:
        assert expected in self.page.url, f"Expected '{expected}' in current URL: {self.page.url}"

    def dismiss_overlays(self) -> None:
        candidates = [
            self.page.get_by_role("button", name="Close"),
            self.page.get_by_role("button", name="close"),
            self.page.locator("[aria-label='Close']").first,
            self.page.locator("[data-testid='close']").first,
        ]
        for candidate in candidates:
            try:
                if candidate.is_visible(timeout=1000):
                    candidate.click()
            except Exception:
                continue
