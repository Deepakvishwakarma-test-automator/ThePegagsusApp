from __future__ import annotations

from selenium.webdriver.common.by import By

from config.settings import settings
from core.base_page import BasePage


class SignupPage(BasePage):
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()=\"Let's Get Started\"]")
    SIGN_IN_BUTTON = (
        By.XPATH,
        "//p[contains(.,'Already have an account?')]//button[normalize-space()='Sign in']",
    )
    FIRST_NAME_INPUT = (By.ID, "firstname")
    LAST_NAME_INPUT = (By.ID, "lastname")
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "confirm-password")
    ACCEPT_TERMS_CHECKBOX = (By.ID, "acceptTerms")
    CREATE_ACCOUNT_BUTTON = (
        By.XPATH,
        "//button[@type='submit' and normalize-space()='Create Account']",
    )
    GOOGLE_BUTTON = (
        By.XPATH,
        "//button[.//span[normalize-space()='Continue with Google']]",
    )
    APPLE_BUTTON = (
        By.XPATH,
        "//button[.//span[normalize-space()='Continue with Apple']]",
    )
    PASSWORD_TOGGLE_BUTTON = (
        By.XPATH,
        "(//input[@id='password']/following-sibling::button[@aria-label='Show password'])[1]",
    )
    CONFIRM_PASSWORD_TOGGLE_BUTTON = (
        By.XPATH,
        "(//input[@id='confirm-password']/following-sibling::button[@aria-label='Show password'])[1]",
    )

    def load(self):
        self.open(settings.base_url)

    def wait_until_loaded(self):
        self.wait.until_visible(self.PAGE_TITLE)
        self.wait.until_visible(self.FIRST_NAME_INPUT)
        return self

    def enter_first_name(self, value: str):
        self.type(self.FIRST_NAME_INPUT, value)

    def enter_last_name(self, value: str):
        self.type(self.LAST_NAME_INPUT, value)

    def enter_email(self, value: str):
        self.type(self.EMAIL_INPUT, value)

    def enter_password(self, value: str):
        self.type(self.PASSWORD_INPUT, value)

    def enter_confirm_password(self, value: str):
        self.type(self.CONFIRM_PASSWORD_INPUT, value)

    def fill_signup_form(
        self,
        first_name: str,
        last_name: str,
        email: str,
        password: str,
        confirm_password: str,
    ):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_email(email)
        self.enter_password(password)
        self.enter_confirm_password(confirm_password)

    def accept_terms(self):
        if not self.is_selected(self.ACCEPT_TERMS_CHECKBOX):
            self.click(self.ACCEPT_TERMS_CHECKBOX)

    def click_sign_in(self):
        self.click(self.SIGN_IN_BUTTON)

    def click_password_toggle(self):
        self.click(self.PASSWORD_TOGGLE_BUTTON)

    def click_confirm_password_toggle(self):
        self.click(self.CONFIRM_PASSWORD_TOGGLE_BUTTON)

    def is_create_account_enabled(self) -> bool:
        return self.is_enabled(self.CREATE_ACCOUNT_BUTTON)

    def password_input_type(self) -> str | None:
        return self.attribute_of(self.PASSWORD_INPUT, "type")

    def confirm_password_input_type(self) -> str | None:
        return self.attribute_of(self.CONFIRM_PASSWORD_INPUT, "type")
