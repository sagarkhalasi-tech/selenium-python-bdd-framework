"""Products list page with search and category filter."""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from framework import waits
from framework.pages.base_page import BasePage, data_test
from framework.waits import Locator


def _add_button(product_name: str) -> Locator:
    xpath = (
        "//li[contains(@class,'product')]"
        f"[.//span[@data-test='product-name' and normalize-space()='{product_name}']]"
        "//button"
    )
    return By.XPATH, xpath


class ProductsPage(BasePage):
    path = "/products"

    SEARCH_INPUT = data_test("search-input")
    SEARCH_BUTTON = data_test("search-button")
    CATEGORY = data_test("category-select")
    NAMES = data_test("product-name")
    PRICES = data_test("product-price")
    RESULT_COUNT = data_test("result-count")
    NO_RESULTS = data_test("no-results")
    CART_COUNT = (By.ID, "cart-count")

    def search(self, query: str) -> None:
        self.type_text(self.SEARCH_INPUT, query)
        self.click(self.SEARCH_BUTTON)
        self.wait_for_url("q=")

    def filter_by_category(self, category: str) -> None:
        Select(self.find(self.CATEGORY)).select_by_visible_text(category)
        self.click(self.SEARCH_BUTTON)
        self.wait_for_url("category=")

    def product_names(self) -> list[str]:
        return [e.text.strip() for e in self.find_all(self.NAMES)]

    def price_of(self, product_name: str) -> float:
        row = self.driver.find_element(*_add_button(product_name)).find_element(
            By.XPATH, "ancestor::li"
        )
        return float(row.find_element(*self.PRICES).text)

    def add_to_cart(self, product_name: str) -> None:
        before = self.cart_count()
        self.click(_add_button(product_name))
        waits.wait_text_equals(self.driver, self.CART_COUNT, str(before + 1), self.timeout)

    def cart_count(self) -> int:
        return int(self.text_of(self.CART_COUNT))

    def result_count_text(self) -> str:
        return self.text_of(self.RESULT_COUNT)

    def has_no_results_message(self) -> bool:
        return self.is_visible(self.NO_RESULTS)
