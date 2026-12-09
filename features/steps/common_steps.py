"""Shared steps used by several features."""

from __future__ import annotations

from behave import given
from behave.runner import Context


@given('I am logged in as "{username:Text}"')
def logged_in_as(context: Context, username: str) -> None:
    context.pages.login.open()
    context.pages.login.login(username, "secret123")
    context.pages.base.wait_for_url("/products")
