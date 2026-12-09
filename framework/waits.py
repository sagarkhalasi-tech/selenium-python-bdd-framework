"""Explicit wait helpers. The framework never uses time.sleep or implicit waits."""

from __future__ import annotations

from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]


def _wait(driver: WebDriver, timeout: int) -> WebDriverWait[WebDriver]:
    return WebDriverWait(driver, timeout)


def wait_visible(driver: WebDriver, locator: Locator, timeout: int) -> WebElement:
    return _wait(driver, timeout).until(ec.visibility_of_element_located(locator))


def wait_clickable(driver: WebDriver, locator: Locator, timeout: int) -> WebElement:
    return _wait(driver, timeout).until(ec.element_to_be_clickable(locator))


def wait_all_present(driver: WebDriver, locator: Locator, timeout: int) -> list[WebElement]:
    return _wait(driver, timeout).until(ec.presence_of_all_elements_located(locator))


def wait_invisible(driver: WebDriver, locator: Locator, timeout: int) -> bool:
    return bool(_wait(driver, timeout).until(ec.invisibility_of_element_located(locator)))


def wait_url_contains(driver: WebDriver, fragment: str, timeout: int) -> bool:
    return bool(_wait(driver, timeout).until(ec.url_contains(fragment)))


def wait_text_in(driver: WebDriver, locator: Locator, text: str, timeout: int) -> bool:
    return bool(_wait(driver, timeout).until(ec.text_to_be_present_in_element(locator, text)))


def wait_text_equals(driver: WebDriver, locator: Locator, text: str, timeout: int) -> bool:
    """Wait until the element text is exactly `text`. Ignores stale elements while the page reloads."""

    def _matches(drv: WebDriver) -> bool:
        try:
            return drv.find_element(*locator).text.strip() == text
        except (StaleElementReferenceException, NoSuchElementException):
            return False

    return bool(_wait(driver, timeout).until(_matches))
