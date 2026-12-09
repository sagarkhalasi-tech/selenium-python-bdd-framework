"""Shared step helpers: custom parameter types used in feature files."""

from __future__ import annotations

import parse
from behave import register_type


@parse.with_pattern(r'[^"]*')
def parse_text(text: str) -> str:
    """Quoted text that is allowed to be empty, e.g. "" ."""
    return text


register_type(Text=parse_text)
