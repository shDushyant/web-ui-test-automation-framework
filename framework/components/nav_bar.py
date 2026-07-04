from __future__ import annotations

from framework.pages.base_page import BasePage


class NavBar(BasePage):
    def go_to_overview(self):
        self.click_by_test_id("nav-overview")

    def go_to_suite(self):
        self.click_by_test_id("nav-suite")

    def go_to_reports(self):
        self.click_by_test_id("nav-reports")

    def go_to_settings(self):
        self.click_by_test_id("nav-settings")

