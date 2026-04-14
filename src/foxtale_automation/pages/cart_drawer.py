from __future__ import annotations

import re

from playwright.sync_api import Locator, expect

from foxtale_automation.pages.base_page import BasePage


class CartDrawer(BasePage):
    @property
    def root(self) -> Locator:
        selectors = [
            "[role='dialog']",
            "[class*='cart']",
            "[data-testid='cart-drawer']",
            "a[href='/cart']",
        ]
        for selector in selectors:
            locator = self.page.locator(selector).first
            try:
                if locator.is_visible(timeout=1500):
                    return locator
            except Exception:
                continue
        return self.page.locator("body")

    def assert_cart_feedback(self) -> None:
        body = self.page.locator("body")
        expect(body).to_contain_text(re.compile("cart", re.IGNORECASE))
