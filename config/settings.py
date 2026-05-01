from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _is_true(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv(
        "APP_BASE_URL", "https://web-qa-wkyg.onrender.com/signup"
    )
    browser: str = os.getenv("BROWSER", "chrome").lower()
    headless: bool = _is_true(os.getenv("HEADLESS"), default=False)
    implicit_wait: int = int(os.getenv("IMPLICIT_WAIT", "5"))


settings = Settings()
