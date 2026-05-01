from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from config.settings import settings


def _build_chrome():
    options = ChromeOptions()
    if settings.headless:
        options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(settings.implicit_wait)
    return driver


def _build_firefox():
    options = FirefoxOptions()
    if settings.headless:
        options.add_argument("-headless")
    driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(settings.implicit_wait)
    driver.maximize_window()
    return driver


def _build_edge():
    options = EdgeOptions()
    if settings.headless:
        options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    driver = webdriver.Edge(options=options)
    driver.implicitly_wait(settings.implicit_wait)
    return driver


def create_driver():
    browser_builders = {
        "chrome": _build_chrome,
        "firefox": _build_firefox,
        "edge": _build_edge,
    }

    try:
        return browser_builders[settings.browser]()
    except KeyError as exc:
        supported = ", ".join(sorted(browser_builders))
        raise ValueError(
            f"Unsupported browser '{settings.browser}'. Supported values: {supported}."
        ) from exc
