from __future__ import annotations

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class Waits:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.timeout = timeout

    def until_visible(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def until_clickable(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def until_all_visible(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )

    def until_url_contains(self, value: str):
        return WebDriverWait(self.driver, self.timeout).until(EC.url_contains(value))

