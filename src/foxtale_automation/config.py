from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR / ".env")


def _to_bool(value: str, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://foxtale.in")
    browser_channel: str = os.getenv("BROWSER_CHANNEL", "chrome")
    headless: bool = _to_bool(os.getenv("HEADLESS"), True)
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))
    viewport_width: int = int(os.getenv("VIEWPORT_WIDTH", "1440"))
    viewport_height: int = int(os.getenv("VIEWPORT_HEIGHT", "900"))
    default_timeout_ms: int = int(os.getenv("DEFAULT_TIMEOUT_MS", "15000"))
    navigation_timeout_ms: int = int(os.getenv("NAVIGATION_TIMEOUT_MS", "30000"))
    auth_state_path: str = os.getenv("AUTH_STATE_PATH", "auth/foxtale_user.json")
    auth_account_path: str = os.getenv("AUTH_ACCOUNT_PATH", "/account")
    auth_login_path: str = os.getenv("AUTH_LOGIN_PATH", "/account/login")

    @property
    def auth_state_file(self) -> Path:
        return ROOT_DIR / self.auth_state_path


settings = Settings()

