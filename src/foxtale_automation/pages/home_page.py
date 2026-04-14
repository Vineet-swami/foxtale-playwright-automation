from __future__ import annotations

from playwright.sync_api import expect

from foxtale_automation.constants import HERO_CTA_LABELS
from foxtale_automation.pages.base_page import BasePage


class HomePage(BasePage):
    def open(self) -> None:
        self.goto("/")
        self.dismiss_overlays()

    def hero_cta(self, label: str):
        return self.page.get_by_role("link", name=label).first

    def open_hero_cta(self, label: str) -> None:
        self.click_and_wait(self.hero_cta(label))

    def assert_hero_ctas_present(self) -> None:
        for label in HERO_CTA_LABELS:
            expect(self.hero_cta(label)).to_be_visible()

    def open_primary_product(self) -> None:
        product_link = self.page.locator("a[href*='/products/']").first
        expect(product_link).to_be_visible()
        self.click_and_wait(product_link)

    def add_first_visible_product_to_cart(self) -> None:
        add_button = self.page.get_by_role("button", name="Add").first
        expect(add_button).to_be_visible()
        add_button.click()

