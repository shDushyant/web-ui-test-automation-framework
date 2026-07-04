from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from framework.config import TestConfig


def create_driver(config: TestConfig):
    if config.browser == "chrome":
        options = ChromeOptions()
        if config.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        return webdriver.Chrome(options=options)

    if config.browser == "firefox":
        options = FirefoxOptions()
        if config.headless:
            options.add_argument("-headless")
        return webdriver.Firefox(options=options)

    if config.browser == "edge":
        options = EdgeOptions()
        if config.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        return webdriver.Edge(options=options)

    raise ValueError(f"Unsupported browser: {config.browser}")

