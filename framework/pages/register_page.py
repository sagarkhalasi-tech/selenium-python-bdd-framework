"""Registration form (used for form validation scenarios)."""

from __future__ import annotations

from selenium.webdriver.common.by import By

from framework.pages.base_page import BasePage, data_test

TEXT_FIELDS = ("username", "email", "password", "confirm", "age")


class RegisterPage(BasePage):
    path = "/register"

    SUBMIT = data_test("register-button")
    TERMS = data_test("terms")
    WELCOME = data_test("welcome-message")

    def fill(self, values: dict[str, str], accept_terms: bool) -> None:
        for field in TEXT_FIELDS:
            self.type_text(data_test(field), values.get(field, ""))
        checkbox = self.find(self.TERMS)
        if checkbox.is_selected() != accept_terms:
            checkbox.click()

    def submit(self) -> None:
        self.click(self.SUBMIT)

    def error_for(self, field: str) -> str:
        return self.text_of(data_test(f"error-{field}"))

    def visible_errors(self) -> list[str]:
        return [e.text for e in self.find_all((By.CSS_SELECTOR, ".error")) if e.is_displayed()]

    def welcome_message(self) -> str:
        return self.text_of(self.WELCOME)
