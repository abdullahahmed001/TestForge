from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel


ROOT_DIR = Path(__file__).resolve().parents[3]
load_dotenv(ROOT_DIR / ".env")


class Settings(BaseModel):
    base_url: str = "https://www.saucedemo.com"
    api_base_url: str = "https://jsonplaceholder.typicode.com"
    browser: str = "chromium"
    headless: bool = True
    timeout_seconds: int = 15


@lru_cache
def get_settings() -> Settings:
    import os

    return Settings(
        base_url=os.getenv("BASE_URL", "https://www.saucedemo.com"),
        api_base_url=os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com"),
        browser=os.getenv("BROWSER", "chromium"),
        headless=os.getenv("HEADLESS", "true").lower() == "true",
        timeout_seconds=int(os.getenv("TIMEOUT_SECONDS", "15")),
    )

