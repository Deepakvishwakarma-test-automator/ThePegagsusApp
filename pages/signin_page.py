from selenium.webdriver.common.by import By
from pages.base_page import *


class SigninPage(BasePage):
    USERNAME_FIELD = (By.XPATH, "//form[contains(@action, '#')]//input[contains(@id, 'email')]")
    PASSWORD_FIELD = (By.XPATH, "//form[contains(@action, '#')]//input[contains(@id, 'password')]")
    LOGIN_BUTTON = (By.XPATH, "//form[contains(@action, '#')]//button[contains(normalize-space(), 'Login')]")


    def enter_username(self, username):
        self.enter_text(self.USERNAME_FIELD, username)

    def enter_password(self,password):
        self.enter_text(self.PASSWORD_FIELD, password)

    def submit(self):
        self.click(self.LOGIN_BUTTON)

    def current_url(self):
        return self.driver.current_url
