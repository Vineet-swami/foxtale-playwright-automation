from __future__ import annotations

from pathlib import Path

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from foxtale_automation.config import settings


def _browser_launch_args() -> dict:
    return {
        "channel": settings.browser_channel,
        "headless": settings.headless,
        "slow_mo": settings.slow_mo,
    }


@pytest.fixture(scope="session")
def playwright_instance() -> Playwright:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Browser:
    browser = playwright_instance.chromium.launch(**_browser_launch_args())
    yield browser
    browser.close()


@pytest.fixture()
def context(browser: Browser) -> BrowserContext:
    context = browser.new_context(viewport={"width": settings.viewport_width, "height": settings.viewport_height})
    yield context
    context.close()


@pytest.fixture()
def page(context: BrowserContext) -> Page:
    page = context.new_page()
    yield page


@pytest.fixture()
def authenticated_context(browser: Browser) -> BrowserContext:
    auth_state = settings.auth_state_file
    if not auth_state.exists():
        pytest.skip(
            f"Auth state not found at {auth_state}. Run `python scripts/bootstrap_auth_state.py` after logging in."
        )
    context = browser.new_context(
        storage_state=str(auth_state),
        viewport={"width": settings.viewport_width, "height": settings.viewport_height},
    )
    yield context
    context.close()


@pytest.fixture()
def authenticated_page(authenticated_context: BrowserContext) -> Page:
    page = authenticated_context.new_page()
    yield page


def ensure_auth_directory() -> Path:
    auth_dir = settings.auth_state_file.parent
    auth_dir.mkdir(parents=True, exist_ok=True)
    return auth_dir

