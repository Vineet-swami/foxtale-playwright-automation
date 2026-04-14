from __future__ import annotations

from playwright.sync_api import expect

from foxtale_automation.pages.base_page import BasePage


class CollectionPage(BasePage):
    def assert_loaded(self) -> None:
        expect(self.page.locator("a[href*='/products/']").first).to_be_visible()

    def open_first_product(self) -> None:
        product_card = self.page.locator("a[href*='/products/']").first
        expect(product_card).to_be_visible()
        self.click_and_wait(product_card)

