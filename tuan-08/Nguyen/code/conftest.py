"""
conftest.py - cấu hình dùng chung cho 2 file test.

Gồm 2 phần:
1. Fixture `driver`: mở Chrome trước mỗi test, đóng sau khi test xong.
2. Hook pytest: khi một test bị lỗi thì tự chụp màn hình lại.
"""

import os

import pytest
from selenium import webdriver

# Thư mục lưu ảnh chụp màn hình
SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "screenshots")


@pytest.fixture
def driver():
    # Mở trình duyệt Chrome
    driver = webdriver.Chrome()
    driver.set_window_size(1280, 800)

    yield driver  # trả driver cho test dùng

    # Test chạy xong thì đóng trình duyệt
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook pytest: chạy sau mỗi test, nếu test lỗi thì chụp màn hình."""
    outcome = yield
    report = outcome.get_result()

    # Chỉ chụp khi phần thân test (call) bị lỗi
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            file_path = os.path.join(SCREENSHOT_DIR, "LOI_" + item.name + ".png")
            driver.save_screenshot(file_path)
