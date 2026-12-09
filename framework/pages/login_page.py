"""Login page."""

from __future__ import annotations

from framework.pages.base_page import BasePage, data_test


class LoginPage(BasePage):
    path = "/login"

    USERNAME = data_test("username")
    PASSWORD = data_test("password")
    SUBMIT = data_test("login-button")
    ERROR = data_test("login-error")

    def login(self, username: str, password: str) -> None:
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def error_message(self) -> str:
        return self.text_of(self.ERROR)
