"""Quick check that the demo website works, without a browser."""

from __future__ import annotations

import sys

from demo_app.app import create_app


def main() -> int:
    client = create_app().test_client()
    checks = {
        "health": client.get("/api/health").status_code == 200,
        "login page": b"Login" in client.get("/login").data,
        "products need login": client.get("/products").status_code == 302,
        "api search": (client.get("/api/products?q=mouse").get_json() or {}).get("count") == 1,
        "api missing product": client.get("/api/products/999").status_code == 404,
    }
    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
