"""Page objects and a small registry that creates them on demand."""

from __future__ import annotations

from selenium.webdriver.remote.webdriver import WebDriver

from framework.pages.base_page import BasePage
from framework.pages.cart_page import CartPage
from framework.pages.checkout_page import CheckoutPage
from framework.pages.login_page import LoginPage
from framework.pages.products_page import ProductsPage
from framework.pages.register_page import RegisterPage


class Pages:
    """Gives steps one place to get page objects: context.pages.login."""

    def __init__(self, driver: WebDriver, base_url: str, timeout: int) -> None:
        self._args = (driver, base_url, timeout)
        self.base = BasePage(*self._args)
        self.login = LoginPage(*self._args)
        self.products = ProductsPage(*self._args)
        self.cart = CartPage(*self._args)
        self.checkout = CheckoutPage(*self._args)
        self.register = RegisterPage(*self._args)
