from __future__ import annotations

from selenium.webdriver.remote.webdriver import WebDriver

from core.waits import Waits


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = Waits(driver)

    def open(self, url: str):
        self.driver.get(url)

    def click(self, locator):
        self.wait.until_clickable(locator).click()

    def type(self, locator, value: str):
        element = self.wait.until_visible(locator)
        element.clear()
        element.send_keys(value)

    def text_of(self, locator) -> str:
        return self.wait.until_visible(locator).text.strip()

    def is_displayed(self, locator) -> bool:
        return self.wait.until_visible(locator).is_displayed()

    def attribute_of(self, locator, attribute_name: str) -> str | None:
        return self.wait.until_visible(locator).get_attribute(attribute_name)

    def is_enabled(self, locator) -> bool:
        return self.wait.until_visible(locator).is_enabled()

    def is_selected(self, locator) -> bool:
        return self.wait.until_visible(locator).is_selected()

    def current_url(self) -> str:
        return self.driver.current_url
