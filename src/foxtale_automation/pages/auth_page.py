from __future__ import annotations

from playwright.sync_api import expect

from foxtale_automation.config import settings
from foxtale_automation.constants import ACCOUNT_URL_CANDIDATES
from foxtale_automation.pages.base_page import BasePage


class AuthPage(BasePage):
    def open_login_entrypoint(self) -> None:
        for path in [settings.auth_account_path, settings.auth_login_path, *ACCOUNT_URL_CANDIDATES]:
            self.goto(path)
            if self.is_login_or_account_surface_visible():
                return
        raise AssertionError("Could not find a visible login or account surface using known account URLs.")

    def is_login_or_account_surface_visible(self) -> bool:
        candidates = [
            self.page.get_by_text("Login", exact=False).first,
            self.page.get_by_text("Sign in", exact=False).first,
            self.page.get_by_text("My Account", exact=False).first,
            self.page.get_by_text("Account", exact=False).first,
            self.page.locator("input[type='tel']").first,
            self.page.locator("input[type='email']").first,
        ]
        for locator in candidates:
            try:
                if locator.is_visible(timeout=1000):
                    return True
            except Exception:
                continue
        return False

    def assert_guest_is_prompted_for_auth(self) -> None:
        assert self.is_login_or_account_surface_visible(), "Guest user did not reach a visible auth surface."

    def assert_authenticated_surface(self) -> None:
        account_indicators = [
            self.page.get_by_text("My Account", exact=False).first,
            self.page.get_by_text("Orders", exact=False).first,
            self.page.get_by_text("Logout", exact=False).first,
            self.page.get_by_text("Log out", exact=False).first,
        ]
        for locator in account_indicators:
            try:
                expect(locator).to_be_visible(timeout=5000)
                return
            except Exception:
                continue
        raise AssertionError("Saved auth session did not expose an authenticated account surface.")
