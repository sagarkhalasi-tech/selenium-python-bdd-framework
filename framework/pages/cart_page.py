"""Shopping cart page."""

from __future__ import annotations

from selenium.webdriver.common.by import By

from framework import waits
from framework.pages.base_page import BasePage, data_test
from framework.waits import Locator


def _remove_button(item_name: str) -> Locator:
    xpath = (
        "//li[contains(@class,'cart-item')]"
        f"[.//span[@data-test='item-name' and normalize-space()='{item_name}']]//button"
    )
    return By.XPATH, xpath


class CartPage(BasePage):
    path = "/cart"

    ITEM_NAMES = data_test("item-name")
    TOTAL = data_test("cart-total")
    EMPTY = data_test("cart-empty")
    CHECKOUT = data_test("checkout-link")

    def item_names(self) -> list[str]:
        return [e.text.strip() for e in self.find_all(self.ITEM_NAMES)]

    def total(self) -> float:
        return float(self.text_of(self.TOTAL))

    def remove(self, item_name: str) -> None:
        self.click(_remove_button(item_name))
        waits.wait_invisible(self.driver, _remove_button(item_name), self.timeout)

    def is_empty(self) -> bool:
        return self.is_visible(self.EMPTY)

    def start_checkout(self) -> None:
        self.click(self.CHECKOUT)
        self.wait_for_url("/checkout")
