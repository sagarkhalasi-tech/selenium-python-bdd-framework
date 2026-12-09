"""Steps for the login feature."""

from __future__ import annotations

from behave import given, then, when
from behave.runner import Context

from framework.pages.base_page import data_test


@given("I am on the login page")
def open_login(context: Context) -> None:
    context.pages.login.open()


@given('I log in as "{username:Text}" with password "{password:Text}"')
@when('I log in as "{username:Text}" with password "{password:Text}"')
def log_in(context: Context, username: str, password: str) -> None:
    context.pages.login.login(username, password)


@when("I log out")
def log_out(context: Context) -> None:
    context.pages.base.click(data_test("nav-logout"))


@when("I open the products page directly")
def open_products_directly(context: Context) -> None:
    context.driver.get(f"{context.base_url}/products")


@then("I should be on the products page")
def on_products_page(context: Context) -> None:
    context.pages.base.wait_for_url("/products")
    assert context.pages.base.title_text == "Products", context.pages.base.title_text


@then("I should see the login form")
def see_login_form(context: Context) -> None:
    context.pages.base.wait_for_url("/login")
    assert context.pages.login.is_visible(context.pages.login.SUBMIT)


@then('I should see the login error "{message:Text}"')
def see_login_error(context: Context, message: str) -> None:
    actual = context.pages.login.error_message()
    assert actual == message, f"Expected '{message:Text}' but got '{actual}'"
