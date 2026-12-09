"""Shared step helpers: custom parameter types used in feature files."""

from __future__ import annotations

import parse
from behave import given, register_type
from behave.runner import Context


@parse.with_pattern(r'[^"]*')
def parse_text(text: str) -> str:
    """Quoted text that is allowed to be empty, e.g. "" ."""
    return text


register_type(Text=parse_text)


@given('I am logged in as "{username:Text}"')
def logged_in_as(context: Context, username: str) -> None:
    context.pages.login.open()
    context.pages.login.login(username, "secret123")
    context.pages.base.wait_for_url("/products")
