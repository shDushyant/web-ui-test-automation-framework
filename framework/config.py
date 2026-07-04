from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
APP_INDEX = ROOT_DIR / "app" / "index.html"


@dataclass(frozen=True)
class TestConfig:
    browser: str
    headless: bool
    base_url: str
    timeout_seconds: int


def load_config() -> TestConfig:
    browser = os.getenv("BROWSER", "chrome").lower()
    base_url = os.getenv("BASE_URL", APP_INDEX.as_uri())
    headless = os.getenv("HEADLESS", "true").lower() in {"1", "true", "yes"}
    timeout_seconds = int(os.getenv("TIMEOUT_SECONDS", "10"))
    return TestConfig(
        browser=browser,
        headless=headless,
        base_url=base_url,
        timeout_seconds=timeout_seconds,
    )

