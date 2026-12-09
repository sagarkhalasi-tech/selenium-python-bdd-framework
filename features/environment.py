"""Behave hooks: start/stop the demo website and the browser, screenshot on failure."""

from __future__ import annotations

import re
from pathlib import Path

from behave.model import Scenario, Step
from behave.runner import Context
from selenium.webdriver.remote.webdriver import WebDriver

from framework.api.client import ApiClient
from framework.config import ROOT, load_settings
from framework.driver_factory import create_driver
from framework.logger import get_logger, setup_logging
from framework.pages import Pages
from framework.parse_types import register_types
from framework.server import LiveServer

SCREENSHOT_DIR = ROOT / "screenshots"
log = get_logger("environment")
register_types()  # must happen before step files are loaded


def before_all(context: Context) -> None:
    context.settings = load_settings(dict(context.config.userdata))
    setup_logging(context.settings.log_level)
    context.server = None
    context.base_url = context.settings.base_url
    if not context.base_url:
        context.server = LiveServer(
            host=context.settings.server_host, public_host=context.settings.public_host
        )
        context.base_url = context.server.start()
    log.info("Environment=%s base_url=%s", context.settings.env, context.base_url)


def before_scenario(context: Context, scenario: Scenario) -> None:
    log.info("START %s", scenario.name)
    context.driver = None
    context.api = ApiClient(context.base_url, context.settings.timeout)
    if "api" not in scenario.effective_tags:  # API scenarios do not need a browser
        context.driver = create_driver(context.settings)
        context.pages = Pages(context.driver, context.base_url, context.settings.timeout)


def after_step(context: Context, step: Step) -> None:
    driver: WebDriver | None = context.driver
    if step.status in ("failed", "error"):
        log.error("Step problem: %s | %s", step.name, step.error_message)
    if (
        step.status in ("failed", "error")
        and driver is not None
        and context.settings.screenshot_on_failure
    ):
        SCREENSHOT_DIR.mkdir(exist_ok=True)
        name = re.sub(r"[^A-Za-z0-9_-]+", "_", f"{context.scenario.name}__{step.name}")[:120]
        path = Path(SCREENSHOT_DIR) / f"{name}.png"
        driver.save_screenshot(str(path))
        log.error("Step failed: %s | screenshot: %s", step.name, path)


def after_scenario(context: Context, scenario: Scenario) -> None:
    log.info("END %s -> %s", scenario.name, scenario.status)
    if context.driver is not None:
        context.driver.quit()


def after_all(context: Context) -> None:
    if context.server is not None:
        context.server.stop()
