"""In-memory data for the demo website."""

from __future__ import annotations

from typing import TypedDict


class Product(TypedDict):
    id: int
    name: str
    category: str
    price: float


PRODUCTS: list[Product] = [
    {"id": 1, "name": "Laptop Backpack", "category": "bags", "price": 49.99},
    {"id": 2, "name": "Travel Duffel Bag", "category": "bags", "price": 59.5},
    {"id": 3, "name": "Wireless Mouse", "category": "electronics", "price": 19.99},
    {"id": 4, "name": "Mechanical Keyboard", "category": "electronics", "price": 89.0},
    {"id": 5, "name": "USB-C Hub", "category": "electronics", "price": 34.25},
    {"id": 6, "name": "Steel Water Bottle", "category": "home", "price": 15.0},
    {"id": 7, "name": "Desk Lamp", "category": "home", "price": 27.8},
    {"id": 8, "name": "Notebook Pack", "category": "stationery", "price": 9.75},
]

# username -> (password, locked)
USERS: dict[str, tuple[str, bool]] = {
    "standard_user": ("secret123", False),
    "locked_user": ("secret123", True),
}

API_TOKEN_PREFIX = "token-"
