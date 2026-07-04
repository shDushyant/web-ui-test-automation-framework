from __future__ import annotations

import pytest
from selenium.webdriver.support import expected_conditions as ec

from framework.pages.dashboard_page import DashboardPage


@pytest.mark.smoke
def test_dashboard_metrics_are_visible(driver, test_config):
    page = DashboardPage(driver, test_config.timeout_seconds).open_dashboard(test_config.base_url)

    assert page.text_by_test_id("browser-count") == "3"
    assert page.text_by_test_id("component-count") == "40+"
    assert page.text_by_test_id("test-count") == "100+"


@pytest.mark.regression
def test_browser_filter_shows_only_matching_rows(driver, test_config):
    page = DashboardPage(driver, test_config.timeout_seconds).open_dashboard(test_config.base_url)

    page.filter_browser("firefox")

    assert page.visible_test_names() == ["Boundary search query"]


@pytest.mark.regression
def test_saving_environment_settings_shows_confirmation(driver, test_config):
    page = DashboardPage(driver, test_config.timeout_seconds).open_dashboard(test_config.base_url)

    page.save_settings("edge", "http://localhost:8080")

    assert page.toast == "Saved edge run configuration."


@pytest.mark.smoke
def test_run_suite_button_returns_to_ready_state(driver, test_config):
    page = DashboardPage(driver, test_config.timeout_seconds).open_dashboard(test_config.base_url)

    page.run_suite()

    button_locator = page.by_test_id("run-suite-button")
    page.wait.until(ec.text_to_be_present_in_element(button_locator, "Run suite"))
    assert "Suite completed" in page.toast

