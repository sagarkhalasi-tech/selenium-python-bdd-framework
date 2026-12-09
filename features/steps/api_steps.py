"""API steps (requests) and UI-versus-API checks."""

from __future__ import annotations

from behave import given, then, when
from behave.runner import Context


@when("I call the health endpoint")
def health(context: Context) -> None:
    context.response = context.api.health()


@when("I list products")
def list_products(context: Context) -> None:
    context.response = context.api.list_products()


@when('I list products with search "{query}"')
def search_products(context: Context, query: str) -> None:
    context.response = context.api.list_products(query=query)


@when("I get product {product_id:d}")
def get_product(context: Context, product_id: int) -> None:
    context.response = context.api.get_product(product_id)


@when('I log in through the API as "{username:Text}" with password "{password:Text}"')
def api_login(context: Context, username: str, password: str) -> None:
    context.response = context.api.login(username, password)


@given('I am logged in through the API as "{username}"')
def api_logged_in(context: Context, username: str) -> None:
    response = context.api.login(username, "secret123")
    assert response.status_code == 200, response.text


@when("I create an order with items {items}")
def create_order(context: Context, items: str) -> None:
    ids = [int(i.strip()) for i in items.split(",")]
    context.response = context.api.create_order(ids)


@then("the response status should be {status:d}")
def check_status(context: Context, status: int) -> None:
    actual = context.response.status_code
    assert actual == status, f"Expected {status} but got {actual}: {context.response.text}"


@then('the JSON field "{field}" should be "{value}"')
def check_json_field(context: Context, field: str, value: str) -> None:
    assert str(context.response.json()[field]) == value


@then("the product count should be {count:d}")
def check_product_count(context: Context, count: int) -> None:
    body = context.response.json()
    assert body["count"] == count == len(body["products"]), body


@then("the order total should be {total:f}")
def check_order_total(context: Context, total: float) -> None:
    assert context.response.json()["total"] == total


@then('the price of "{name}" on the page matches the API price')
def ui_matches_api(context: Context, name: str) -> None:
    ui_price = context.pages.products.price_of(name)
    products = context.api.list_products(query=name).json()["products"]
    assert len(products) == 1, products
    assert products[0]["price"] == ui_price, f"UI {ui_price} vs API {products[0]['price']}"
