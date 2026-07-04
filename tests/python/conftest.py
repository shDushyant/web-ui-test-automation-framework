from __future__ import annotations

import json
from pathlib import Path

import pytest

from framework.config import ROOT_DIR, load_config
from framework.driver_factory import create_driver
from framework.reporting.html_report import generate_report


def pytest_configure(config):
    config._ui_results = []


@pytest.fixture(scope="session")
def test_config():
    return load_config()


@pytest.fixture
def driver(test_config):
    driver = create_driver(test_config)
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call":
        return

    browser = item.funcargs.get("test_config").browser if "test_config" in item.funcargs else "unknown"
    category = "regression"
    for marker in item.iter_markers():
        if marker.name in {"smoke", "regression"}:
            category = marker.name

    item.config._ui_results.append(
        {
            "name": item.nodeid,
            "browser": browser,
            "status": report.outcome,
            "duration": round(report.duration, 3),
            "category": category,
        }
    )


def pytest_sessionfinish(session, exitstatus):
    reports_dir = ROOT_DIR / "reports"
    reports_dir.mkdir(exist_ok=True)
    results_path = reports_dir / "results.json"
    results_path.write_text(
        json.dumps({"tests": session.config._ui_results}, indent=2),
        encoding="utf-8",
    )
    generate_report(results_path, reports_dir / "report.html")

