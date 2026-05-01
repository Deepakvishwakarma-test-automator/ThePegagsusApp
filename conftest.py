from __future__ import annotations

from pathlib import Path

import pytest

from core.driver_factory import create_driver


@pytest.fixture(scope="function")
def driver(request):
    driver = create_driver()
    yield driver

    if request.node.rep_call.failed:
        report_dir = Path("reports") / "screenshots"
        report_dir.mkdir(parents=True, exist_ok=True)
        screenshot_name = f"{request.node.name}.png"
        driver.save_screenshot(str(report_dir / screenshot_name))

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()
    setattr(item, f"rep_{result.when}", result)
