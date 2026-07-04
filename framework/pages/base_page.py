from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver, timeout_seconds: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout_seconds)

    def open(self, url: str):
        self.driver.get(url)
        return self

    def by_test_id(self, test_id: str):
        return (By.CSS_SELECTOR, f"[data-testid='{test_id}']")

    def find_by_test_id(self, test_id: str):
        return self.wait.until(ec.visibility_of_element_located(self.by_test_id(test_id)))

    def click_by_test_id(self, test_id: str):
        element = self.wait.until(ec.element_to_be_clickable(self.by_test_id(test_id)))
        element.click()
        return element

    def text_by_test_id(self, test_id: str) -> str:
        return self.find_by_test_id(test_id).text

