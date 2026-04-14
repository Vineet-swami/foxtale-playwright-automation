from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from foxtale_automation.config import settings
from foxtale_automation.fixtures import ensure_auth_directory


def main() -> None:
    auth_dir = ensure_auth_directory()
    output_path = settings.auth_state_file

    print(f"Opening Chrome for manual login at {settings.base_url}")
    print("Finish the Foxtale login flow in the opened browser window, then press Enter here to save the session.")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=settings.browser_channel, headless=False, slow_mo=150)
        context = browser.new_context(viewport={"width": settings.viewport_width, "height": settings.viewport_height})
        page = context.new_page()
        page.goto(settings.base_url, wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")
        input("Press Enter after login is complete...")
        context.storage_state(path=str(output_path))
        print(f"Saved authenticated session to {output_path}")
        browser.close()


if __name__ == "__main__":
    main()
