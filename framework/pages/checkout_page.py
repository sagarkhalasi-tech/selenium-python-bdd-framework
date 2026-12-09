"""Checkout form and order confirmation."""

from __future__ import annotations

from framework.pages.base_page import BasePage, data_test

FIELDS = ("first", "last", "email", "zip")


class CheckoutPage(BasePage):
    path = "/checkout"

    SUBMIT = data_test("place-order")
    ORDER_TOTAL = data_test("order-total")
    CONFIRM_MESSAGE = data_test("order-message")
    ORDER_ID = data_test("order-id")
    CHARGED = data_test("order-charged")

    def fill(self, first: str, last: str, email: str, zip_code: str) -> None:
        values = dict(zip(FIELDS, (first, last, email, zip_code), strict=True))
        for field, value in values.items():
            self.type_text(data_test(field), value)

    def place_order(self) -> None:
        self.click(self.SUBMIT)

    def field_error(self, field: str) -> str:
        return self.text_of(data_test(f"error-{field}"))

    def confirmation(self) -> str:
        return self.text_of(self.CONFIRM_MESSAGE)

    def order_id(self) -> int:
        return int(self.text_of(self.ORDER_ID))

    def charged(self) -> float:
        return float(self.text_of(self.CHARGED))
