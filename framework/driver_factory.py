"""Create Selenium 4 WebDriver instances. Selenium Manager downloads drivers for us."""

from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.remote.webdriver import WebDriver

from framework.config import Settings
from framework.logger import get_logger

log = get_logger(__name__)
WINDOW_SIZE = (1366, 900)


def create_driver(settings: Settings) -> WebDriver:
    log.info("Starting %s (headless=%s)", settings.browser, settings.headless)
    driver: WebDriver
    if settings.browser == "chrome":
        chrome = ChromeOptions()
        if settings.headless:
            chrome.add_argument("--headless=new")
        chrome.add_argument(f"--window-size={WINDOW_SIZE[0]},{WINDOW_SIZE[1]}")
        chrome.add_argument("--no-sandbox")
        chrome.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=chrome)
    elif settings.browser == "firefox":
        firefox = FirefoxOptions()
        if settings.headless:
            firefox.add_argument("-headless")
        driver = webdriver.Firefox(options=firefox)
        driver.set_window_size(*WINDOW_SIZE)
    else:
        raise ValueError(f"Unsupported browser '{settings.browser}'. Use chrome or firefox.")
    driver.implicitly_wait(0)  # we only use explicit waits
    return driver
