from __future__ import annotations

from typing import Any

import requests

from framework.config import get_settings


class ApiClient:
    def __init__(self, base_url: str | None = None):
        settings = get_settings()
        self.base_url = (base_url or settings.api_base_url).rstrip("/")
        self.session = requests.Session()

    def get(self, path: str, **kwargs: Any) -> requests.Response:
        return self.session.get(f"{self.base_url}/{path.lstrip('/')}", timeout=20, **kwargs)

    def post(self, path: str, **kwargs: Any) -> requests.Response:
        return self.session.post(f"{self.base_url}/{path.lstrip('/')}", timeout=20, **kwargs)

