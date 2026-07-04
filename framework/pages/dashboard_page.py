from __future__ import annotations

from selenium.webdriver.common.by import By

from framework.pages.base_page import BasePage


class DashboardPage(BasePage):
    def open_dashboard(self, base_url: str):
        return self.open(base_url)

    def run_suite(self):
        self.click_by_test_id("run-suite-button")
        return self

    def refresh_metrics(self):
        self.click_by_test_id("refresh-button")
        return self

    def filter_browser(self, browser: str):
        self.click_by_test_id(f"filter-{browser}")
        return self

    def visible_test_names(self) -> list[str]:
        rows = self.driver.find_elements(By.CSS_SELECTOR, ".test-row:not([hidden]) strong")
        return [row.text for row in rows]

    def save_settings(self, browser: str, base_url: str):
        browser_select = self.find_by_test_id("browser-select")
        browser_select.click()
        browser_select.find_element(By.CSS_SELECTOR, f"option[value='{browser}']").click()
        base_input = self.find_by_test_id("base-url-input")
        base_input.clear()
        base_input.send_keys(base_url)
        self.click_by_test_id("save-settings-button")
        return self

    @property
    def toast(self) -> str:
        return self.text_by_test_id("settings-toast")

