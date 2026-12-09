"""Load settings from config/settings.toml, environment variables and behave -D."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SETTINGS_FILE = ROOT / "config" / "settings.toml"
TRUE_VALUES = {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    env: str
    base_url: str
    browser: str
    headless: bool
    timeout: int
    screenshot_on_failure: bool
    log_level: str
    grid_url: str
    server_host: str
    public_host: str


def _as_bool(value: Any) -> bool:
    return str(value).strip().lower() in TRUE_VALUES


def load_settings(userdata: dict[str, str] | None = None) -> Settings:
    """Merge values in this order (last wins): file < environment variables < behave -D."""
    userdata = userdata or {}
    env = userdata.get("env") or os.environ.get("TEST_ENV", "dev")
    with SETTINGS_FILE.open("rb") as handle:
        all_envs = tomllib.load(handle)
    if env not in all_envs:
        raise ValueError(f"Unknown TEST_ENV '{env}'. Choose one of: {', '.join(all_envs)}")
    values: dict[str, Any] = dict(all_envs[env])

    for key in (
        "base_url",
        "browser",
        "headless",
        "timeout",
        "log_level",
        "grid_url",
        "server_host",
        "public_host",
    ):
        if f"TEST_{key.upper()}" in os.environ:
            values[key] = os.environ[f"TEST_{key.upper()}"]
        if key in userdata:
            values[key] = userdata[key]

    return Settings(
        env=env,
        base_url=str(values["base_url"]).rstrip("/"),
        browser=str(values["browser"]).lower(),
        headless=_as_bool(values["headless"]),
        timeout=int(values["timeout"]),
        screenshot_on_failure=_as_bool(values["screenshot_on_failure"]),
        log_level=str(values["log_level"]).upper(),
        grid_url=str(values["grid_url"]).rstrip("/"),
        server_host=str(values["server_host"]),
        public_host=str(values["public_host"]),
    )
