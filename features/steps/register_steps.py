"""Steps for the registration form."""

from __future__ import annotations

from behave import given, then, when
from behave.runner import Context


@given("I am on the registration page")
def open_register(context: Context) -> None:
    context.pages.register.open()


@when("I register with these details:")
def fill_form(context: Context) -> None:
    row = context.table[0]
    context.form_values = {heading: row[heading] for heading in context.table.headings}
    context.accept_terms = False
    context.pages.register.fill(context.form_values, accept_terms=False)


@when("I accept the terms")
def accept_terms(context: Context) -> None:
    context.accept_terms = True
    context.pages.register.fill(context.form_values, accept_terms=True)


@when("I submit the registration form")
def submit_form(context: Context) -> None:
    context.pages.register.submit()


@then('I should see the welcome message "{message}"')
def welcome(context: Context, message: str) -> None:
    assert context.pages.register.welcome_message() == message


@then('the "{field}" field should show the registration error "{error}"')
def registration_error(context: Context, field: str, error: str) -> None:
    assert context.pages.register.error_for(field) == error


@then("I should see {count:d} registration errors")
def error_count(context: Context, count: int) -> None:
    errors = context.pages.register.visible_errors()
    assert len(errors) == count, f"Expected {count} errors but got {errors}"
