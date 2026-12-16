"""Fixture trình duyệt và hook pytest chụp màn hình khi test lỗi."""
from pathlib import Path

import pytest
from selenium import webdriver

SHOTS = Path(__file__).parent / "screenshots"
SHOTS.mkdir(exist_ok=True)


@pytest.fixture
def driver():
    drv = webdriver.Chrome()
    drv.set_window_size(1280, 800)
    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    # "call" là giai đoạn chạy thân test, lúc này trình duyệt vẫn còn mở
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv:
            path = SHOTS / f"FAIL_{item.name}.png"
            drv.save_screenshot(str(path))
            print(f"\nĐã lưu ảnh lỗi: {path}")
