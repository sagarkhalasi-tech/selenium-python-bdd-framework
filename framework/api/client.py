"""Small typed wrapper around requests for the demo JSON API."""

from __future__ import annotations

from typing import Any

import requests

from framework.logger import get_logger

log = get_logger(__name__)


class ApiClient:
    def __init__(self, base_url: str, timeout: int = 10) -> None:
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.token: str | None = None

    def _request(self, method: str, path: str, **kwargs: Any) -> requests.Response:
        headers: dict[str, str] = kwargs.pop("headers", {})
        if self.token:
            headers.setdefault("Authorization", f"Bearer {self.token}")
        response = self.session.request(
            method, f"{self.base_url}{path}", headers=headers, timeout=self.timeout, **kwargs
        )
        log.info("API %s %s -> %s", method, path, response.status_code)
        return response

    def health(self) -> requests.Response:
        return self._request("GET", "/api/health")

    def list_products(self, query: str = "", category: str = "") -> requests.Response:
        return self._request("GET", "/api/products", params={"q": query, "category": category})

    def get_product(self, product_id: int) -> requests.Response:
        return self._request("GET", f"/api/products/{product_id}")

    def login(self, username: str, password: str) -> requests.Response:
        response = self._request(
            "POST", "/api/login", json={"username": username, "password": password}
        )
        if response.ok:
            self.token = response.json()["token"]
        return response

    def create_order(self, items: Any) -> requests.Response:
        return self._request("POST", "/api/orders", json={"items": items})
