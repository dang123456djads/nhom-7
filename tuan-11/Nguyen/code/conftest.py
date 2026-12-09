"""
Cấu hình pytest dùng chung cho test_infinite_scroll.py và test_floating_menu.py.

Gồm:
- Hook pytest_addoption: thêm tùy chọn dòng lệnh --headless và --remote-url.
- Hook pytest_report_header: in ra chế độ chạy ở đầu báo cáo.
- Hook pytest_runtest_makereport: tự chụp màn hình khi một test thất bại.
- Fixture driver: Chrome chạy trên máy, hoặc Remote WebDriver (Selenium Grid).
- Fixture screenshot_dir: thư mục lưu ảnh chụp.

Ví dụ chạy:
    pytest -v
    pytest -v --headless
    pytest -v --remote-url http://localhost:4444/wd/hub
"""

import re
from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver

WINDOW_WIDTH = 1365
WINDOW_HEIGHT = 900
SCREENSHOT_DIR = Path(__file__).parent / "screenshots"


# ---------------------------------------------------------------------------
# Hook: thêm tùy chọn dòng lệnh
# ---------------------------------------------------------------------------
def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Chạy Chrome ở chế độ ngầm (không mở cửa sổ).",
    )
    parser.addoption(
        "--remote-url",
        action="store",
        default=None,
        help="Địa chỉ Selenium Grid, ví dụ http://localhost:4444/wd/hub. "
        "Bỏ trống thì chạy Chrome trên máy.",
    )


# ---------------------------------------------------------------------------
# Hook: in thông tin chế độ chạy ở đầu báo cáo pytest
# ---------------------------------------------------------------------------
def pytest_report_header(config):
    remote_url = config.getoption("--remote-url")
    mode = f"Remote WebDriver ({remote_url})" if remote_url else "Chrome trên máy"
    headless = "có" if config.getoption("--headless") else "không"
    return [
        f"Trình duyệt: {mode} | headless: {headless}",
        f"Thư mục ảnh chụp: {SCREENSHOT_DIR}",
    ]


# ---------------------------------------------------------------------------
# Hook: test thất bại thì tự chụp màn hình
# ---------------------------------------------------------------------------
@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser is not None:
            failed_dir = SCREENSHOT_DIR / "failed"
            failed_dir.mkdir(parents=True, exist_ok=True)

            safe_name = re.sub(r"[^\w.-]", "_", item.name)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = failed_dir / f"{safe_name}_{timestamp}.png"

            try:
                saved = browser.save_screenshot(str(path))
                note = str(path) if saved else "save_screenshot trả về False"
            except Exception as error:  # trình duyệt có thể đã bị đóng
                note = f"Không chụp được: {error}"

            report.sections.append(("Ảnh chụp khi lỗi", note))

    return report


# ---------------------------------------------------------------------------
# Fixture
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session")
def screenshot_dir():
    """Thư mục lưu ảnh chụp, tạo sẵn nếu chưa có."""
    SCREENSHOT_DIR.mkdir(exist_ok=True)
    return SCREENSHOT_DIR


@pytest.fixture
def driver(request):
    """Mở trình duyệt trước mỗi test và đóng sau test.

    - Có --remote-url: dùng webdriver.Remote (mục 7.19 Remote WebDriver).
    - Không có: dùng webdriver.Chrome trên máy.

    Không dùng implicitly_wait: mọi thao tác chờ đều dùng WebDriverWait,
    tránh trộn hai kiểu chờ.
    """
    options = webdriver.ChromeOptions()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")

    remote_url = request.config.getoption("--remote-url")
    if remote_url:
        browser = webdriver.Remote(command_executor=remote_url, options=options)
    else:
        browser = webdriver.Chrome(options=options)

    browser.set_window_size(WINDOW_WIDTH, WINDOW_HEIGHT)
    yield browser
    browser.quit()
