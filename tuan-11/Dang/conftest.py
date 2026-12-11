import base64
import os

import pytest
from selenium import webdriver

from page import LoginPage

try:
    import pytest_html  # pip install pytest-html
except ImportError:
    pytest_html = None

ANH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "anh")


# ---------- pytest fixture ----------
@pytest.fixture
def driver():
    # Mỗi test một Chrome mới, chạy xong tự đóng
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1366,768")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver):
    # Trang đăng nhập đã mở sẵn
    return LoginPage(driver).mo_trang()


# ---------- báo cáo HTML (pytest --html) ----------
@pytest.hookimpl(optionalhook=True)
def pytest_html_report_title(report):
    report.title = "Tuần 11 – Đăng – Page Object (Đăng nhập + T6–T10)"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    # Test lỗi: chụp màn hình và gắn ảnh vào báo cáo HTML
    if report.when == "call" and report.failed and "driver" in item.funcargs:
        duong_dan = os.path.join(ANH, f"LOI_{item.name}.png")
        item.funcargs["driver"].save_screenshot(duong_dan)
        if pytest_html is not None:
            with open(duong_dan, "rb") as f:
                anh = base64.b64encode(f.read()).decode()
            report.extras = getattr(report, "extras", []) + [pytest_html.extras.png(anh, "Ảnh lúc lỗi")]
