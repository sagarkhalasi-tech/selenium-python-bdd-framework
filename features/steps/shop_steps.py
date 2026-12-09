"""Steps for products, cart and checkout."""

from __future__ import annotations

from behave import given, then, when
from behave.runner import Context

FIELD_ERRORS = {"first", "last", "email", "zip"}


# ---------- products ----------
@when('I search for "{query:Text}"')
def search(context: Context, query: str) -> None:
    context.pages.products.search(query)


@when('I filter products by category "{category}"')
def filter_category(context: Context, category: str) -> None:
    context.pages.products.filter_by_category(category)


@then("I should see {count:d} products")
def see_count(context: Context, count: int) -> None:
    names = context.pages.products.product_names()
    assert len(names) == count, f"Expected {count} products but found {names}"
    assert context.pages.products.result_count_text() == f"{count} products found"


@then('the first product should be "{name}"')
def first_product(context: Context, name: str) -> None:
    assert context.pages.products.product_names()[0] == name


@then('I should see the message "{message}"')
def see_message(context: Context, message: str) -> None:
    assert context.pages.products.has_no_results_message()
    assert context.pages.products.text_of(context.pages.products.NO_RESULTS) == message


@then('the price of "{name}" should be {price:f}')
def price_of(context: Context, name: str, price: float) -> None:
    assert context.pages.products.price_of(name) == price


# ---------- cart ----------
@given("I add these products to the cart: {names}")
@when("I add these products to the cart: {names}")
def add_many(context: Context, names: str) -> None:
    for name in (n.strip() for n in names.split(",")):
        context.pages.products.add_to_cart(name)


@when('I add "{name}" to the cart')
def add_one(context: Context, name: str) -> None:
    context.pages.products.add_to_cart(name)


@given("I open the cart")
@when("I open the cart")
def open_cart(context: Context) -> None:
    context.pages.cart.open()


@when('I remove "{name}" from the cart')
def remove_item(context: Context, name: str) -> None:
    context.pages.cart.remove(name)


@then("the cart badge should show {count:d}")
def badge(context: Context, count: int) -> None:
    assert context.pages.products.cart_count() == count


@then("the cart should contain {count:d} items")
def cart_items(context: Context, count: int) -> None:
    items = context.pages.cart.item_names()
    assert len(items) == count, f"Expected {count} items but found {items}"


@then("the cart total should be {total:f}")
def cart_total(context: Context, total: float) -> None:
    assert context.pages.cart.total() == total, context.pages.cart.total()


@then("I should see that the cart is empty")
def cart_empty(context: Context) -> None:
    assert context.pages.cart.is_empty()


# ---------- checkout ----------
@when("I start the checkout")
def start_checkout(context: Context) -> None:
    context.pages.cart.start_checkout()


@when("I open the checkout page directly")
def open_checkout(context: Context) -> None:
    context.pages.checkout.open()


@when('I place an order for "{first:Text}" "{last:Text}" "{email:Text}" "{zip_code:Text}"')
def place_order(context: Context, first: str, last: str, email: str, zip_code: str) -> None:
    context.pages.checkout.fill(first, last, email, zip_code)
    context.pages.checkout.place_order()


@then("I should see the order confirmation")
def confirmation(context: Context) -> None:
    assert context.pages.checkout.confirmation() == "Thank you for your order!"
    context.order_id = context.pages.checkout.order_id()


@then("the amount charged should be {amount:f}")
def charged(context: Context, amount: float) -> None:
    assert context.pages.checkout.charged() == amount


@then('the "{field}" field should show the error "{error}"')
def field_error(context: Context, field: str, error: str) -> None:
    assert field in FIELD_ERRORS, f"Unknown field {field}"
    assert context.pages.checkout.field_error(field) == error
