"""Base class for every page object (Page Object Model)."""

from __future__ import annotations

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from framework import waits
from framework.logger import get_logger
from framework.waits import Locator


def data_test(name: str) -> Locator:
    """Locator for an element with a data-test attribute, e.g. data-test="login-button"."""
    return By.CSS_SELECTOR, f'[data-test="{name}"]'


class BasePage:
    path = "/"

    def __init__(self, driver: WebDriver, base_url: str, timeout: int) -> None:
        self.driver = driver
        self.base_url = base_url
        self.timeout = timeout
        self.log = get_logger(type(self).__name__)

    def open(self) -> None:
        self.log.info("Open %s%s", self.base_url, self.path)
        self.driver.get(f"{self.base_url}{self.path}")

    def find(self, locator: Locator) -> WebElement:
        return waits.wait_visible(self.driver, locator, self.timeout)

    def find_all(self, locator: Locator) -> list[WebElement]:
        return self.driver.find_elements(*locator)

    def click(self, locator: Locator) -> None:
        self.log.debug("Click %s", locator[1])
        waits.wait_clickable(self.driver, locator, self.timeout).click()

    def type_text(self, locator: Locator, text: str) -> None:
        self.log.debug("Type into %s", locator[1])
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator: Locator) -> str:
        """Read text; retry if the page re-rendered between find and read (stale element)."""
        for attempt in range(3):
            try:
                return self.find(locator).text.strip()
            except StaleElementReferenceException:
                self.log.debug("Stale element for %s, retry %d", locator[1], attempt + 1)
        return self.find(locator).text.strip()

    def is_visible(self, locator: Locator) -> bool:
        return any(e.is_displayed() for e in self.find_all(locator))

    def wait_for_url(self, fragment: str) -> None:
        waits.wait_url_contains(self.driver, fragment, self.timeout)

    @property
    def title_text(self) -> str:
        return self.text_of(data_test("page-title"))
