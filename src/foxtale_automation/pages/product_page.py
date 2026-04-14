from __future__ import annotations

from playwright.sync_api import expect

from foxtale_automation.pages.base_page import BasePage


class ProductPage(BasePage):
    def assert_loaded(self) -> None:
        expect(self.page.locator("main")).to_contain_text("₹")

    def add_to_cart(self) -> None:
        add_button = self.page.get_by_role("button", name="Add").first
        expect(add_button).to_be_visible()
        add_button.click()

